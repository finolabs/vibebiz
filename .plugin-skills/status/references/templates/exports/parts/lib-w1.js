  // vibebiz part: lib-w1
  // ---- Wave 1 rich layout blocks: matrix, chart (waterfall/hbar/stacked/range), flow (chevron/stage-gate/funnel) ----

  function w1t(vi, en) {
    return isVi ? vi : en;
  }

  function w1GapMark(gapVal, ctx) {
    var field = typeof gapVal === "string" ? gapVal : "";
    if (field && ctx.shownGaps && ctx.shownGaps.indexOf(field) < 0) ctx.shownGaps.push(field);
    return gapBadge(field);
  }

  function w1ChartNote(b, figs, ctx) {
    if (ctx.role !== "doc" && ctx.sources && str(b.source) && ctx.sources.indexOf(str(b.source)) < 0) {
      ctx.sources.push(str(b.source));
    }
    var cap = chartCaption(b.source, figs);
    var hasPeriod = figs.some(function (f) { return f && f.period; });
    if (!hasPeriod && b.period) {
      cap.appendChild(document.createTextNode("; " + t("periodLower") + ": " + str(b.period)));
    }
    return cap;
  }

  function w1CollectSources(figList, fallbackSource) {
    var seen = [];
    figList.forEach(function (f) {
      if (f && f.source && seen.indexOf(str(f.source)) < 0) seen.push(str(f.source));
    });
    if (!seen.length && fallbackSource) seen.push(str(fallbackSource));
    return seen.join("; ");
  }

  function w1CollectPeriods(figList, fallbackPeriod) {
    var seen = [];
    figList.forEach(function (f) {
      if (f && f.period && seen.indexOf(str(f.period)) < 0) seen.push(str(f.period));
    });
    if (!seen.length && fallbackPeriod) seen.push(str(fallbackPeriod));
    return seen.join(", ");
  }

  function w1ValSpan(ctx, id, short) {
    var f = useFig(ctx, str(id));
    if (!f) return { f: null, node: el("span", "missing", t("missingFigure", { id: str(id) })) };
    var wrap = document.createDocumentFragment();
    var val = el("span", "fig-inline", short ? figText(f, true) : formatValue(f));
    val.setAttribute("data-figure", str(id));
    wrap.appendChild(val);
    if (isEstimate(f)) wrap.appendChild(estimateBadge());
    return { f: f, node: wrap };
  }

  function w1NiceDomain(vals, includeZero) {
    var arrVals = vals.filter(function (v) { return typeof v === "number" && isFinite(v); });
    if (includeZero) arrVals.push(0);
    if (!arrVals.length) return [0, 1];
    var lo = minOf(arrVals);
    var hi = maxOf(arrVals);
    if (lo === hi) {
      var pad = Math.max(1, Math.abs(lo) * 0.2);
      return [lo - pad, hi + pad];
    }
    var span = hi - lo;
    return [lo - span * 0.08, hi + span * 0.14];
  }

  function w1ToneClass(tone, allowed, defTone) {
    var s = str(tone);
    return allowed.indexOf(s) >= 0 ? s : defTone;
  }

  // ---- 2. Chart extensions (waterfall, hbar, stacked, range) ----

  function chartDocTable(b, columns, rows, figs, ctx, cls) {
    var fig = el("figure", "chart vb-chart-doc" + (cls ? " " + cls : ""));
    addNote(fig, blockTitle(b));
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    columns.forEach(function (c) { hr.appendChild(isObj(c) ? el("th", c.cls, c.text) : el("th", null, c)); });
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    rows.forEach(function (row) {
      var tr = el("tr");
      if (row._hl) tr.className = "is-hl";
      row.cells.forEach(function (cell) {
        var td = el("td");
        if (cell && cell.cls) td.className = cell.cls;
        if (cell && cell.span > 1) td.setAttribute("colspan", String(cell.span));
        if (cell && cell.label) td.setAttribute("data-label", cell.label);
        if (cell && cell.node) td.appendChild(cell.node);
        else td.appendChild(richText(cell, ctx));
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    fig.appendChild(tblWrap);
    addNote(fig, w1ChartNote(b, figs, ctx));
    return fig;
  }
