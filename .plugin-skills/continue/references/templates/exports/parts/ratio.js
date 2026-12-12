  // vibebiz part: ratio
  // Ratio as a precise waffle (Tableau's "precise waffle"; spec 009 2b, ratio A): 100 cells of 1% each, exactly
  // as many in ink as the rounded value (18 → 18 cells, never rounded to a group), the rest in the soft accent. When
  // the data gives `total` and it splits the ten rows evenly (2, 5 or 10), each part is a band of rows with a
  // wider gap between bands. The complement is drawn, never printed as a number.
  var RATIO_PARTS = {
    vi: { 2: "năm hàng là một nửa", 5: "hai hàng là một phần năm", 10: "mỗi hàng là một phần mười" },
    en: { 2: "five rows are one half", 5: "two rows are one fifth", 10: "each row is one tenth" }
  };
  register("ratio", function (b, ctx) {
    var f = useFig(ctx, str(b.ref));
    var m = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
    var total = Math.round(Number(b.total));
    var group = total === 2 || total === 5 || total === 10 ? 10 / total : 0;
    var max = isNum(m) && m.value > 0 ? m.value : (f && str(f.unit) === "%" ? 100 : 0);
    var on = isNum(f) && max > 0 ? Math.round(clamp(f.value / max, 0, 1) * 100) : -1;
    var fig = el("figure", "ratio");
    if (ctx.role !== "doc" && on >= 0) {
      var cell = 16, gap = 4, band = 12;
      var bands = group ? total : 1;
      var h = 10 * cell + 9 * gap + (bands - 1) * (band - gap);
      var svg = svgEl("svg", { viewBox: "0 0 " + (10 * cell + 9 * gap) + " " + h, "class": "ratio-svg", role: "img", preserveAspectRatio: "xMinYMin meet",
        "data-on": String(on), "data-groups": String(bands) });
      svg.setAttribute("aria-label", t("ratioOf", { n: on, total: 100 }) + (b.label ? ", " + str(b.label) : ""));
      for (var i = 0; i < 100; i++) {
        var row = Math.floor(i / 10), col = i % 10;
        var y = row * (cell + gap) + (group ? Math.floor(row / group) * (band - gap) : 0);
        svg.appendChild(svgEl("rect", { x: col * (cell + gap), y: y, width: cell, height: cell, rx: 2,
          "class": i < on ? "ratio-cell is-on" : "ratio-cell" }));
      }
      fig.appendChild(svg);
    }
    var head = el("div", "ratio-head");
    var val = el("div", "ratio-num");
    val.appendChild(figNode(ctx, str(b.ref), ctx.role === "doc" ? "fig-inline" : "ratio-value", true));
    if (ctx.role !== "doc" && (isEstimate(f) || isEstimate(m))) val.appendChild(estimateBadge());
    head.appendChild(val);
    if (b.label) {
      var lab = el("div", "ratio-label");
      if (ctx.role !== "doc" && on >= 0) { var sw = el("i", "ratio-sw"); sw.setAttribute("aria-hidden", "true"); lab.appendChild(sw); }
      lab.appendChild(richText(b.label, ctx));
      head.appendChild(lab);
    }
    // How to read the grid, from `total` only.
    if (ctx.role !== "doc" && on >= 0 && group) head.appendChild(el("p", "ratio-read", (isVi ? "Mỗi ô là 1%; " : "Each cell is 1%; ") + RATIO_PARTS[isVi ? "vi" : "en"][total] + "."));
    fig.appendChild(head);
    if (b.max_ref && !m) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.max_ref) })));
    if (ctx.role === "doc" && (isEstimate(f) || isEstimate(m))) fig.appendChild(estimateBadge());
    return fig;
  });
