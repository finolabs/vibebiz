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

    var fig = el("figure", "chart vb-slope-wrap");
    addNote(fig, blockTitle(b));

    var vals = [];
    rowsData.forEach(function (rd) {
      if (isNum(rd.ff)) vals.push(rd.ff.value);
      if (isNum(rd.tf)) vals.push(rd.tf.value);
    });
    var dom = w3NiceDomain(vals, false);
    var lo = dom[0], hi = dom[1];

    // Each column names the period its values share on a line under its heading (UI round 9: 76% is 2026-Q3,
    // 94% is 2026-Q4), so the plot starts one line lower.
    var lPeriod = w3SeriesPeriod(rowsData.map(function (rd) { return rd.ff; }));
    var rPeriod = w3SeriesPeriod(rowsData.map(function (rd) { return rd.tf; }));
    var W = 560, LEFT_X = 204, RIGHT_X = 368, TOP = (lPeriod || rPeriod) ? 58 : 42;
    var H = Math.max(296, rowsData.length * 46 + 72);
    var BOTTOM = H - 24;
    var plotH = BOTTOM - TOP;
    var py = function (v) { return TOP + (1 - (v - lo) / (hi - lo)) * plotH; };

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-slope-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + rowsData.map(function (rd) {
      return rd.lab + " " + (rd.ff ? formatValue(rd.ff) : "?") + " → " + (rd.tf ? formatValue(rd.tf) : "?");
    }).join(", "));

    svg.appendChild(svgEl("line", { x1: LEFT_X, x2: LEFT_X, y1: TOP - 8, y2: BOTTOM + 6, "class": "vb-slope-guide" }));
    svg.appendChild(svgEl("line", { x1: RIGHT_X, x2: RIGHT_X, y1: TOP - 8, y2: BOTTOM + 6, "class": "vb-slope-guide" }));

    var lHead = svgEl("text", { x: LEFT_X, y: 20, "text-anchor": "end", "font-size": 13, "class": "vb-slope-colhead" });
    lHead.textContent = str(b.left_label) || w3t("Trước", "Before");
    svg.appendChild(lHead);

    var rHead = svgEl("text", { x: RIGHT_X, y: 20, "text-anchor": "start", "font-size": 13, "class": "vb-slope-colhead" });
    rHead.textContent = str(b.right_label) || w3t("Sau", "After");
    svg.appendChild(rHead);
    [[lPeriod, LEFT_X, "end"], [rPeriod, RIGHT_X, "start"]].forEach(function (h) {
      if (!h[0]) return;
      var p = svgEl("text", { x: h[1], y: 37, "text-anchor": h[2], "font-size": 12, "class": "vb-slope-colperiod" });
      p.textContent = h[0];
      svg.appendChild(p);
    });

    var pts = rowsData.filter(function (rd) { return isNum(rd.ff) && isNum(rd.tf); }).map(function (rd) {
      return {
        rd: rd,
        y1: py(rd.ff.value),
        y2: py(rd.tf.value),
        ly1: py(rd.ff.value),
        ly2: py(rd.tf.value)
      };
    });

    function deOverlap(list, key) {
      list.sort(function (a, c) { return a[key] - c[key]; });
      var minGap = 20;
      for (var i = 1; i < list.length; i++) {
        if (list[i][key] - list[i - 1][key] < minGap) {
          list[i][key] = list[i - 1][key] + minGap;
        }
      }
      if (list.length && list[list.length - 1][key] > BOTTOM) {
        var shift = list[list.length - 1][key] - BOTTOM;
        list[list.length - 1][key] -= shift;
        for (var j = list.length - 2; j >= 0; j--) {
          if (list[j + 1][key] - list[j][key] < minGap) {
            list[j][key] = list[j + 1][key] - minGap;
          }
        }
      }
    }
    deOverlap(pts.slice(), "ly1");
    deOverlap(pts.slice(), "ly2");

    var anyHl = pts.some(function (p) { return p.rd.item.highlight === true; });
    var ordered = pts.filter(function (p) { return p.rd.item.highlight !== true; })
      .concat(pts.filter(function (p) { return p.rd.item.highlight === true; }));

    ordered.forEach(function (p) {
      var hl = !anyHl || p.rd.item.highlight === true;
      var hlCls = hl ? " is-hl" : " is-dim";
      var dirCls = p.rd.tf.value >= p.rd.ff.value ? " is-up" : " is-down";
      var proj = w3Projected(p.rd.tf);
      var projCls = proj ? " is-proj" : "";

      svg.appendChild(svgEl("line", {
        x1: LEFT_X, x2: RIGHT_X, y1: p.y1.toFixed(1), y2: p.y2.toFixed(1),
        "class": "vb-slope-line" + hlCls + dirCls + projCls
      }));
      svg.appendChild(svgEl("circle", { cx: LEFT_X, cy: p.y1.toFixed(1), r: hl ? 4.5 : 3.5, "class": "vb-slope-dot" + hlCls }));
      svg.appendChild(svgEl("circle", { cx: RIGHT_X, cy: p.y2.toFixed(1), r: hl ? 4.5 : 3.5, "class": "vb-slope-dot" + hlCls + projCls }));

      // The start label wraps "name: value" as at 13c830b; a fixed 24-character name cut made two similar
      // names read the same (S21-1), so it was reverted under the owner's stop rule (02/12/2026).
      var leftText = p.rd.lab + ": " + figText(p.rd.ff, true);
      svgWrapText(svg, leftText, LEFT_X - 10, p.ly1 + 4, 24, 13, {
        "text-anchor": "end", "font-size": 12,
        "class": "vb-slope-label-l" + hlCls
      });

      var rightText = figText(p.rd.tf, true);
      if (str(p.rd.ff.unit) === str(p.rd.tf.unit)) {
        rightText += " (" + deltaText(Math.round((p.rd.tf.value - p.rd.ff.value) * 100) / 100, p.rd.tf.unit, true) + ")";
      }
      var rLab = svgEl("text", {
        x: RIGHT_X + 10, y: (p.ly2 + 4).toFixed(1),
        "text-anchor": "start", "font-size": 12,
        "class": "vb-slope-label-r" + hlCls
      });
      rLab.textContent = rightText;
      if (proj) {
        var tag = svgEl("tspan", { "class": "vb-slope-proj" });
        tag.textContent = " (" + w3t("dự kiến", "projected") + ")";
        rLab.appendChild(tag);
      }
      svg.appendChild(rLab);
    });

    fig.appendChild(svg);
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    // A mixed-period column maps periods to full metric names in the caption.
    var cap = w3ChartNote(b, figs, ctx, true);
    [[lPeriod, lHead.textContent, "ff"], [rPeriod, rHead.textContent, "tf"]].forEach(function (column) {
      if (column[0] || !rowsData.some(function (rd) { return rd[column[2]] && rd[column[2]].period; })) return;
      var periods = rowsData.map(function (rd) {
        var f = rd[column[2]];
        return rd.lab + ": " + (f && str(f.period) || t("noPeriod"));
      });
      cap.appendChild(document.createTextNode("; " + column[1] + " — " + periods.join("; ")));
    });
    addNote(fig, cap);
    return fig;
  }

  register("chart/slope", function (b, ctx) {
    return ctx.role === "doc" ? chartSlope(b, ctx) : withPhoneList(chartSlope(b, ctx), b, ctx, chartSlope, false);
  });
