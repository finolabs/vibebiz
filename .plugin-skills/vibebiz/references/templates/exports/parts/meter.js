  // vibebiz part: meter

  // Gauge in the tech document: the threshold and the zones as a table.
  function meterGaugeDoc(b, ctx) {
    var id = "{{" + str(b.threshold_ref) + "}}";
    var rows = [[t("threshold"), id]];
    if (b.below) rows.push([str(b.below), "≤ " + id]);
    if (b.above) rows.push([str(b.above), "> " + id + (b.note ? " (" + str(b.note) + ")" : "")]);
    if (b.ref) rows.push([str(b.label) || t("colValue"), "{{" + str(b.ref) + "}}"]);
    var wrap = el("div", "gauge-doc");
    if (b.label) wrap.appendChild(el("div", "block-title", str(b.label)));
    wrap.appendChild(table([], rows, ctx));
    addNote(wrap, sourceNote(b.source, [figOf(str(b.threshold_ref))], ctx));
    return wrap;
  }
  register("meter", function (b, ctx) {
    if (b.form === "gauge" && b.threshold_ref) return meterGaugeDoc(b, ctx);
    var fig = el("figure", "meter");
    var f = useFig(ctx, str(b.ref));
    var m = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
    var head = el("div", "meter-head");
    if (f) {
      var text = formatValue(f);
      if (m) text = (str(f.unit) === str(m.unit) ? formatPlain(f) : formatValue(f)) + " / " + formatValue(m);
      head.appendChild(el("span", "meter-value", text));
    } else {
      head.appendChild(el("span", "missing", t("missingFigure", { id: str(b.ref) })));
    }
    if (b.max_ref && !m) head.appendChild(el("span", "missing", t("missingFigure", { id: str(b.max_ref) })));
    if (b.label) head.appendChild(el("span", "meter-label", str(b.label)));
    fig.appendChild(head);
    var max = isNum(m) ? m.value : (f && str(f.unit) === "%" ? 100 : 0);
    if (isNum(f) && max > 0) {
      var pct = clamp((f.value / max) * 100, 0, 100);
      var svg = svgEl("svg", { "aria-hidden": "true", focusable: "false", "class": "meter-svg" });
      svg.appendChild(svgEl("rect", { x: -8, y: 0, width: "100%", height: "100%", rx: 6, "class": "meter-track", style: "width:calc(100% + 8px)" }));
      svg.appendChild(svgEl("rect", { x: -8, y: 0, width: pct.toFixed(2) + "%", height: "100%", rx: 6, "class": "meter-fill", style: "width:calc(" + pct.toFixed(2) + "% + 8px)" }));
      fig.appendChild(svg);
    }
    if (isEstimate(f) || isEstimate(m)) fig.appendChild(estimateBadge());
    addNote(fig, sourceNote(b.source, [f, m], ctx));
    return fig;
  });
