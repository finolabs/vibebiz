  // vibebiz part: chart-bullet

  // Each band's bounds in words: poor up to the first threshold, then fair and good between thresholds.
  // Band bounds without shared endpoints (a lower band stops "under" the next one's start),
  // then the scale maximum when it is a figure above the last band; returned as up to two lines,
  // the second ending with "…" when bounds are left out (the tech view and phone list keep them all).
  // The stretch above the top band, named explicitly so no reading is left without a meaning (UI round 4):
  // the recorded cutoffs stay as they are. Empty when the top band reaches the scale maximum.
  function w3BandTail(bandFs, maxF) {
    var top = bandFs.length === 3 ? bandFs[2] : null;
    if (!isNum(top) || !isNum(bandFs[1])) return "";
    if (isNum(maxF) && maxF.value <= top.value) return "";
    return w3t("Trên ", "Above ") + figText(top, true) + w3t(": chưa xếp dải", ": no band set");
  }

  function w3BandBounds(bandFs, maxF) {
    var names = [w3t("Kém", "Poor"), w3t("Đạt", "Fair"), w3t("Tốt", "Good")];
    var parts = [];
    var last = bandFs.length - 1;
    bandFs.forEach(function (bf, i) {
      if (!isNum(bf)) return;
      var prev = i > 0 ? bandFs[i - 1] : null;
      if (i === 0) parts.push(names[0] + " < " + figText(bf, true));
      else if (isNum(prev)) parts.push(names[i] + " " + figText(prev, true) + " – " + (i < last ? w3t("dưới ", "under ") : "") + figText(bf, true));
    });
    var top = bandFs[last];
    var tail = w3BandTail(bandFs, maxF);
    if (parts.length && tail) parts.push(tail);
    if (parts.length && isNum(maxF) && isNum(top) && maxF.value > top.value) {
      parts.push(w3t("Thang tối đa ", "Scale max ") + figText(maxF, true));
    }
    // Lines of whole segments, so a bound never splits across lines.
    var lines = [];
    parts.forEach(function (p) {
      var cur = lines.length ? lines[lines.length - 1] : null;
      if (cur !== null && (cur + " · " + p).length <= 78) lines[lines.length - 1] = cur + " · " + p;
      else lines.push(p);
    });
    if (lines.length <= 2) return lines;
    var second = lines[1];
    while (second.length + 2 > 78 && second.lastIndexOf(" · ") > 0) second = second.slice(0, second.lastIndexOf(" · "));
    return [lines[0], second + " …"];
  }

  function chartBullet(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var figs = [];
    var missing = [];

    var rowsData = items.map(function (it) {
      var af = useFig(ctx, str(it.actual_ref));
      var tf = useFig(ctx, str(it.target_ref));
      var mf = it.max_ref ? useFig(ctx, str(it.max_ref)) : null;
      figs.push(af, tf);
      if (mf) figs.push(mf);
      if (!af) missing.push(str(it.actual_ref));
      if (!tf) missing.push(str(it.target_ref));
      if (it.max_ref && !mf) missing.push(str(it.max_ref));

      // Thresholds come only from band_refs: [poor, fair, good] in ascending order.
      var bandIds = arr(it.band_refs).slice(0, 3);
      var bandFs = bandIds.map(function (bid) {
        var idStr = str(bid);
        if (!idStr) return null;
        var bf = useFig(ctx, idStr);
        figs.push(bf);
        if (!bf) missing.push(idStr);
        return bf;
      });
      return { item: it, lab: resolveTokens(it.label, ctx), af: af, tf: tf, mf: mf, bandFs: bandFs, bandIds: bandIds };
    });

    if (ctx.role === "doc") {
      var hasMaxCol = rowsData.some(function (rd) { return !!rd.item.max_ref; });
      var rows = rowsData.map(function (rd) {
        var rAct = w3WithPeriod(ctx, w3ValSpan(ctx, str(rd.item.actual_ref), false));
        var rTgt = w3WithPeriod(ctx, w3ValSpan(ctx, str(rd.item.target_ref), false));
        var bandFrag = document.createDocumentFragment();
        var validBands = rd.bandIds.filter(Boolean);
        if (validBands.length) {
          // Each band named with its bounds: poor below the first threshold, fair and good between thresholds.
          var bandNames = [w3t("Kém", "Poor"), w3t("Đạt", "Fair"), w3t("Tốt", "Good")];
          var firstBand = true;
          rd.bandIds.forEach(function (bid, bi) {
            if (!bid) return;
            var prevId = bi > 0 ? rd.bandIds[bi - 1] : null;
            if (bi > 0 && !prevId) return;
            var line = el("span", "vb-bullet-range");
            line.appendChild(document.createTextNode(bandNames[bi] + (bi === 0 ? " < " : " ")));
            if (bi > 0) {
              line.appendChild(w3ValSpan(ctx, str(prevId), false).node);
              line.appendChild(document.createTextNode(" – " + (bi < rd.bandIds.length - 1 ? w3t("dưới ", "under ") : "")));
            }
            line.appendChild(w3ValSpan(ctx, str(bid), false).node);
            if (!firstBand) bandFrag.appendChild(document.createTextNode(" · "));
            bandFrag.appendChild(line);
            firstBand = false;
          });
          var tail = w3BandTail(rd.bandFs, rd.mf);
          if (tail) {
            bandFrag.appendChild(document.createTextNode(" · "));
            bandFrag.appendChild(el("span", "vb-bullet-range", tail));
          }
        } else {
          bandFrag.appendChild(document.createTextNode("—"));
        }
        var rowFigs = [rd.af, rd.tf, rd.mf].concat(rd.bandFs);
        var cells = [
          str(rd.item.label),
          { cls: "num-cell", node: rAct.node },
          { cls: "num-cell", node: rTgt.node },
          { cls: "vb-bullet-ranges", node: bandFrag }
        ];
        // The scale maximum shows with its value and badge, as on the board.
        if (hasMaxCol) cells.push(rd.item.max_ref ? { cls: "num-cell", node: w3ValSpan(ctx, str(rd.item.max_ref), false).node } : "—");
        var rowSrc = w3CollectSources(rowFigs, b.source);
        // The actual and target name their periods beside them, so the provenance line names only the row's
        // other periods (the bands', the maximum's), and none when there are none (N15-3).
        var saidP = ctx.seriesPeriod ? [rAct.f, rTgt.f].filter(function (f) { return f && str(f.period); })
          .map(function (f) { return str(f.period); }) : [];
        var restP = saidP.length ? w3CollectPeriods(rowFigs.filter(function (f) { return f && saidP.indexOf(str(f.period)) < 0; }), "") : null;
        var rowPeriod = restP === null ? (w3CollectPeriods(rowFigs, b.period) || "—") : restP;
        return {
          _hl: rd.item.highlight === true,
          cells: cells,
          _src: rowSrc,
          // Provenance sits on its own line below the comparison (UI round 4), not in narrow columns.
          prov: t("source") + ": " + (rowSrc || "—") + (rowPeriod ? " · " + t("period") + ": " + rowPeriod : "")
        };
      });
      // Provenance every row shares is said once, in the block's source note; when the figures' shared
      // source is not the block's own, the note names it too (code review round 9 F2).
      var sharedSrc = null;
      if (rows.every(function (r) { return r.prov === rows[0].prov; })) {
        sharedSrc = rows[0]._src;
        rows.forEach(function (r) { delete r.prov; });
      }
      var bulletDoc = w3DocTable(b, [
        w3t("Chỉ tiêu", "Metric"),
        w3t("Thực tế", "Actual"),
        w3t("Mục tiêu", "Target"),
        w3t("Dải ngưỡng", "Bands")
      ].concat(hasMaxCol ? [w3t("Thang tối đa", "Scale max")] : []), rows, figs, ctx, "vb-bullet-doc");
      var cap = bulletDoc.lastChild;
      if (sharedSrc && str(b.source) && sharedSrc !== str(b.source) && cap && cap.tagName && cap.tagName.toLowerCase() === "figcaption") {
        cap.appendChild(document.createTextNode("; " + w3t("số liệu theo", "figures from") + ": " + sharedSrc));
      }
      return bulletDoc;
    }

    var fig = el("figure", "chart vb-bullet-wrap");
    addNote(fig, blockTitle(b));

    var legend = el("div", "vb-chart-legend vb-bullet-legend");
    [
      ["is-actual", w3t("Thực tế", "Actual")],
      ["is-target", w3t("Mục tiêu", "Target")],
      ["is-poor", w3t("Kém", "Poor")],
      ["is-ok", w3t("Đạt", "Fair")],
      ["is-good", w3t("Tốt", "Good")]
    ].forEach(function (pair) {
      var item = el("span", "vb-legend-item");
      item.appendChild(el("span", "vb-legend-swatch vb-bullet-sw " + pair[0]));
      item.appendChild(document.createTextNode(pair[1]));
      legend.appendChild(item);
    });
    fig.appendChild(legend);

    var units = rowsData.map(function (rd) { return rd.af ? str(rd.af.unit) : ""; });
    var sameUnit = units.every(function (u) { return u === units[0]; });
    var hasCustomMax = rowsData.some(function (rd) { return !!rd.mf; });

    function rowMaxOf(rd) {
      var vals = [];
      if (isNum(rd.af) && rd.af.value > 0) vals.push(rd.af.value);
      if (isNum(rd.tf) && rd.tf.value > 0) vals.push(rd.tf.value);
      rd.bandFs.forEach(function (bf) { if (isNum(bf) && bf.value > 0) vals.push(bf.value); });
      if (!vals.length) vals.push(1);
      if (isNum(rd.mf) && rd.mf.value > 0) return Math.max(rd.mf.value, maxOf(vals));
      return maxOf(vals) * 1.1;
    }
    var sharedMax = maxOf(rowsData.map(rowMaxOf));
    var minRowMax = minOf(rowsData.map(rowMaxOf));
    var useShared = sameUnit && !hasCustomMax && sharedMax <= minRowMax * 4;

    // W leaves room after RIGHT for the longest "actual / target" label with its period (UI round 10).
    var W = 672, LEFT = 176, RIGHT = 448, TOP = 12, ROW_H = 62, BOT = 12;
    var H = TOP + rowsData.length * ROW_H + BOT;
    var plotW = RIGHT - LEFT;

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-bullet-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + rowsData.map(function (rd) {
      return rd.lab + " " + (rd.af ? formatValue(rd.af) : "?") + " / " + (rd.tf ? formatValue(rd.tf) : "?");
    }).join(", "));

    var anyHl = rowsData.some(function (rd) { return rd.item.highlight === true; });
    rowsData.forEach(function (rd, i) {
      var cy = TOP + i * ROW_H + ROW_H / 2;
      var hl = !anyHl || rd.item.highlight === true;
      var rMax = useShared ? sharedMax : rowMaxOf(rd);
      if (rMax <= 0) rMax = 1;
      var px = function (v) { return LEFT + clamp(v / rMax, 0, 1) * plotW; };

      svgWrapText(svg, rd.lab, LEFT - 10, cy + 4, 22, 14, {
        "text-anchor": "end", "font-size": 12,
        "class": "vb-bullet-label" + (hl ? " is-hl" : "")
      });

      svg.appendChild(svgEl("rect", {
        x: LEFT, y: (cy - 12).toFixed(1), width: plotW, height: 24, rx: 4,
        "class": "vb-bullet-track"
      }));

      // Each band keeps its own slot (poor, fair, good): a missing threshold
      // leaves its band undrawn instead of shifting the others.
      var bandCls = ["is-poor", "is-ok", "is-good"];
      var prevX = LEFT;
      rd.bandFs.forEach(function (bf, bi) {
        if (!isNum(bf)) { prevX = null; return; }
        var endX = px(bf.value);
        var bw = prevX === null ? 0 : Math.max(0, endX - prevX);
        if (bw > 0) {
          svg.appendChild(svgEl("rect", {
            x: prevX.toFixed(1), y: (cy - 12).toFixed(1), width: bw.toFixed(1), height: 24,
            "class": "vb-bullet-band " + bandCls[bi]
          }));
        }
        prevX = endX;
      });
      // At most two lines of whole bounds, rather than run past the plot.
      w3BandBounds(rd.bandFs, rd.mf).forEach(function (line, li) {
        var bNode = svgEl("text", { x: LEFT, y: (cy + 25 + li * 12).toFixed(1), "font-size": 10.5, "class": "vb-bullet-bounds" });
        bNode.textContent = line;
        svg.appendChild(bNode);
      });

      if (isNum(rd.af)) {
        var aw = Math.max(3, px(rd.af.value) - LEFT);
        svg.appendChild(svgEl("rect", {
          x: LEFT, y: (cy - 5).toFixed(1), width: aw.toFixed(1), height: 10, rx: 2,
          "class": "vb-bullet-actual" + (hl ? " is-hl" : "")
        }));
      }

      if (isNum(rd.tf)) {
        var tx = px(rd.tf.value);
        svg.appendChild(svgEl("line", {
          x1: tx.toFixed(1), x2: tx.toFixed(1),
          y1: (cy - 14).toFixed(1), y2: (cy + 14).toFixed(1),
          "class": "vb-bullet-target"
        }));
      }

      // Two labelled lines, actual over target, so the pair never relies on its order (UI round 6).
      var vNode = svgEl("text", {
        x: RIGHT + 10, y: (cy - 3).toFixed(1),
        "text-anchor": "start", "font-size": 12,
        "class": "vb-chart-val vb-bullet-val" + (hl ? " is-hl" : "")
      });
      [[w3t("Thực tế", "Actual"), rd.af], [w3t("Mục tiêu", "Target"), rd.tf]].forEach(function (pv, pi) {
        var line = svgEl("tspan", { x: RIGHT + 10, dy: pi ? 15 : 0 });
        var lbl = svgEl("tspan", { "class": "vb-pair-lbl" });
        lbl.textContent = pv[0] + " ";
        line.appendChild(lbl);
        line.appendChild(document.createTextNode(pv[1] ? figText(pv[1], true) : "?"));
        // The value's own period beside it, from the figure only, as the phone cards show it (UI round 10).
        if (pv[1] && str(pv[1].period)) {
          var per = svgEl("tspan", { "class": "vb-pair-period" });
          per.textContent = " · " + str(pv[1].period);
          line.appendChild(per);
        }
        vNode.appendChild(line);
      });
      svg.appendChild(vNode);
    });

    fig.appendChild(svg);
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    addNote(fig, w3ChartNote(b, figs, ctx));
    return fig;
  }
  register("chart/bullet", function (b, ctx) {
    return ctx.role === "doc" ? chartBullet(b, ctx) : withPhoneList(chartBullet(b, ctx), b, ctx, chartBullet, false);
  });
