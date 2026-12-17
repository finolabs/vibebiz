# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow==11.3.0", "websockets==15.0.1"]
# ///
"""README demos: ten designed board decks, Vietnamese and English, and two designed requirements documents.

Development tool; never shipped. Run from the repository root, with poppler's pdfinfo and pdftoppm installed:

  python3 scripts/build_templates.py && uv run scripts/readme_demos.py <work>

The ten decks are the three gallery ideas (stock-sync, after-sales, size-restock), the second design of stock-sync
(stock-tags), the four lead decks (fresh-mint, beauty-violet, book-mint, tea-sky) and the two worked examples
(win-back, weekend-demo; Vietnamese only). The board decks are designed ones: scripts/readme_gallery_data/<idea>.deck[.en].src.html,
written by hand along core/deck-design.md and made into pages by the plugin's deck.py with the figures of w{1,2,3}.json
(the lead decks: <idea>.json and <idea>.en.json). The requirements documents are designed ones too: stock-sync's,
in both languages, from scripts/readme_gallery_data/stock-sync.doc[.en].src.html, made into pages by the plugin's
doc.py with the same numbered figures of w1.json, and win-back's, Vietnamese only, the example's own tech-prd.html.
en.json translates the data for the English set. Each page is printed through the shared Chromium at 127.0.0.1:9223
(it never launches a browser) into one PDF, with one PNG for the README: four slides of a deck, the first two A4
sheets of a document. It stops when a board PDF has more pages than slides, or when deck.py or doc.py stops.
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
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts" / "readme_gallery_data"
OUT = ROOT / "assets" / "demos"
EXPORTS = ROOT / "templates" / "exports"
# data file -> (output name, the four slides shown in the README)
IDEAS = {"w1": ("stock-sync", (1, 3, 5, 10)), "w2": ("after-sales", (1, 2, 6, 11)), "w3": ("size-restock", (1, 6, 5, 9))}
# The gallery ideas with a designed requirements document.
DOCUMENTS = {"w1"}
# A second design of the same idea, board deck only, and the decks of the shipped examples, Vietnamese only.
SECOND = {"w1": ("stock-tags", (1, 2, 3, 5))}
# Lead decks with data of their own in both languages (<idea>.json, <idea>.en.json), board deck only.
LEADS = {"fresh-mint": (1, 3, 5, 8), "beauty-violet": (1, 3, 6, 7), "book-mint": (1, 5, 6, 8), "tea-sky": (1, 6, 10, 3)}
EXAMPLES = {"000-giu-chan-khach-cu": ("win-back", (1, 2, 4, 9)), "000-trinh-dien-cuoi-tuan": ("weekend-demo", (1, 2, 4, 7))}
# Examples whose designed requirements document is shown, Vietnamese only.
EXAMPLE_DOCUMENTS = {"000-giu-chan-khach-cu": "win-back"}
sys.path.insert(0, str(EXPORTS))
import deck  # noqa: E402  the plugin's own page makers
import doc  # noqa: E402
import pack  # noqa: E402  for the ids of the figures the tech data names


def translated(value, words):
    if isinstance(value, dict):
        return {k: translated(v, words) for k, v in value.items()}
    if isinstance(value, list):
        return [translated(v, words) for v in value]
    return words.get(value, value) if isinstance(value, str) else value


def numbered(data, renumber=True):
    """The data as text, with the gallery's own figure ids numbered N-01, N-02 as a real idea has them, quoted and inside
    text tokens such as {{id}} or {{id|v}} (the lead decks already carry them)."""
    raw = json.dumps(data, ensure_ascii=False, indent=1)
    for at, figure in enumerate(data["numbers"] if renumber else [], 1):
        raw = re.sub(r'(?<=["{])%s(?=["}|])' % re.escape(figure["id"]), "N-%02d" % at, raw)
    return raw


def designed(data, name, suffix, renumber=True):
    """The designed deck."""
    raw = numbered(data, renumber)
    refs = set(re.findall(r'"(N-\d+)"', json.dumps(json.loads(raw)["board"])))
    source = (DATA / f"{name}.deck{suffix.replace('-', '.')}.src.html").read_text(encoding="utf-8")
    html, stops, notes = deck.build(source, raw, (EXPORTS / "parts" / "core.shared.css").read_text(encoding="utf-8"), refs)
    print(*(f"{name}{suffix}: {line}" for line in stops + notes), sep="\n")
    return html or sys.exit(1)


def documented(data, name, suffix):
    """The designed requirements document, made as pack.py makes it."""
    raw = numbered(data)
    refs = {fig for fig, _ in pack.checks()._refs_in(json.loads(raw)["tech"])}
    source = (DATA / f"{name}.doc{suffix.replace('-', '.')}.src.html").read_text(encoding="utf-8")
    html, stops, notes = doc.build(source, raw, (EXPORTS / "parts" / "core.shared.css").read_text(encoding="utf-8"), refs)
    print(*(f"{name}-tech{suffix}: {line}" for line in stops + notes), sep="\n")
    return html or sys.exit(1)


def sheet(pdf, slides):
    """Four slides of the deck, two by two."""
    out = Image.new("RGB", (1296, 732), "white")
    for at, number in enumerate(slides):
        one = pdf.with_name(f"{pdf.stem}-slide")
        subprocess.run(["pdftoppm", "-png", "-singlefile", "-f", str(number), "-l", str(number), "-scale-to-x", "640",
                        "-scale-to-y", "360", pdf, one], check=True)
        shot = one.with_suffix(".png")
        with Image.open(shot) as image:
            out.paste(image, (at % 2 * 656, at // 2 * 372))
        shot.unlink()
    out.quantize(256).save(pdf.with_suffix(".png"), optimize=True)


def sheets(pdf):
    """The first two A4 sheets of a document side by side, as wide as four slides."""
    out = Image.new("RGB", (1296, 905), "white")
    for at in (0, 1):
        one = pdf.with_name(f"{pdf.stem}-sheet")
        subprocess.run(["pdftoppm", "-png", "-singlefile", "-f", str(at + 1), "-l", str(at + 1), "-scale-to-x", "640",
                        "-scale-to-y", "905", pdf, one], check=True)
        shot = one.with_suffix(".png")
        with Image.open(shot) as image:
            out.paste(image, (at * 656, 0))
        shot.unlink()
    out.quantize(256).save(pdf.with_suffix(".png"), optimize=True)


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
                # The window width core/package-branches.md section 9a prints at.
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
    for key, (name, shown) in IDEAS.items():
        data = json.loads((DATA / f"{key}.json").read_text(encoding="utf-8"))
        data.pop("links", None)  # placeholder Artifact addresses that open nothing
        english = translated(data, words)
        english["idea"]["language"] = "en"
        for suffix, content in (("", data), ("-en", english)):
            source = work / f"{name}-board{suffix}.html"
            source.write_text(designed(content, name, suffix), encoding="utf-8")
            jobs.append((source, OUT / f"{name}-board{suffix}.pdf", "board", shown))
            if key in DOCUMENTS:
                source = work / f"{name}-tech{suffix}.html"
                source.write_text(documented(content, name, suffix), encoding="utf-8")
                jobs.append((source, OUT / f"{name}-tech{suffix}.pdf", "tech", ()))
            if key in SECOND:
                other, slides = SECOND[key]
                source = work / f"{other}-board{suffix}.html"
                source.write_text(designed(content, other, suffix), encoding="utf-8")
                jobs.append((source, OUT / f"{other}-board{suffix}.pdf", "board", slides))
    for name, slides in LEADS.items():
        for suffix in ("", "-en"):
            data = json.loads((DATA / f"{name}{suffix.replace('-', '.')}.json").read_text(encoding="utf-8"))
            data.pop("links", None)
            source = work / f"{name}-board{suffix}.html"
            source.write_text(designed(data, name, suffix, renumber=False), encoding="utf-8")
            jobs.append((source, OUT / f"{name}-board{suffix}.pdf", "board", slides))
    for folder, (name, slides) in EXAMPLES.items():
        source = ROOT / "examples" / folder / "exports" / "board-deck.html"
        jobs.append((source, OUT / f"{name}-board.pdf", "board", slides))
    for folder, name in EXAMPLE_DOCUMENTS.items():
        source = ROOT / "examples" / folder / "exports" / "tech-prd.html"
        jobs.append((source, OUT / f"{name}-tech.pdf", "tech", ()))
    asyncio.run(print_pages([job[:2] for job in jobs]))
    for source, pdf, short, shown in jobs:
        info = subprocess.run(["pdfinfo", pdf], check=True, capture_output=True, text=True).stdout
        pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M)[1])
        if short == "board":
            slides = source.read_text(encoding="utf-8").count('<div class="frame">')
            if pages != slides:
                sys.exit(f"{pdf.name}: {pages} pages for {slides} slides")
            sheet(pdf, shown)
        else:
            sheets(pdf)
        print(f"{pdf.name}: {pages} pages")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
