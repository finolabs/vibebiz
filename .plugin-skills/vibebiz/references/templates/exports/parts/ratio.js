  // vibebiz part: ratio
  // Ratio in plain words: the figure, then its label; the grid of cells went with the fixed deck (spec 013).
  register("ratio", function (b, ctx) {
    var f = useFig(ctx, str(b.ref));
    var m = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
    var fig = el("figure", "ratio");
    var head = el("div", "ratio-head");
    var val = el("div", "ratio-num");
    val.appendChild(figNode(ctx, str(b.ref), "fig-inline", true));
    head.appendChild(val);
    if (b.label) {
      var lab = el("div", "ratio-label");
      lab.appendChild(richText(b.label, ctx));
      head.appendChild(lab);
    }
    fig.appendChild(head);
    if (b.max_ref && !m) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.max_ref) })));
    if (isEstimate(f) || isEstimate(m)) fig.appendChild(estimateBadge());
    return fig;
  });
