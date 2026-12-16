#!/usr/bin/env python3
"""README layout gallery: demo sources, image selection and the README sections.

Development tool; never shipped. Three steps, run from the repository root:

  python3 scripts/readme_gallery.py sources <work>   # demo HTML pages from the built templates
  scripts/readme_gallery_shoot.sh <work>             # PNGs from the shared Chromium (never launches one)
  python3 scripts/readme_gallery.py collect <work>   # copy the catalogued PNGs to assets/demos/layouts/
  python3 scripts/readme_gallery.py readme           # rewrite the gallery section in README.md and README.vi.md

Data comes only from the fictional files listed in DATA: three demo ideas of the gallery's own, the worked example and
the templates' sample data. resolve() picks, for each arrangement, page and block, the first slide and tech block that
draw it (render_harness.js, no browser); a block the data draws on one view only shows a note for the other.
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

# Slide arrangements and pages: (file stem used when no block shares the shot, what to show, en name, en caption,
# vi name, vi caption). "@comp:<composition>" is the first slide drawn in that composition, "@page:<kind>" a page.
# Shots are found by resolve(): a board shot is "<doc>-board-<slide index>", a tech shot
# "<doc>-tech-<section index>-<block index>", as readme_gallery_shoot.sh names them.
ARRANGEMENTS = [
    ("compose-hero-side", "@comp:hero-side", "Picture beside text", "`hero-side`: the main picture with the takeaway beside it. The default.",
     "Hình đặt cạnh chữ", "`hero-side`: hình chính, kết luận đặt bên cạnh. Đây là kiểu mặc định."),
    ("compose-hero-full", "@comp:hero-full", "Full width", "`hero-full`: one wide picture across the slide, for journeys, Gantt charts, flows and fishbones.",
     "Toàn chiều ngang", "`hero-full`: một hình rộng hết slide, dùng cho hành trình khách hàng, lịch trình Gantt, quy trình và sơ đồ xương cá."),
    ("compose-split-50", "@comp:split-50", "Two halves", "`split-50`: two equal sides, for forces and fit canvases.",
     "Hai nửa", "`split-50`: hai nửa bằng nhau, dùng cho sơ đồ các lực và khung khớp giá trị."),
    ("compose-top-kpi-strip", "@comp:top-kpi-strip", "Key figures on top", "`top-kpi-strip`: the slide's key figures in a row above the main picture.",
     "Số chính ở trên", "`top-kpi-strip`: các con số chính xếp thành một hàng phía trên hình chính."),
    ("compose-bento", "@comp:bento", "Tile grid", "`bento`: the picture and its table as tiles.",
     "Lưới ô", "`bento`: hình và bảng số liệu đặt trong các ô."),
    ("compose-focus-banner", "@comp:focus-banner", "Highlight", "`focus-banner`: one large figure for the decision, with two supporting figures.",
     "Điểm nhấn", "`focus-banner`: một con số lớn cho quyết định, kèm hai con số phụ."),
    ("compose-annotated", "@comp:annotated", "Title band", "`annotated`: the title on a dark band, one wide picture below it with its notes.",
     "Dải tiêu đề", "`annotated`: tiêu đề trên dải màu đậm, bên dưới là một hình rộng kèm ghi chú."),
    ("compose-title-rail", "@comp:title-rail", "Title rail", "`title-rail`: the title in a left rail, the picture in the wide column beside it.",
     "Tiêu đề bên trái", "`title-rail`: tiêu đề nằm ở cột trái, hình chính ở cột rộng bên cạnh."),
    ("compose-statement", "@comp:statement", "Statement", "`statement`: a dark slide that states the decision, with one large figure and its supporting figures.",
     "Trang tuyên bố", "`statement`: slide nền đậm nêu quyết định, kèm một con số lớn và các con số phụ."),
    ("page-cover", "@page:cover", "Cover", "The first page: the idea, the decision to approve and the version.",
     "Trang bìa", "Trang đầu: ý tưởng, quyết định cần duyệt và phiên bản."),
    ("page-trace", "@page:trace", "Source trace", "Every figure traced to its source and the slide that uses it.",
     "Truy nguồn số liệu", "Mỗi con số truy về nguồn và slide dùng nó."),
    ("page-closing", "@page:closing", "Closing page", "The decision asked for and the next actions, each with its owner and date.",
     "Trang kết", "Quyết định cần duyệt và các việc tiếp theo, mỗi việc có người làm và hạn."),
]

# Picture blocks: (file stem, block key, en name, en caption, vi name, vi caption). The key is "@<type>" or
# "@<type>:<form or kind>", optionally "@<key>@<doc>" to take it from one demo idea; resolve() finds the first board
# slide and the first tech block that draw it.
BLOCKS = [
    ("matrix-quadrant", "@matrix:quadrant", "2×2 matrix", "Four quadrants with their items.",
     "Ma trận 2×2", "Bốn ô phần tư và các mục trong từng ô."),
    ("matrix-scatter", "@matrix:scatter", "Bubble chart", "Options placed by two figures, bubble size by a third.",
     "Biểu đồ bong bóng", "Phương án đặt theo hai con số, cỡ bong bóng theo số thứ ba."),
    ("matrix-heatmap", "@matrix:heatmap", "RACI heatmap", "Who does what, coloured by role.",
     "Bảng nhiệt RACI", "Ai làm gì, tô màu theo vai trò."),
    ("chart-waterfall", "@chart:waterfall", "Waterfall / bridge", "From today's figure to the expected one, step by step, against a limit.",
     "Thác nước / cầu nối", "Từ con số hôm nay đến con số dự kiến, từng bước cộng trừ, so với mức trần."),
    ("chart-hbar", "@chart:hbar", "Ranked bars",
     "Items sorted by size against a warning line; here a stacked bar shares the slide.",
     "Biểu đồ thanh xếp hạng", "Các mục xếp theo độ lớn, có vạch cảnh báo; slide này đặt thêm biểu đồ thanh chồng bên cạnh."),
    ("chart-range", "@chart:range", "Range", "Low, base and high estimate for each item.",
     "Khoảng ước tính", "Ước tính thấp, cơ sở và cao cho từng mục."),
    ("chart-stacked", "@chart:stacked", "Stacked bars",
     "Parts of a whole per category; on the board it shares the range slide.",
     "Biểu đồ thanh chồng", "Các phần tạo nên tổng của từng nhóm; trên bản trình bày, khối này nằm chung slide với khoảng ước tính."),
    ("chart-slope", "@chart:slope", "Before–after", "Each metric from its start to its end value.",
     "Trước–sau", "Từng chỉ số từ giá trị đầu đến giá trị cuối."),
    ("chart-bullet", "@chart:bullet", "Target", "Actual against target over bands.",
     "So với mục tiêu", "Thực tế so với mục tiêu trên các dải mức."),
    ("flow-chevron", "@flow:chevron", "Process steps", "Stages in order, with the current one marked.",
     "Các bước quy trình", "Các giai đoạn theo thứ tự, đánh dấu bước đang làm."),
    ("flow-funnel", "@flow:funnel", "Funnel", "Conversion from stage to stage, with the bottleneck flagged.",
     "Phễu", "Tỷ lệ chuyển đổi qua từng bước, đánh dấu điểm nghẽn."),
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
    ("meter-gauge", "@meter:gauge", "Gauge", "A stop threshold with its continue and stop zones, from the worked example.",
     "Đồng hồ đo", "Một ngưỡng dừng với vùng tiếp tục và vùng dừng, lấy từ ví dụ mẫu."),
    ("journey", "@journey", "Customer journey", "Steps the customer takes, from the worked example.",
     "Hành trình khách hàng", "Các bước khách hàng đi qua, lấy từ ví dụ mẫu."),
    ("callout", "@callout", "Callout", "One sentence that must not be missed: a guardrail, a risk or the decision.",
     "Ô nhấn mạnh", "Một câu không được bỏ qua: ngưỡng bảo vệ, rủi ro hoặc quyết định."),
    ("chart-bar", "@chart:bar", "Bar chart", "Values side by side against a target line.",
     "Biểu đồ cột", "Các giá trị đặt cạnh nhau, so với vạch mục tiêu."),
    ("chart-line", "@chart:line", "Line chart", "A figure month by month against its target.",
     "Biểu đồ đường", "Một con số theo từng tháng, so với mục tiêu."),
    ("compare", "@compare", "Comparison", "Two figures or two lists side by side, with the change between them.",
     "So sánh", "Hai con số hoặc hai danh sách đặt cạnh nhau, kèm mức thay đổi."),
    ("controls", "@controls", "Controls", "The limits the pilot must stay within, each with its threshold.",
     "Ngưỡng kiểm soát", "Các giới hạn thí điểm phải giữ, mỗi giới hạn có ngưỡng riêng."),
    ("deadline", "@deadline", "Deadline", "The date a decision is needed, marked on its month.",
     "Hạn chót", "Ngày cần ra quyết định, đánh dấu trên lịch tháng."),
    ("figures", "@figures", "Key figures", "Two to four figures, each with its period and source.",
     "Con số chính", "Hai đến bốn con số, mỗi số kèm kỳ và nguồn."),
    ("list", "@list", "List", "Short points; a point that blocks progress is marked.",
     "Danh sách", "Các ý ngắn; ý chặn tiến độ được đánh dấu."),
    ("options", "@options", "Options", "The options weighed, the chosen one marked, with time and cost.",
     "Các phương án", "Các phương án đã cân nhắc, phương án được chọn có đánh dấu, kèm thời gian và chi phí."),
    ("questions", "@questions", "Open questions", "Each question with who answers it and whether it blocks progress.",
     "Câu hỏi mở", "Mỗi câu hỏi kèm người trả lời và có chặn tiến độ hay không."),
    ("ratio", "@ratio", "Share", "A part of a whole, drawn as a grid of a hundred.",
     "Tỷ lệ", "Một phần của tổng thể, vẽ thành lưới một trăm ô."),
    ("stories", "@stories", "User stories", "Who needs what, with the given, when and then checks.",
     "Câu chuyện người dùng", "Ai cần gì, kèm các điều kiện Cho trước, Khi và Thì."),
    ("table", "@table", "Table", "Rows and columns with one source line.",
     "Bảng", "Hàng và cột, kèm một dòng nguồn."),
    ("timeline-steps", "@timeline:steps", "Milestones", "Milestones in order, each with its date.",
     "Các mốc thời gian", "Các mốc theo thứ tự, mỗi mốc kèm ngày."),
    ("defs", "@defs", "Glossary", "Terms the reader may not know, each with its meaning.",
     "Thuật ngữ", "Các thuật ngữ người đọc có thể chưa biết, mỗi từ kèm nghĩa."),
    ("meter-donut", "@meter:donut", "Progress ring", "How much of a whole is done, as a ring.",
     "Vòng tiến độ", "Đã xong bao nhiêu phần của tổng thể, vẽ thành vòng tròn."),
]

TEXT = {
    "en": dict(
        file="README.md", next="## Install at a glance", h="## Layout gallery",
        intro="The board deck is designed slide by slide for each idea. The gallery below shows the fixed layouts: "
              "the requirements document, the working page, and the simple deck vibebiz makes where a session "
              "cannot view a page. It covers every slide arrangement and page they draw, and every picture block "
              "except plain text and the gap marker, which can appear on any slide. Each one is drawn from "
              "`exports/data.json` in a fixed template, with every value from the data. The screens come from "
              "fictional retail data in Vietnamese (`scripts/readme_gallery_data/`, the worked example and the "
              "templates' sample data); every company and figure is made up. In the requirements document the same "
              "block is drawn as a table or a simpler diagram. Click an image to open it at full size.",
        fold="Show the fixed layouts",
        h1="### Slide arrangements and pages", h2="### Picture blocks", th1="| Arrangement or page | Board deck |",
        th2="| Block | Board deck | Requirements document |",
        none="The example data puts this block on the board deck only.",
        noboard="The example data puts this block in the requirements document only.", board="board deck", tech="requirements document"),
    "vi": dict(
        file="README.vi.md", next="## Cài nhanh", h="## Bộ sưu tập bố cục",
        intro="Bản trình bày được thiết kế riêng từng trang cho mỗi ý tưởng. Bộ sưu tập dưới đây là các mẫu cố "
              "định, dùng cho tài liệu yêu cầu, trang đang làm và bản trình bày đơn giản khi phiên làm việc không "
              "xem được trang. Gồm mọi kiểu sắp xếp slide và trang mà các mẫu này vẽ được, cùng mọi khối hình trừ "
              'đoạn chữ thường và dấu "chưa làm rõ", vốn có thể xuất hiện trên bất kỳ slide nào. Mỗi khối được vẽ '
              "từ `exports/data.json` trong một mẫu cố định, mọi giá trị đều lấy từ dữ liệu. Ảnh chụp từ dữ liệu "
              "bán lẻ giả định bằng tiếng Việt (`scripts/readme_gallery_data/`, ví dụ mẫu và dữ liệu mẫu của các "
              "mẫu trang); mọi công ty và con số trong đó đều hư cấu. Trong tài liệu yêu cầu, cùng khối đó được vẽ "
              "thành bảng hoặc hình đơn giản hơn. Bấm vào ảnh để xem cỡ đầy đủ.",
        fold="Xem các mẫu cố định",
        h1="### Các kiểu sắp xếp slide và các trang", h2="### Các khối hình", th1="| Kiểu sắp xếp hoặc trang | Bản trình bày |",
        th2="| Khối | Bản trình bày | Tài liệu yêu cầu |",
        none="Dữ liệu mẫu chỉ đặt khối này trên bản trình bày.",
        noboard="Dữ liệu mẫu chỉ đặt khối này trong tài liệu yêu cầu.", board="bản trình bày", tech="tài liệu yêu cầu"),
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
    """Per demo idea: its board shots with the slide's composition or page and block keys, and its tech shots
    with their block keys, in the order readme_gallery_shoot.sh names them."""
    if _CATALOG:
        return _CATALOG
    for doc, rel in DATA.items():
        data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        slides = data["board"]["slides"]
        board = []
        for i, cls in enumerate(re.findall(r'<section class="(slide[^"]*)"', _markup("board-deck", rel))):
            comp = re.search(r"\bcomp-([a-z0-9-]+)", cls)
            page = "cover" if "is-cover" in cls else "trace" if "layout-trace" in cls else \
                "closing" if "layout-closing" in cls else None
            blocks = slides[i - 1].get("blocks", []) if 0 < i <= len(slides) and not page else []
            keys = set().union(*[_keys(b) for b in blocks if isinstance(b, dict)]) if blocks else set()
            board.append({"shot": "%s-board-%02d" % (doc, i), "comp": comp.group(1) if comp else None, "page": page,
                          "keys": keys, "n": len(blocks)})
        by_id = {sec["id"]: sec for sec in data["tech"]["sections"] if isinstance(sec, dict)}
        ids = re.findall(r'<section class="doc-section[^"]*" id="sec-([^"]+)"', _markup("tech-prd", rel))
        tech = []
        for si, sid in enumerate(ids[:9]):
            content = by_id.get(sid, {}).get("content")
            blocks = [b for b in (content if isinstance(content, list) else []) if isinstance(b, dict) and b.get("type") != "text"]
            for k, b in enumerate(blocks):
                tech.append({"shot": "%s-tech-%02d-%d" % (doc, si, k), "keys": _keys(b)})
        _CATALOG[doc] = {"board": board, "tech": tech}
    return _CATALOG


def resolve(key):
    """(board shot or None, tech shot or None) for an "@..." key."""
    key, _, only = key.partition("@")[2].partition("@")
    docs = [only] if only else list(DATA)
    cat = catalog()
    if key.startswith("comp:") or key.startswith("page:"):
        kind, name = key.split(":", 1)
        hits = [s for d in docs for s in cat[d]["board"] if s[kind] == name]
        return (min(hits, key=lambda s: s["n"])["shot"] if hits else None), None
    want = "@" + key
    boards = [s for d in docs for s in cat[d]["board"] if want in s["keys"]]
    techs = [s for d in docs for s in cat[d]["tech"] if want in s["keys"]]
    return (min(boards, key=lambda s: s["n"])["shot"] if boards else None), (techs[0]["shot"] if techs else None)


def rows():
    """ARRANGEMENTS and BLOCKS with their shots: (stem, board shot, tech shot, en name, en cap, vi name, vi cap)."""
    arr = [(r[0], resolve(r[1])[0], None) + tuple(r[2:]) for r in ARRANGEMENTS]
    blk = [(r[0],) + resolve(r[1]) + tuple(r[2:]) for r in BLOCKS]
    missing = [r[0] for r in arr + blk if not r[1] and not r[2]]
    if missing:
        sys.exit("no demo data draws: " + ", ".join(missing))
    return arr, blk


def images():
    """Published file name -> shot name, one entry per distinct image."""
    out = {}
    arr, blk = rows()
    for stem, board, tech, *_ in blk:
        if board:
            out.setdefault(board, f"{stem}-board.png")
        if tech:
            out[tech] = f"{stem}-tech.png"
    for stem, shot, *_ in arr:
        out.setdefault(shot, f"{stem}-board.png")
    return {name: shot for shot, name in out.items()}


def file_for(shot):
    return next(name for name, s in images().items() if s == shot)


def sources(work):
    work = Path(work) / "src"
    work.mkdir(parents=True, exist_ok=True)
    for doc, rel in DATA.items():
        data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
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
    lines = [t["h"], "", t["intro"], "", "<details>", f"<summary>{t['fold']}</summary>", "", t["h1"], "", t["th1"], "|---|---|"]
    arr, blk = rows()
    for row in arr:
        name, cap = row[i + 1], row[i + 2]
        lines.append(f"| **{name}**<br>{cap} | {link(file_for(row[1]), name + ' — ' + t['board'])} |")
    lines += ["", t["h2"], "", t["th2"], "|---|---|---|"]
    for stem, board, tech, *text in blk:
        name, cap = text[i - 2], text[i - 1]
        tech_cell = link(file_for(tech), name + " — " + t["tech"]) if tech else t["none"]
        board_cell = link(file_for(board), name + " — " + t["board"]) if board else t["noboard"]
        lines.append(f"| **{name}**<br>{cap} | {board_cell} | {tech_cell} |")
    return "\n".join(lines) + "\n\n</details>\n\n"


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
