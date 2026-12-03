  // vibebiz part: matrix-heatmap

  function matrixHeatmap(b, ctx) {
    var cols = arr(b.columns);
    var rows = arr(b.rows).filter(isObj);
    if (!cols.length || !rows.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-heatmap-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table", "vb-heatmap");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", "vb-hm-corner", str(b.corner)));
    cols.forEach(function (c) { hr.appendChild(el("th", null, str(c))); });
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    rows.forEach(function (row) {
      var tr = el("tr");
      var rth = el("th", "vb-hm-rowhead");
      rth.setAttribute("scope", "row");
      rth.appendChild(richText(row.label, ctx));
      tr.appendChild(rth);
      var cells = arr(row.cells);
      cols.forEach(function (_, ci) {
        var rawCell = cells[ci];
        var cell = isObj(rawCell) ? rawCell : (typeof rawCell === "string" || typeof rawCell === "number" ? { text: str(rawCell) } : null);
        var tone = cell ? w1ToneClass(cell.tone, ["strong", "medium", "low", "risk", "neutral"], "neutral") : "neutral";
        var td = el("td", "vb-hm-cell is-tone-" + tone);
        if (!cell || cell.gap === true) {
          td.appendChild(w1GapMark(cell && cell.gap, ctx));
        } else {
          var inner = el("div", "vb-hm-cell-inner");
          // The grade is also written as text, so colour never carries it alone.
          var gradeKey = { strong: "hmStrong", medium: "hmMedium", low: "hmLow", risk: "hmRisk" }[tone];
          if (cell.code) inner.appendChild(el("span", "vb-pill vb-pill-" + tone, str(cell.code)));
          else if (gradeKey) inner.appendChild(el("span", "vb-pill vb-pill-" + tone, t(gradeKey)));
          if (cell.ref) {
            var res = w1ValSpan(ctx, str(cell.ref), ctx.role !== "doc");
            figs.push(res.f);
            inner.appendChild(res.node);
          }
          if (cell.text) {
            var tx = el("span", "vb-hm-text");
            tx.appendChild(richText(cell.text, ctx));
            inner.appendChild(tx);
          }
          if (cell.gap) inner.appendChild(w1GapMark(cell.gap, ctx));
          if (!cell.code && !cell.ref && !cell.text && !cell.gap) inner.appendChild(gapBadge());
          td.appendChild(inner);
        }
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    fig.appendChild(tblWrap);
    // A RACI grid gets a short key for the letters it uses.
    var RACI = { R: w1t("người thực hiện", "responsible"), A: w1t("người chịu trách nhiệm cuối", "accountable"),
      C: w1t("người góp ý", "consulted"), I: w1t("người được báo", "informed") };
    var used = {};
    var raci = true;
    arr(b.rows).forEach(function (r) {
      if (!isObj(r)) return;
      arr(r.cells).forEach(function (cell) {
        if (!isObj(cell) || !str(cell.code)) return;
        str(cell.code).split(/[\/,\s]+/).filter(Boolean).forEach(function (k) {
          if (hasOwn.call(RACI, k)) used[k] = true; else raci = false;
        });
      });
    });
    var keys = ["R", "A", "C", "I"].filter(function (k) { return used[k]; });
    if (raci && keys.length) {
      fig.appendChild(el("p", "muted vb-hm-key", keys.map(function (k) { return k + ": " + RACI[k]; }).join(" · ")));
    }
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("matrix/heatmap", matrixHeatmap);
