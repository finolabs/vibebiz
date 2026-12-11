  // vibebiz part: chart-slope

  // The one period every figure of a series shares, or "" when they differ or one is missing.
  function w3SeriesPeriod(fs) {
    var p = fs.length && fs[0] ? str(fs[0].period) : "";
    return p && fs.every(function (f) { return f && str(f.period) === p; }) ? p : "";
  }

  function w3NiceDomain(vals, includeZero) {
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
    return [lo - span * 0.1, hi + span * 0.12];
  }

  // ---- 4. Chart Wave 3 extensions (slope, bullet) ----

  // An "after" value the data labels as an assumption is a projection, not a result: say so beside it.
  function w3Projected(f) { return !!f && f.label === "assumed"; }

  function chartSlope(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var figs = [];
    var missing = [];
    var rowsData = items.map(function (it) {
      var ff = useFig(ctx, str(it.from_ref));
      var tf = useFig(ctx, str(it.to_ref));
      figs.push(ff, tf);
      if (!ff) missing.push(str(it.from_ref));
      if (!tf) missing.push(str(it.to_ref));
      // Chart text resolves {{figure}} tokens in the name; the table cell resolves its own (review 02/12/2026).
      return { item: it, lab: resolveTokens(it.label, ctx), ff: ff, tf: tf };
    });

    if (ctx.role === "doc") {
      // A column already labelled as projected says it once for the series when every value in it is one.
      var projOnce = /dự kiến|projected/i.test(str(b.right_label)) &&
        rowsData.every(function (rd) { return w3Projected(rd.tf); });
      // In the tech document each series names its period: once in its heading when every value shares it,
      // otherwise beside each value (UI round 8).
      var fromPeriod = ctx.seriesPeriod ? w3SeriesPeriod(rowsData.map(function (rd) { return rd.ff; })) : "";
      var toPeriod = ctx.seriesPeriod ? w3SeriesPeriod(rowsData.map(function (rd) { return rd.tf; })) : "";
      // Beside the plot on a phone, the records read top to bottom as the plot's start labels do: highest
      // start value first, rows without a number last, ties in data order (UI round 9).
      var ordered = !ctx.phone ? rowsData : rowsData.map(function (rd, i) { return { rd: rd, i: i }; }).sort(function (a, c) {
        var av = isNum(a.rd.ff) ? a.rd.ff.value : -Infinity, cv = isNum(c.rd.ff) ? c.rd.ff.value : -Infinity;
        return av === cv ? a.i - c.i : cv - av;
      }).map(function (x) { return x.rd; });
      // With every value's period said in its heading or beside it, the period column would repeat it (N15-3).
      var periodSaid = !!ctx.seriesPeriod && rowsData.every(function (rd) {
        return [rd.ff, rd.tf].every(function (f) { return f && str(f.period); });
      });
      var rows = ordered.map(function (rd) {
        var rFrom = w3ValSpan(ctx, str(rd.item.from_ref), false);
        var rTo = w3ValSpan(ctx, str(rd.item.to_ref), false);
        if (!fromPeriod) w3WithPeriod(ctx, rFrom);
        if (!toPeriod) w3WithPeriod(ctx, rTo);
        if (w3Projected(rd.tf) && !projOnce) rTo.node.appendChild(el("span", "vb-proj-tag", w3t("dự kiến", "projected")));
        var diffStr = "—";
        if (isNum(rd.ff) && isNum(rd.tf) && str(rd.ff.unit) === str(rd.tf.unit)) {
          var diff = calc([rd.tf.value, -rd.ff.value], Math.round((rd.tf.value - rd.ff.value) * 100) / 100);
          if (diff !== null) diffStr = deltaText(diff, rd.tf.unit, false);
        }
        var rowFigs = [rd.ff, rd.tf];
        return {
          _hl: rd.item.highlight === true,
          cells: [
            str(rd.item.label),
            { cls: "num-cell", node: rFrom.node },
            { cls: "num-cell", node: rTo.node },
            { cls: "num-cell", node: document.createTextNode(diffStr) },
            w3CollectSources(rowFigs, b.source)
          ].concat(periodSaid ? [] : [w3CollectPeriods(rowFigs, b.period)])
        };
      });
      var slopeDoc = w3DocTable(b, [
        w3t("Chỉ số", "Metric"),
        // A number keeps its word ("12 tuần") when a narrow heading wraps (UI round 7).
        { text: str(b.left_label).replace(/(\d) (?=[^\s\d])/g, "$1 ") || w3t("Trước", "Before"), period: fromPeriod },
        { text: str(b.right_label).replace(/(\d) (?=[^\s\d])/g, "$1 ") || w3t("Sau", "After"), period: toPeriod },
        w3t("Thay đổi", "Change"),
        // Provenance headings are marked, so the phone hides them by class, whatever the column count (N16-2).
        { text: t("source"), cls: "vb-prov-col" }
      ].concat(periodSaid ? [] : [{ text: t("period"), cls: "vb-prov-col" }]), rows, figs, ctx, "vb-slope-doc");
      slopeDoc.vbNoteProv = { source: str(b.source) || w3CollectSources(figs, ""), period: w3CollectPeriods(figs, b.period) };
      return slopeDoc;
    }

    // Board v4 (part 1 mock chart-slope): names and before-values, the slope gap between two axes, after-values
    // and the change; highlighted slopes 3 px accent, the others 2 px --mark-2; a projected after-value draws a
    // dashed slope and a hatched value, and "Dự kiến" is said once in the column head; labels pushed apart by
    // their 24 px height; periods once in the head line.
    var fig = el("figure", "vc-fig vb-slope-wrap");
    var vals = [];
    rowsData.forEach(function (rd) {
      if (isNum(rd.ff)) vals.push(rd.ff.value);
      if (isNum(rd.tf)) vals.push(rd.tf.value);
    });
    var dom = w3NiceDomain(vals, false);
    var lo = dom[0], hi = dom[1];
    var lPeriod = w3SeriesPeriod(rowsData.map(function (rd) { return rd.ff; }));
    var rPeriod = w3SeriesPeriod(rowsData.map(function (rd) { return rd.tf; }));
    var lName = str(b.left_label) || w3t("Trước", "Before"), rName = str(b.right_label) || w3t("Sau", "After");
    var allProj = rowsData.every(function (rd) { return w3Projected(rd.tf); });
    var headProj = /dự kiến|projected/i.test(rName);
    var pct = rowsData.every(function (rd) { return rd.ff && rd.tf && str(rd.ff.unit) === "%" && str(rd.tf.unit) === "%"; });
    var unit = vcUnit(figs);
    var said = [lPeriod ? lName.toLowerCase() + " " + lPeriod : "", rPeriod ? (allProj && headProj ? w3t("dự kiến ", "projected ") : rName.toLowerCase() + " ") + rPeriod : ""].filter(Boolean).join(", ");
    if (pct) said += (said ? "; " : "") + w3t("chênh lệch tính bằng điểm phần trăm", "changes in percentage points");
    if (b.title) fig.appendChild(el("p", "vc-h", str(b.title)));
    var uLine = [pct ? w3t("Phần trăm", "Percent") : (unit ? unit.charAt(0).toUpperCase() + unit.slice(1) : ""), said].filter(Boolean).join("; ");
    if (uLine) fig.appendChild(el("p", "vc-u", uLine));
    var W = vcWidth(ctx);
    var LX = Math.round(W * 0.3), AX = LX + 16, BX = AX + Math.round(W * 0.36), TOP = 48;
    var BOTTOM = TOP + vcRoom(ctx) - 64;
    var py = function (v) { return TOP + (1 - (v - lo) / (hi - lo)) * (BOTTOM - TOP); };
    var svg = vcSvg(W, BOTTOM + 12, (b.title ? str(b.title) + ": " : "") + rowsData.map(function (rd) {
      return rd.lab + " " + (rd.ff ? formatValue(rd.ff) : "?") + " → " + (rd.tf ? formatValue(rd.tf) : "?");
    }).join(", "));
    svg.setAttribute("class", "vc vb-slope-svg");
    vcLine(svg, AX, TOP - 16, AX, BOTTOM + 12, "vc-grid vb-slope-guide");
    vcLine(svg, BX, TOP - 16, BX, BOTTOM + 12, "vc-grid vb-slope-guide");
    var lHead = vcT(svg, LX, 16, "vc-lb vb-slope-colhead", lName, "end") || { textContent: lName };
    var rHead = vcT(svg, BX + 16, 16, "vc-lb vb-slope-colhead", rName) || { textContent: rName };
    var pts = rowsData.filter(function (rd) { return isNum(rd.ff) && isNum(rd.tf); }).map(function (rd) {
      return { rd: rd, y1: py(rd.ff.value), y2: py(rd.tf.value), ly1: py(rd.ff.value), ly2: py(rd.tf.value) };
    });
    function deOverlap(list, key) {
      list.sort(function (a, c) { return a[key] - c[key]; });
      for (var i = 1; i < list.length; i++) if (list[i][key] - list[i - 1][key] < 24) list[i][key] = list[i - 1][key] + 24;
      if (list.length && list[list.length - 1][key] > BOTTOM) {
        list[list.length - 1][key] = BOTTOM;
        for (var j = list.length - 2; j >= 0; j--) if (list[j + 1][key] - list[j][key] < 24) list[j][key] = list[j + 1][key] - 24;
      }
    }
    deOverlap(pts.slice(), "ly1");
    deOverlap(pts.slice(), "ly2");
    var anyHl = pts.some(function (p) { return p.rd.item.highlight === true; });
    var est = false;
    var ordered = pts.filter(function (p) { return p.rd.item.highlight !== true; })
      .concat(pts.filter(function (p) { return p.rd.item.highlight === true; }));
    ordered.forEach(function (p) {
      var hl = anyHl && p.rd.item.highlight === true;
      var hlCls = hl || !anyHl ? " is-hl" : " is-dim";
      var proj = w3Projected(p.rd.tf);
      vcLine(svg, AX, p.y1, BX, p.y2, "vb-slope-line" + hlCls + (p.rd.tf.value >= p.rd.ff.value ? " is-up" : " is-down") + (proj ? " is-proj" : ""));
      [[AX, p.y1], [BX, p.y2]].forEach(function (d) {
        svg.appendChild(svgEl("circle", { cx: d[0], cy: d[1].toFixed(1), r: 4, "class": "vc-dot vb-slope-dot" + hlCls }));
      });
      vcWrap(svg, p.rd.lab, 0, p.ly1 + 5, Math.max(10, Math.floor((LX - vcTW(vcNum(p.rd.ff, unit), 16, true) - 24) / 9)), 20, hl ? "vc-lb" : "vc-l");
      var lv = vcT(svg, LX, p.ly1 + 5, "vc-v vb-slope-v" + hlCls, vcNum(p.rd.ff, unit), "end");
      if (isEstimate(p.rd.ff)) { vcHz(svg, svg, LX, p.ly1 + 5, 40, "end"); est = true; }
      var rv = vcNum(p.rd.tf, unit), rw = vcTW(rv, 16, true);
      var r = vcT(svg, BX + 16, p.ly2 + 5, "vc-v vb-slope-v" + hlCls, rv);
      if (proj && !(allProj && headProj) && r) {
        var tag = svgEl("tspan", { "class": "vb-slope-proj" });
        tag.textContent = " (" + w3t("dự kiến", "projected") + ")";
        r.appendChild(tag);
      }
      if (isEstimate(p.rd.tf)) { vcHz(svg, svg, BX + 16, p.ly2 + 5, Math.min(rw, 32)); est = true; }
      if (str(p.rd.ff.unit) === str(p.rd.tf.unit)) {
        vcT(svg, BX + 16 + Math.max(64, rw + 32), p.ly2 + 5, "vc-l vb-slope-delta",
          deltaText(Math.round((p.rd.tf.value - p.rd.ff.value) * 100) / 100, p.rd.tf.unit, true));
      }
    });
    fig.appendChild(svg);
    if (est || figs.some(isEstimate)) vcEstFlag(fig);
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    // A mixed-period column maps periods to full metric names under the chart.
    var mixed = [];
    [[lPeriod, lHead.textContent, "ff"], [rPeriod, rHead.textContent, "tf"]].forEach(function (column) {
      if (column[0] || !rowsData.some(function (rd) { return rd[column[2]] && rd[column[2]].period; })) return;
      mixed.push(column[1] + " — " + rowsData.map(function (rd) {
        var f = rd[column[2]];
        return rd.lab + ": " + (f && str(f.period) || t("noPeriod"));
      }).join("; "));
    });
    if (mixed.length) fig.appendChild(el("p", "vc-nt", mixed.join("; ")));
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("chart/slope", function (b, ctx) {
    return ctx.role === "doc" ? chartSlope(b, ctx) : withPhoneList(chartSlope(b, ctx), b, ctx, chartSlope, false);
  });
