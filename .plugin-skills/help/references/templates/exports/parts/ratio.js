  // vibebiz part: ratio
  register("ratio", function (b, ctx) {
    var f = useFig(ctx, str(b.ref));
    var m = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
    var total = Math.round(Number(b.total));
    if (!(total >= 2 && total <= 10)) total = 5;
    var max = isNum(m) && m.value > 0 ? m.value : (f && str(f.unit) === "%" ? 100 : 0);
    var on = isNum(f) && max > 0 ? Math.round(clamp(f.value / max, 0, 1) * total) : -1;
    var fig = el("figure", "ratio");
    if (ctx.role !== "doc" && on >= 0) {
      var svg = svgEl("svg", { viewBox: "0 0 " + (total * 76 - 4) + " 120", "class": "ratio-svg", role: "img" });
      svg.setAttribute("aria-label", t("ratioOf", { n: on, total: total }) + (b.label ? ", " + str(b.label) : ""));
      for (var i = 0; i < total; i++) {
        var g = svgEl("g", { "class": i >= total - on ? "ratio-on" : "ratio-off", transform: "translate(" + (i * 76) + " 0)" });
        g.appendChild(svgEl("circle", { cx: 36, cy: 26, r: 20 }));
        g.appendChild(svgEl("path", { d: "M4 116c0-30 14-52 32-52s32 22 32 52z" }));
        svg.appendChild(g);
      }
      fig.appendChild(svg);
    }
    var head = el("div", "ratio-head");
    head.appendChild(figNode(ctx, str(b.ref), ctx.role === "doc" ? "fig-inline" : "ratio-value", true));
    if (b.label) { var lab = el("div", "ratio-label"); lab.appendChild(richText(b.label, ctx)); head.appendChild(lab); }
    fig.appendChild(head);
    if (b.max_ref && !m) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.max_ref) })));
    if (isEstimate(f) || isEstimate(m)) fig.appendChild(estimateBadge());
    return fig;
  });
