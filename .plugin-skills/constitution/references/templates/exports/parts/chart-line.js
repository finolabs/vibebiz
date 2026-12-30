  // vibebiz part: chart-line

  function lineChart(b, ctx) {
    var fig = el("figure", "chart");
    addNote(fig, blockTitle(b));
    var items = figItems(b);
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var pts = [];
    var figs = [];
    var missing = [];
    items.forEach(function (it) {
      var f = useFig(ctx, str(it.ref));
      figs.push(f);
      if (isNum(f)) pts.push({ f: f, label: str(it.caption || it.ref) });
      else missing.push(str(it.ref));
    });
    var W = 480, H = 220, PADX = 30, TOP = 34, BOTTOM = 34;
    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "line-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + pts.map(function (p) { return p.label + " " + formatValue(p.f); }).join(", ") + (tg ? "; " + targetText(tg) : ""));
    var ink = tg ? " is-ink" : "";
    if (pts.length) {
      var vals = pts.map(function (p) { return p.f.value; });
      if (tv !== null) vals.push(tv);
      var lo = minOf(vals);
      var hi = maxOf(vals);
      if (hi === lo) { hi += 1; lo -= 1; }
      var pad = (hi - lo) * 0.3;
      lo -= pad; hi += pad;
      var x = function (i) { return pts.length === 1 ? W / 2 : PADX + i * (W - 2 * PADX) / (pts.length - 1); };
      var y = function (v) { return TOP + (1 - (v - lo) / (hi - lo)) * (H - TOP - BOTTOM); };
      svg.appendChild(svgEl("line", { x1: 0, x2: W, y1: H - BOTTOM + 8, y2: H - BOTTOM + 8, "class": "line-base" }));
      if (tv !== null) {
        svg.appendChild(svgEl("line", { x1: 0, x2: W, y1: y(tv).toFixed(1), y2: y(tv).toFixed(1), "class": "line-target" }));
        // Inset from the right edge so the last glyph and its halo stay inside a narrow section (UI round 4).
        var tl = svgEl("text", { x: W - 6, y: (y(tv) - 8).toFixed(1), "text-anchor": "end", "font-size": 14, "class": "line-target-label" });
        // The target's name is its own element, so the tech record names it as the board does (2c).
        if (tg.label) { var tn = svgEl("tspan", {}); tn.textContent = tg.label; tl.appendChild(tn); tl.appendChild(document.createTextNode(" ")); }
        tl.appendChild(document.createTextNode(tg.f ? figText(tg.f, true) : t("missingFigure", { id: tg.id })));
        svg.appendChild(tl);
      }
      var d = pts.map(function (p, i) { return (i ? "L" : "M") + x(i).toFixed(1) + " " + y(p.f.value).toFixed(1); }).join(" ");
      svg.appendChild(svgEl("path", { d: d, "class": "line-path" + ink }));
      pts.forEach(function (p, i) {
        svg.appendChild(svgEl("circle", { cx: x(i).toFixed(1), cy: y(p.f.value).toFixed(1), r: 4.5, "class": "line-dot" + ink }));
        // A label sits below its dot when every neighbour is higher, so the stroke never runs through it.
        var nb = [pts[i - 1], pts[i + 1]].filter(Boolean);
        var below = nb.length > 0 && nb.every(function (q) { return q.f.value > p.f.value; });
        var val = svgEl("text", { x: x(i).toFixed(1), y: (y(p.f.value) + (below ? 24 : -12)).toFixed(1), "text-anchor": "middle", "font-size": 15, "class": "line-val" });
        val.textContent = formatValue(p.f);
        svg.appendChild(val);
        var lab = svgEl("text", { x: x(i).toFixed(1), y: H - 6, "text-anchor": "middle", "font-size": 13, "class": "line-x" });
        lab.textContent = p.label;
        svg.appendChild(lab);
      });
    }
    fig.appendChild(svg);
    if (pts.some(function (p) { return isEstimate(p.f); }) || (tg && isEstimate(tg.f))) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    if (tg) figs.push(tg.f);
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("chart/line", function (b, ctx) { return lineChart(b, ctx); });
