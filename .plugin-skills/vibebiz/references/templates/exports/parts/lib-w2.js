  // vibebiz part: lib-w2
  // ---- Wave 2 rich layout blocks: radar, pillars, hub, cause (whys/fishbone/forces) ----

  function w2t(vi, en) {
    return isVi ? vi : en;
  }

  function w2GapMark(gapVal, ctx) {
    var field = typeof gapVal === "string" ? gapVal : "";
    if (field && ctx.shownGaps && ctx.shownGaps.indexOf(field) < 0) ctx.shownGaps.push(field);
    return gapBadge(field);
  }

  function w2ValSpan(ctx, id, short) {
    var f = useFig(ctx, str(id));
    if (!f) return { f: null, node: el("span", "missing", t("missingFigure", { id: str(id) })) };
    var wrap = document.createDocumentFragment();
    var val = el("span", "fig-inline", short ? figText(f, true) : formatValue(f));
    val.setAttribute("data-figure", str(id));
    wrap.appendChild(val);
    if (isEstimate(f)) wrap.appendChild(estimateBadge());
    return { f: f, node: wrap };
  }
