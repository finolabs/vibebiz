#!/usr/bin/env python3
"""README layout gallery: demo sources, image selection and the README sections.

Development tool; never shipped. Three steps, run from the repository root:

  python3 scripts/readme_gallery.py sources <work>   # demo HTML pages from the built templates
  scripts/readme_gallery_shoot.sh <work>             # PNGs from the shared Chromium (never launches one)
  python3 scripts/readme_gallery.py collect <work>   # copy the catalogued PNGs to assets/demos/layouts/
  python3 scripts/readme_gallery.py readme           # rewrite the gallery section in README.md and README.vi.md

Data comes only from the fictional files listed in DATA: three demo ideas of the gallery's own, the worked example and
the templates' sample data. resolve() picks, for each block, the first tech block that draws it (render_harness.js, no browser).
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "demos" / "layouts"
RAW = "https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/"
BLOB = "https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/"

DATA = {
    "w1": "scripts/readme_gallery_data/w1.json",
    "w2": "scripts/readme_gallery_data/w2.json",
    "w3": "scripts/readme_gallery_data/w3.json",
    "example": "examples/000-giu-chan-khach-cu/exports/data.json",
    "sample": "src/templates/exports/sample-data.json",
}

# Blocks of the requirements document: (file stem, block key, en name, en caption, vi name, vi caption).
BLOCKS = [
    ("matrix-heatmap", "@matrix:heatmap", "RACI heatmap", "Who does what, coloured by role.",
     "Bảng nhiệt RACI", "Ai làm gì, tô màu theo vai trò."),
    ("chart-waterfall", "@chart:waterfall", "Waterfall / bridge", "From today's figure to the expected one, step by step, against a limit.",
     "Thác nước / cầu nối", "Từ con số hôm nay đến con số dự kiến, từng bước cộng trừ, so với mức trần."),
    ("chart-slope", "@chart:slope", "Before–after", "Each metric from its start to its end value.",
     "Trước–sau", "Từng chỉ số từ giá trị đầu đến giá trị cuối."),
    ("chart-bullet", "@chart:bullet", "Target", "Actual against target over bands.",
     "So với mục tiêu", "Thực tế so với mục tiêu trên các dải mức."),
    ("flow-stage-gate", "@flow:stage-gate", "Gated rollout", "Stages with the condition to pass each gate.",
     "Triển khai theo cổng", "Các giai đoạn và điều kiện để qua từng cổng."),
    ("timeline-gantt", "@timeline:gantt", "Timeline", "Work on a calendar (Gantt), from the worked example.",
     "Lịch trình", "Công việc trên trục thời gian (Gantt), lấy từ ví dụ mẫu."),
    ("radar", "@radar", "Radar", "Several options scored on the same axes.",
     "Radar", "Nhiều phương án chấm điểm trên cùng các trục."),
    ("pillars", "@pillars", "Pillars", "Three to six pillars, each with its figure.",
     "Trụ cột", "Ba đến sáu trụ cột, mỗi trụ có con số riêng."),
    ("hub", "@hub", "Hub", "One core with the parts around it.",
     "Trung tâm và các nhánh", "Một phần cốt lõi ở giữa, các phần khác nối vào xung quanh."),
    ("cause-whys", "@cause:whys", "Root-cause chain", "Repeated whys (5 Whys) from the symptom to the root cause.",
     "Chuỗi nguyên nhân gốc", "Hỏi “tại sao” nhiều lần (5 Whys), từ triệu chứng đến nguyên nhân gốc."),
    ("cause-fishbone", "@cause:fishbone", "Fishbone", "Causes grouped by category.",
     "Sơ đồ xương cá", "Các nguyên nhân gom theo nhóm."),
    ("cause-forces", "@cause:forces", "Forces", "What pushes the change and what holds it back.",
     "Các lực", "Lực đẩy thay đổi và lực giữ hiện trạng."),
    ("canvas-fit", "@canvas:fit", "Fit canvas", "Customer needs matched to what the offer gives.",
     "Khung khớp giá trị", "Nhu cầu khách hàng đặt cạnh điều sản phẩm mang lại."),
    ("canvas-buckets", "@canvas:buckets", "Priority canvas", "Features sorted into priority groups (MoSCoW, Kano).",
     "Khung ưu tiên", "Tính năng chia vào các nhóm ưu tiên (MoSCoW, Kano)."),
    ("canvas-scorecard", "@canvas:scorecard", "Scorecard", "Objectives with their measures, actual against target.",
     "Bảng điểm", "Mục tiêu và chỉ số đo, thực tế so với mục tiêu."),
    ("flow-sipoc", "@flow:sipoc", "SIPOC", "Suppliers, inputs, process, outputs and customers.",
     "SIPOC", "Nhà cung cấp, đầu vào, quy trình, đầu ra và khách hàng."),
    ("flow-value-chain", "@flow:value-chain", "Value chain", "Primary and support activities.",
     "Chuỗi giá trị", "Hoạt động chính và hoạt động hỗ trợ."),
    ("tree", "@tree@w3", "Cost / revenue tree", "A figure broken into its drivers, several levels deep.",
     "Cây chi phí / doanh thu", "Một con số tách thành các yếu tố tạo nên nó, nhiều tầng."),
    ("kpi-tree", "@tree@example", "KPI tree", "The goal with the figures that drive it, from the worked example.",
     "Cây chỉ số", "Mục tiêu và các con số dẫn tới nó, lấy từ ví dụ mẫu."),
    ("journey", "@journey", "Customer journey", "Steps the customer takes, from the worked example.",
     "Hành trình khách hàng", "Các bước khách hàng đi qua, lấy từ ví dụ mẫu."),
    ("chart-bar", "@chart:bar", "Bar chart", "Values side by side against a target line.",
     "Biểu đồ cột", "Các giá trị đặt cạnh nhau, so với vạch mục tiêu."),
    ("chart-line", "@chart:line", "Line chart", "A figure month by month against its target.",
     "Biểu đồ đường", "Một con số theo từng tháng, so với mục tiêu."),
    ("compare", "@compare", "Comparison", "Two figures or two lists side by side, with the change between them.",
     "So sánh", "Hai con số hoặc hai danh sách đặt cạnh nhau, kèm mức thay đổi."),
    ("controls", "@controls", "Controls", "The limits the pilot must stay within, each with its threshold.",
     "Ngưỡng kiểm soát", "Các giới hạn thí điểm phải giữ, mỗi giới hạn có ngưỡng riêng."),
    ("list", "@list", "List", "Short points; a point that blocks progress is marked.",
     "Danh sách", "Các ý ngắn; ý chặn tiến độ được đánh dấu."),
    ("options", "@options", "Options", "The options weighed, the chosen one marked, with time and cost.",
     "Các phương án", "Các phương án đã cân nhắc, phương án được chọn có đánh dấu, kèm thời gian và chi phí."),
    ("questions", "@questions", "Open questions", "Each question with who answers it and whether it blocks progress.",
     "Câu hỏi mở", "Mỗi câu hỏi kèm người trả lời và có chặn tiến độ hay không."),
    ("stories", "@stories", "User stories", "Who needs what, with the given, when and then checks.",
     "Câu chuyện người dùng", "Ai cần gì, kèm các điều kiện Cho trước, Khi và Thì."),
    ("table", "@table", "Table", "Rows and columns with one source line.",
     "Bảng", "Hàng và cột, kèm một dòng nguồn."),
    ("defs", "@defs", "Glossary", "Terms the reader may not know, each with its meaning.",
     "Thuật ngữ", "Các thuật ngữ người đọc có thể chưa biết, mỗi từ kèm nghĩa."),
]

TEXT = {
    "en": dict(
        file="README.md", next="## Install at a glance", old="## Layout gallery", h="## Blocks of the requirements document",
        intro="The requirements document has one fixed layout, so that it is easy to look things up in. These are the "
              "blocks it can hold, each drawn from `exports/data.json`, with every value from the data. The screens "
              "come from fictional retail data in Vietnamese (`scripts/readme_gallery_data/`, the worked example and "
              "the templates' sample data); every company and figure is made up. Click an image to open it at full size.",
        fold="Show the blocks", th="| Block | Requirements document |", tech="requirements document"),
    "vi": dict(
        file="README.vi.md", next="## Cài nhanh", old="## Bộ sưu tập bố cục", h="## Các khối trong tài liệu yêu cầu",
        intro="Tài liệu yêu cầu dùng một bố cục cố định để dễ tra cứu. Dưới đây là các khối có thể có trong tài "
              "liệu, mỗi khối được vẽ từ `exports/data.json`, mọi giá trị đều lấy từ dữ liệu. Ảnh chụp từ dữ liệu "
              "bán lẻ giả định bằng tiếng Việt (`scripts/readme_gallery_data/`, ví dụ mẫu và dữ liệu mẫu của các "
              "mẫu trang); mọi công ty và con số trong đó đều hư cấu. Bấm vào ảnh để xem cỡ đầy đủ.",
        fold="Xem các khối", th="| Khối | Tài liệu yêu cầu |", tech="tài liệu yêu cầu"),
}


_CATALOG = {}


def _markup(view, rel):
    """The rendered markup of one demo page (render_harness.js, no browser)."""
    page = ROOT / "templates" / "exports" / f"{view}.html"
    run = subprocess.run(["node", str(ROOT / "scripts" / "checks" / "render_harness.js"), str(page), str(ROOT / rel)],
                         capture_output=True, text=True, timeout=120)
    result = json.loads(run.stdout)
    if not result.get("ok"):
        sys.exit(f"{rel} {view}: {result.get('error')}")
    return result["markup"]


def _keys(block):
    sub = block.get("form") or block.get("kind")
    return {"@" + block.get("type", "")} | ({"@%s:%s" % (block.get("type"), sub)} if sub else set())


def catalog():
    """Per demo idea: the shots of its document with their block keys, as readme_gallery_shoot.sh names them."""
    if _CATALOG:
        return _CATALOG
    for doc, rel in DATA.items():
        data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        by_id = {sec["id"]: sec for sec in data["tech"]["sections"] if isinstance(sec, dict)}
        ids = re.findall(r'<section class="doc-section[^"]*" id="sec-([^"]+)"', _markup("tech-prd", rel))
        _CATALOG[doc] = []
        for si, sid in enumerate(ids[:9]):
            content = by_id.get(sid, {}).get("content")
            blocks = [b for b in (content if isinstance(content, list) else []) if isinstance(b, dict) and b.get("type") != "text"]
            for k, b in enumerate(blocks):
                _CATALOG[doc].append({"shot": "%s-tech-%02d-%d" % (doc, si, k), "keys": _keys(b)})
    return _CATALOG


def resolve(key):
    """The first shot that draws an "@..." key, or None."""
    key, _, only = key.partition("@")[2].partition("@")
    return next((s["shot"] for d in ([only] if only else list(DATA)) for s in catalog()[d] if "@" + key in s["keys"]), None)


def rows():
    """The blocks the demo documents draw: (stem, shot, en name, en caption, vi name, vi caption)."""
    out = [(r[0], resolve(r[1])) + tuple(r[2:]) for r in BLOCKS]
    missing = [r[0] for r in out if not r[1]]
    if missing:
        sys.exit("no demo document draws: " + ", ".join(missing))
    return out


def images():
    """Published file name -> shot name."""
    return {f"{stem}-tech.png": shot for stem, shot, *_ in rows()}


def sources(work):
    work = Path(work) / "src"
    work.mkdir(parents=True, exist_ok=True)
    for doc, rel in DATA.items():
        data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        payload = json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c")
        for view in ("tech-prd",):
            html = (ROOT / "templates" / "exports" / f"{view}.html").read_text(encoding="utf-8")
            start = html.index('<script type="application/json" id="vibebiz-data">')
            start = html.index(">", start) + 1
            end = html.index("</script>", start)
            (work / f"{doc}-{view}.html").write_text(html[:start] + "\n" + payload + "\n" + html[end:], encoding="utf-8")
    print(f"sources written to {work}")


def collect(work):
    shots = Path(work) / "png"
    OUT.mkdir(parents=True, exist_ok=True)
    missing = [s for s in images().values() if not (shots / f"{s}.png").is_file()]
    if missing:
        sys.exit("missing shots: " + ", ".join(sorted(missing)))
    for old in OUT.glob("*.png"):
        if old.name not in images():
            old.unlink()
    for name, shot in images().items():
        shutil.copyfile(shots / f"{shot}.png", OUT / name)
    print(f"{len(images())} images copied to {OUT.relative_to(ROOT)}")


def link(name, alt):
    return f"[![{alt}]({RAW}{name})]({BLOB}{name})"


def section(lang):
    t = TEXT[lang]
    i = 2 if lang == "en" else 4
    lines = [t["h"], "", t["intro"], "", "<details>", f"<summary>{t['fold']}</summary>", "", t["th"], "|---|---|"]
    for row in rows():
        lines.append(f"| **{row[i]}**<br>{row[i + 1]} | {link(row[0] + '-tech.png', row[i] + ' — ' + t['tech'])} |")
    return "\n".join(lines) + "\n\n</details>\n\n"


def readme():
    for lang, t in TEXT.items():
        path = ROOT / t["file"]
        text = path.read_text(encoding="utf-8")
        for heading in (t["h"], t["old"]):
            if heading in text:
                text = text[:text.index(heading)] + text[text.index(t["next"]):]
        text = text.replace(t["next"], section(lang) + t["next"], 1)
        path.write_text(text, encoding="utf-8")
    print("README.md and README.vi.md gallery sections written")


if __name__ == "__main__":
    commands = {"sources": sources, "collect": collect, "readme": readme}
    if len(sys.argv) < 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]](*sys.argv[2:])
