  // vibebiz part: lib-w3
  // ---- Wave 3 rich layout blocks: canvas (fit/buckets/scorecard), flow (sipoc/value-chain), multi-level tree, chart (slope/bullet) ----

  function w3t(vi, en) {
    return isVi ? vi : en;
  }

  function w3GapMark(gapVal, ctx) {
    var field = typeof gapVal === "string" ? gapVal : "";
    if (field && ctx.shownGaps && ctx.shownGaps.indexOf(field) < 0) ctx.shownGaps.push(field);
    return gapBadge(field);
  }

  function w3ChartNote(b, figs, ctx, periodsShown) {
    if (ctx.role !== "doc" && ctx.sources && str(b.source) && ctx.sources.indexOf(str(b.source)) < 0) {
      ctx.sources.push(str(b.source));
    }
    var cap = periodsShown ? chartCaption(str(b.source) || w3CollectSources(figs, ""), []) :
      chartCaption(b.source, figs);
    var hasPeriod = figs.some(function (f) { return f && f.period; });
    if (!hasPeriod && b.period) {
      cap.appendChild(document.createTextNode("; " + t("periodLower") + ": " + str(b.period)));
    }
    return cap;
  }

  function w3CollectSources(figList, fallbackSource) {
    var seen = [];
    figList.forEach(function (f) {
      if (f && f.source && seen.indexOf(str(f.source)) < 0) seen.push(str(f.source));
    });
    if (!seen.length && fallbackSource) seen.push(str(fallbackSource));
    return seen.join("; ");
  }

  function w3CollectPeriods(figList, fallbackPeriod) {
    var seen = [];
    figList.forEach(function (f) {
      if (f && f.period && seen.indexOf(str(f.period)) < 0) seen.push(str(f.period));
    });
    if (!seen.length && fallbackPeriod) seen.push(str(fallbackPeriod));
    return seen.join(", ");
  }

  function w3ValSpan(ctx, id, short) {
    var f = useFig(ctx, str(id));
    if (!f) return { f: null, node: el("span", "missing", t("missingFigure", { id: str(id) })) };
    var wrap = document.createDocumentFragment();
    var val = el("span", "fig-inline", short ? figText(f, true) : formatValue(f));
    val.setAttribute("data-figure", str(id));
    wrap.appendChild(val);
    if (isEstimate(f)) wrap.appendChild(estimateBadge());
    return { f: f, node: wrap };
  }

  // The figure's own period beside its value (UI round 8): two series of one metric (actual and target,
  // before and after) are read in place without the register. Only the figure's existing period is shown.
  function w3WithPeriod(ctx, span) {
    if (ctx && ctx.seriesPeriod && span.f && str(span.f.period)) {
      // Value, then its period, then any badge.
      var kids = Array.prototype.slice.call(span.node.childNodes);
      var node = document.createDocumentFragment();
      node.appendChild(kids[0]);
      node.appendChild(el("span", "vb-val-period", str(span.f.period)));
      kids.slice(1).forEach(function (k) { node.appendChild(k); });
      span.node = node;
    }
    return span;
  }

  function w3DocTable(b, columns, rows, figs, ctx, cls) {
    var fig = el("figure", "chart vb-chart-doc" + (cls ? " " + cls : ""));
    addNote(fig, blockTitle(b));
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    // A series heading may carry its period: { text, period }; the period is a unit of its own, so a narrow
    // heading puts it on its own line rather than breaking inside "2026-Q4" (UI round 9).
    columns.forEach(function (c) {
      if (!isObj(c)) { hr.appendChild(el("th", null, c)); return; }
      var th = el("th", str(c.cls) || null, str(c.text));
      if (str(c.period)) {
        th.appendChild(el("span", "vb-th-sep", " · "));
        th.appendChild(el("span", "vb-th-period", str(c.period)));
      }
      hr.appendChild(th);
    });
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    rows.forEach(function (row) {
      var tr = el("tr");
      if (row._hl) tr.className = "is-hl";
      row.cells.forEach(function (cell) {
        var td = el("td");
        if (cell && cell.cls) td.className = cell.cls;
        if (cell && cell.node) td.appendChild(cell.node);
        else td.appendChild(richText(cell, ctx));
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
      if (row.prov) {
        var pr = el("tr", "vb-row-prov" + (row._hl ? " is-hl" : ""));
        var pc = el("td", null, row.prov);
        pc.setAttribute("colspan", String(columns.length));
        pr.appendChild(pc);
        tbody.appendChild(pr);
      }
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    fig.appendChild(tblWrap);
    addNote(fig, w3ChartNote(b, figs, ctx));
    return fig;
  }
