#!/usr/bin/env python3
"""README layout gallery: demo sources, image selection and the README sections.

Development tool; never shipped. Three steps, run from the repository root:

  python3 scripts/readme_gallery.py sources <work>   # demo HTML pages from the built templates
  scripts/readme_gallery_shoot.sh <work>             # PNGs from the shared Chromium (never launches one)
  python3 scripts/readme_gallery.py collect <work>   # copy the catalogued PNGs to assets/demos/layouts/
  python3 scripts/readme_gallery.py readme           # rewrite the gallery section in README.md and README.vi.md

Data comes only from the fictional files listed in DATA: three demo ideas of the gallery's own and the worked
example. Some blocks appear on the board only (seven of w1, four of the worked example); `sources` adds copies of them to
tech sections so every block has a tech view.
"""
import copy
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "demos" / "layouts"
RAW = "https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/"
BLOB = "https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/"

DATA = {
    "example": "scripts/checks/fixtures/templates/example_005_data.json",
    "w1": "scripts/readme_gallery_data/w1.json",
    "w2": "scripts/readme_gallery_data/w2.json",
    "w3": "scripts/readme_gallery_data/w3.json",
}
# Demo idea -> tech section id -> board-only blocks (by form, kind or type) copied into it.
TECH_COPIES = {
    "w1": {"key-entities": ["quadrant", "scatter"], "success-criteria": ["range", "stacked", "hbar"],
           "ai-fit": ["chevron", "funnel"]},
    "example": {"success-criteria": ["tree", "gauge"], "ai-fit": ["journey", "gantt"]},
}

# Slide arrangements: (file stem used when no block shares the shot, board shot, en name, en caption, vi name, vi caption).
# A board shot is "<doc>-board-<slide index>"; a tech shot is "<doc>-tech-<section index>-<block index>".
ARRANGEMENTS = [
    ("compose-hero-side", "w2-board-01", "Picture beside text", "`hero-side`: the main picture with the takeaway beside it. The default.",
     "Hình đặt cạnh chữ", "`hero-side`: hình chính, kết luận đặt bên cạnh. Đây là kiểu mặc định."),
    ("compose-hero-full", "w2-board-07", "Full width", "`hero-full`: one wide picture across the slide, for journeys, Gantt charts, flows and fishbones.",
     "Toàn chiều ngang", "`hero-full`: một hình rộng hết slide, dùng cho hành trình khách hàng, lịch trình Gantt, quy trình và sơ đồ xương cá."),
    ("compose-split-50", "w2-board-05", "Two halves", "`split-50`: two equal sides, for forces and fit canvases.",
     "Hai nửa", "`split-50`: hai nửa bằng nhau, dùng cho sơ đồ các lực và khung khớp giá trị."),
    ("compose-top-kpi-strip", "w2-board-02", "Key figures on top", "`top-kpi-strip`: the slide's key figures in a row above the main picture.",
     "Số chính ở trên", "`top-kpi-strip`: các con số chính xếp thành một hàng phía trên hình chính."),
    ("compose-bento", "w2-board-03", "Tile grid", "`bento`: the picture and its table as tiles.",
     "Lưới ô", "`bento`: hình và bảng số liệu đặt trong các ô."),
    ("compose-focus-banner", "w2-board-00", "Highlight", "`focus-banner`: one large figure for the decision, with two supporting figures.",
     "Điểm nhấn", "`focus-banner`: một con số lớn cho quyết định, kèm hai con số phụ."),
]

# Picture blocks: (file stem, board shot, tech shot or None, en name, en caption, vi name, vi caption).
BLOCKS = [
    ("matrix-quadrant", "w1-board-03", "w1-tech-03-0", "2×2 matrix", "Four quadrants with their items.",
     "Ma trận 2×2", "Bốn ô phần tư và các mục trong từng ô."),
    ("matrix-scatter", "w1-board-04", "w1-tech-03-1", "Bubble chart", "Options placed by two figures, bubble size by a third.",
     "Biểu đồ bong bóng", "Phương án đặt theo hai con số, cỡ bong bóng theo số thứ ba."),
    ("matrix-heatmap", "w1-board-05", "w1-tech-02-0", "RACI heatmap", "Who does what, coloured by role.",
     "Bảng nhiệt RACI", "Ai làm gì, tô màu theo vai trò."),
    ("chart-waterfall", "w1-board-01", "w1-tech-00-0", "Waterfall / bridge", "From today's figure to the expected one, step by step, against a limit.",
     "Thác nước / cầu nối", "Từ con số hôm nay đến con số dự kiến, từng bước cộng trừ, so với mức trần."),
    ("chart-hbar", "w1-board-07", "w1-tech-04-2", "Ranked bars",
     "Items sorted by size against a warning line; here a stacked bar shares the slide.",
     "Biểu đồ thanh xếp hạng", "Các mục xếp theo độ lớn, có vạch cảnh báo; slide này đặt thêm biểu đồ thanh chồng bên cạnh."),
    ("chart-range", "w1-board-06", "w1-tech-04-0", "Range", "Low, base and high estimate for each item.",
     "Khoảng ước tính", "Ước tính thấp, cơ sở và cao cho từng mục."),
    ("chart-stacked", "w1-board-06", "w1-tech-04-1", "Stacked bars",
     "Parts of a whole per category; on the board it shares the range slide.",
     "Biểu đồ thanh chồng", "Các phần tạo nên tổng của từng nhóm; trên bản trình bày, khối này nằm chung slide với khoảng ước tính."),
    ("chart-slope", "w3-board-02", "w3-tech-06-0", "Before–after", "Each metric from its start to its end value.",
     "Trước–sau", "Từng chỉ số từ giá trị đầu đến giá trị cuối."),
    ("chart-bullet", "w3-board-06", "w3-tech-04-0", "Target", "Actual against target over bands.",
     "So với mục tiêu", "Thực tế so với mục tiêu trên các dải mức."),
    ("flow-chevron", "w1-board-00", "w1-tech-05-0", "Process steps", "Stages in order, with the current one marked.",
     "Các bước quy trình", "Các giai đoạn theo thứ tự, đánh dấu bước đang làm."),
    ("flow-funnel", "w1-board-02", "w1-tech-05-1", "Funnel", "Conversion from stage to stage, with the bottleneck flagged.",
     "Phễu", "Tỷ lệ chuyển đổi qua từng bước, đánh dấu điểm nghẽn."),
    ("flow-stage-gate", "w1-board-08", "w1-tech-06-0", "Gated rollout", "Stages with the condition to pass each gate.",
     "Triển khai theo cổng", "Các giai đoạn và điều kiện để qua từng cổng."),
    ("timeline-gantt", "example-board-08", "example-tech-05-1", "Timeline", "Work on a calendar (Gantt), from the worked example.",
     "Lịch trình", "Công việc trên trục thời gian (Gantt), lấy từ ví dụ mẫu."),
    ("radar", "w2-board-03", "w2-tech-06-0", "Radar", "Several options scored on the same axes.",
     "Radar", "Nhiều phương án chấm điểm trên cùng các trục."),
    ("pillars", "w2-board-02", "w2-tech-04-0", "Pillars", "Three to six pillars, each with its figure.",
     "Trụ cột", "Ba đến sáu trụ cột, mỗi trụ có con số riêng."),
    ("hub", "w2-board-04", "w2-tech-02-0", "Hub", "One core with the parts around it.",
     "Trung tâm và các nhánh", "Một phần cốt lõi ở giữa, các phần khác nối vào xung quanh."),
    ("cause-whys", "w2-board-01", "w2-tech-00-0", "Root-cause chain", "Repeated whys (5 Whys) from the symptom to the root cause.",
     "Chuỗi nguyên nhân gốc", "Hỏi “tại sao” nhiều lần (5 Whys), từ triệu chứng đến nguyên nhân gốc."),
    ("cause-fishbone", "w2-board-07", "w2-tech-06-1", "Fishbone", "Causes grouped by category.",
     "Sơ đồ xương cá", "Các nguyên nhân gom theo nhóm."),
    ("cause-forces", "w2-board-05", "w2-tech-01-0", "Forces", "What pushes the change and what holds it back.",
     "Các lực", "Lực đẩy thay đổi và lực giữ hiện trạng."),
    ("canvas-fit", "w3-board-03", "w3-tech-01-0", "Fit canvas", "Customer needs matched to what the offer gives.",
     "Khung khớp giá trị", "Nhu cầu khách hàng đặt cạnh điều sản phẩm mang lại."),
    ("canvas-buckets", "w3-board-05", "w3-tech-02-0", "Priority canvas", "Features sorted into priority groups (MoSCoW, Kano).",
     "Khung ưu tiên", "Tính năng chia vào các nhóm ưu tiên (MoSCoW, Kano)."),
    ("canvas-scorecard", "w3-board-00", "w3-tech-04-1", "Scorecard", "Objectives with their measures, actual against target.",
     "Bảng điểm", "Mục tiêu và chỉ số đo, thực tế so với mục tiêu."),
    ("flow-sipoc", "w3-board-07", "w3-tech-03-0", "SIPOC", "Suppliers, inputs, process, outputs and customers.",
     "SIPOC", "Nhà cung cấp, đầu vào, quy trình, đầu ra và khách hàng."),
    ("flow-value-chain", "w3-board-04", "w3-tech-00-0", "Value chain", "Primary and support activities.",
     "Chuỗi giá trị", "Hoạt động chính và hoạt động hỗ trợ."),
    ("tree", "w3-board-01", "w3-tech-05-0", "Cost / revenue tree", "A figure broken into its drivers, several levels deep.",
     "Cây chi phí / doanh thu", "Một con số tách thành các yếu tố tạo nên nó, nhiều tầng."),
    ("kpi-tree", "example-board-02", "example-tech-04-2", "KPI tree", "The goal with the figures that drive it, from the worked example.",
     "Cây chỉ số", "Mục tiêu và các con số dẫn tới nó, lấy từ ví dụ mẫu."),
    ("meter-gauge", "example-board-07", "example-tech-04-3", "Gauge", "A stop threshold with its continue and stop zones, from the worked example.",
     "Đồng hồ đo", "Một ngưỡng dừng với vùng tiếp tục và vùng dừng, lấy từ ví dụ mẫu."),
    ("journey", "example-board-04", "example-tech-05-0", "Customer journey", "Steps the customer takes, from the worked example.",
     "Hành trình khách hàng", "Các bước khách hàng đi qua, lấy từ ví dụ mẫu."),
]

TEXT = {
    "en": dict(
        file="README.md", next="## Install at a glance", h="## Layout gallery",
        intro="Every slide arrangement and picture block the board deck and the requirements document can draw since "
              "0.1.11. Each one is drawn from `exports/data.json` in a fixed template, with every value from the data. "
              "The screens come from fictional retail data in Vietnamese (`scripts/readme_gallery_data/` and the worked "
              "example); every company and figure is made up. In the requirements document the same block is drawn "
              "as a table or a simpler diagram. Click an image to open it at full size.",
        h1="### Slide arrangements", h2="### Picture blocks", th1="| Arrangement | Board deck |",
        th2="| Block | Board deck | Requirements document |",
        none="The example data puts this block on the board deck only.", board="board deck", tech="requirements document"),
    "vi": dict(
        file="README.vi.md", next="## Cài nhanh", h="## Bộ sưu tập bố cục",
        intro="Mọi kiểu sắp xếp slide và khối hình mà bản trình bày và tài liệu yêu cầu vẽ được từ bản 0.1.11. Mỗi khối "
              "được vẽ từ `exports/data.json` trong một mẫu cố định, mọi giá trị đều lấy từ dữ liệu. Ảnh chụp từ dữ liệu "
              "bán lẻ giả định bằng tiếng Việt (`scripts/readme_gallery_data/` và ví dụ mẫu); mọi công ty và con số "
              "trong đó đều hư cấu. Trong tài liệu yêu cầu, cùng khối đó được vẽ thành bảng hoặc hình đơn giản hơn. "
              "Bấm vào ảnh để xem cỡ đầy đủ.",
        h1="### Các kiểu sắp xếp slide", h2="### Các khối hình", th1="| Kiểu sắp xếp | Bản trình bày |",
        th2="| Khối | Bản trình bày | Tài liệu yêu cầu |",
        none="Dữ liệu mẫu chỉ đặt khối này trên bản trình bày.", board="bản trình bày", tech="tài liệu yêu cầu"),
}


def images():
    """Published file name -> shot name, one entry per distinct image."""
    out = {}
    for stem, board, tech, *_ in BLOCKS:
        out.setdefault(board, f"{stem}-board.png")
        if tech:
            out[tech] = f"{stem}-tech.png"
    for stem, shot, *_ in ARRANGEMENTS:
        out.setdefault(shot, f"{stem}-board.png")
    return {name: shot for shot, name in out.items()}


def file_for(shot):
    return next(name for name, s in images().items() if s == shot)


def sources(work):
    work = Path(work) / "src"
    work.mkdir(parents=True, exist_ok=True)
    for doc, rel in DATA.items():
        data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        if doc in TECH_COPIES:
            board = {}
            for slide in data["board"]["slides"]:
                for block in slide.get("blocks", []):
                    board.setdefault(block.get("form") or block.get("kind") or block.get("type"), block)  # the first, as in BLOCKS
            for sec in data["tech"]["sections"]:
                if sec["id"] in TECH_COPIES[doc]:
                    content = sec["content"]
                    content = [{"type": "text", "text": content}] if isinstance(content, str) and content else list(content or [])
                    for key in TECH_COPIES[doc][sec["id"]]:
                        block = copy.deepcopy(board[key])
                        block.pop("id", None)
                        block.pop("place", None)
                        content.append(block)
                    sec["content"] = content
        payload = json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c")
        for view in ("board-deck", "tech-prd"):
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
    lines = [t["h"], "", t["intro"], "", t["h1"], "", t["th1"], "|---|---|"]
    for row in ARRANGEMENTS:
        name, cap = row[i], row[i + 1]
        lines.append(f"| **{name}**<br>{cap} | {link(file_for(row[1]), name + ' — ' + t['board'])} |")
    lines += ["", t["h2"], "", t["th2"], "|---|---|---|"]
    for stem, board, tech, *text in BLOCKS:
        name, cap = text[i - 2], text[i - 1]
        tech_cell = link(file_for(tech), name + " — " + t["tech"]) if tech else t["none"]
        lines.append(f"| **{name}**<br>{cap} | {link(file_for(board), name + ' — ' + t['board'])} | {tech_cell} |")
    return "\n".join(lines) + "\n\n"


def readme():
    for lang, t in TEXT.items():
        path = ROOT / t["file"]
        text = path.read_text(encoding="utf-8")
        if t["h"] in text:
            text = text[:text.index(t["h"])] + text[text.index(t["next"]):]
        text = text.replace(t["next"], section(lang) + t["next"], 1)
        path.write_text(text, encoding="utf-8")
    print("README.md and README.vi.md gallery sections written")


if __name__ == "__main__":
    commands = {"sources": sources, "collect": collect, "readme": readme}
    if len(sys.argv) < 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]](*sys.argv[2:])
