# /// script
# requires-python = ">=3.10"
# dependencies = ["websockets==15.0.1"]
# ///
"""README demos: the three gallery ideas as whole board decks and requirements documents, Vietnamese and English.

Development tool; never shipped. Run from the repository root, with poppler's pdfinfo and pdftoppm installed:

  python3 scripts/build_templates.py && uv run scripts/readme_demos.py <work>

It fills the built templates with scripts/readme_gallery_data/w{1,2,3}.json, translating every text through en.json for
the English set, prints each page through the shared Chromium at 127.0.0.1:9223 (it never launches a browser), and
writes one PDF and one cover PNG per page set to assets/demos/. It stops when a board PDF has more pages than slides.
"""
import asyncio
import base64
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

import websockets

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts" / "readme_gallery_data"
OUT = ROOT / "assets" / "demos"
# data file -> (output name, board page shown in the README)
IDEAS = {"w1": ("stock-sync", 3), "w2": ("after-sales", 9), "w3": ("size-restock", 3)}
VIEWS = {"board": "board-deck", "tech": "tech-prd"}


def translated(value, words):
    if isinstance(value, dict):
        return {k: translated(v, words) for k, v in value.items()}
    if isinstance(value, list):
        return [translated(v, words) for v in value]
    return words.get(value, value) if isinstance(value, str) else value


def page(view, data):
    html = (ROOT / "templates" / "exports" / f"{view}.html").read_text(encoding="utf-8")
    start = html.index(">", html.index('<script type="application/json" id="vibebiz-data">')) + 1
    end = html.index("</script>", start)
    payload = json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c")
    return html[:start] + "\n" + payload + "\n" + html[end:]


async def print_pages(jobs):
    info = json.load(urllib.request.urlopen("http://127.0.0.1:9223/json/version", timeout=5))
    async with websockets.connect(info["webSocketDebuggerUrl"], max_size=None) as ws:
        count = 0

        async def call(method, params=None, session=None):
            nonlocal count
            count += 1
            this = count
            await ws.send(json.dumps({"id": this, "method": method, "params": params or {},
                                      **({"sessionId": session} if session else {})}))
            while True:
                reply = json.loads(await ws.recv())
                if reply.get("id") == this:
                    if "error" in reply:
                        raise RuntimeError(f"{method}: {reply['error']}")
                    return reply["result"]

        for source, pdf in jobs:
            target = (await call("Target.createTarget", {"url": "about:blank"}))["targetId"]
            try:
                session = (await call("Target.attachToTarget", {"targetId": target, "flatten": True}))["sessionId"]
                # A window narrower than the 1280 px slide prints some slides taller than their page.
                await call("Emulation.setDeviceMetricsOverride",
                           {"width": 1440, "height": 900, "deviceScaleFactor": 1, "mobile": False}, session)
                await call("Emulation.setEmulatedMedia",
                           {"features": [{"name": "prefers-color-scheme", "value": "light"}]}, session)
                await call("Page.navigate", {"url": source.as_uri()}, session)
                await asyncio.sleep(2)
                await call("Runtime.evaluate",
                           {"expression": "document.fonts.ready.then(() => 1)", "awaitPromise": True}, session)
                result = await call("Page.printToPDF", {"printBackground": True, "preferCSSPageSize": True}, session)
                pdf.write_bytes(base64.b64decode(result["data"]))
            finally:
                await call("Target.closeTarget", {"targetId": target})


def main(work):
    work = Path(work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    words = json.loads((DATA / "en.json").read_text(encoding="utf-8"))
    jobs = []
    for doc, (name, shown) in IDEAS.items():
        data = json.loads((DATA / f"{doc}.json").read_text(encoding="utf-8"))
        data.pop("links", None)  # placeholder Artifact addresses that open nothing
        english = translated(data, words)
        english["idea"]["language"] = "en"
        for suffix, content in (("", data), ("-en", english)):
            for short, view in VIEWS.items():
                source = work / f"{name}-{short}{suffix}.html"
                source.write_text(page(view, content), encoding="utf-8")
                jobs.append((source, OUT / f"{name}-{short}{suffix}.pdf", short, shown))
    asyncio.run(print_pages([job[:2] for job in jobs]))
    for source, pdf, short, shown in jobs:
        info = subprocess.run(["pdfinfo", pdf], check=True, capture_output=True, text=True).stdout
        pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M)[1])
        if short == "board":
            text = subprocess.run(["pdftotext", pdf, "-"], check=True, capture_output=True, text=True).stdout
            slides = int(re.findall(r"\d+ / (\d+)", text)[-1])
            if pages != slides:
                sys.exit(f"{pdf.name}: {pages} pages for {slides} slides")
            size = ["-f", str(shown), "-l", str(shown), "-scale-to-x", "1280", "-scale-to-y", "720"]
        else:
            # The top of the first page, 4:3, at the size of the board images' row.
            size = ["-f", "1", "-l", "1", "-scale-to-x", "960", "-scale-to-y", "1358", "-W", "960", "-H", "720"]
        subprocess.run(["pdftoppm", "-png", "-singlefile", *size, pdf, pdf.with_suffix("")], check=True)
        print(f"{pdf.name}: {pages} pages")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
