  // vibebiz part: chart-range

  function chartRange(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var figs = [];
    if (tg) figs.push(tg.f);
    var missing = [];
    var hasBase = items.some(function (it) { return !!it.base_ref; });

    var rowsData = items.map(function (it) {
      var lf = useFig(ctx, str(it.low_ref));
      var bf = it.base_ref ? useFig(ctx, str(it.base_ref)) : null;
      var hf = useFig(ctx, str(it.high_ref));
      figs.push(lf, hf);
      if (bf) figs.push(bf);
      if (!lf) missing.push(str(it.low_ref));
      if (it.base_ref && !bf) missing.push(str(it.base_ref));
      if (!hf) missing.push(str(it.high_ref));
      return { item: it, lf: lf, bf: bf, hf: hf, bad: isNum(lf) && isNum(hf) && lf.value > hf.value };
    });
    // A range whose low figure is above its high one is not drawn; both views say so.
    var badNotes = function (parent) {
      rowsData.forEach(function (rd) {
        if (rd.bad) parent.appendChild(el("p", "missing", str(rd.item.label) + ": " + t("invalidRange")));
      });
    };

    if (ctx.role === "doc") {
      var cols = [w1t("Biến số", "Item"), w1t("Thấp", "Low")];
      if (hasBase) cols.push(w1t("Cơ sở", "Base"));
      cols.push(w1t("Cao", "High"), t("source"), t("period"));
      var rows = rowsData.map(function (rd) {
        var rLow = w1ValSpan(ctx, str(rd.item.low_ref), false);
        var rHigh = w1ValSpan(ctx, str(rd.item.high_ref), false);
        var cells = [str(rd.item.label), { cls: "num-cell", node: rLow.node }];
        if (hasBase) {
          if (rd.item.base_ref) {
            var rBase = w1ValSpan(ctx, str(rd.item.base_ref), false);
            cells.push({ cls: "num-cell", node: rBase.node });
          } else {
            cells.push("—");
          }
        }
        var rowFigs = rd.bf ? [rd.lf, rd.bf, rd.hf] : [rd.lf, rd.hf];
        cells.push({ cls: "num-cell", node: rHigh.node }, w1CollectSources(rowFigs, b.source), w1CollectPeriods(rowFigs, b.period));
        return { _hl: rd.item.highlight === true, cells: cells };
      });
      if (tg) {
        var tgNode = document.createDocumentFragment();
        tgNode.appendChild(document.createTextNode(tg.f ? formatValue(tg.f) : t("missingFigure", { id: tg.id })));
        if (isEstimate(tg.f)) tgNode.appendChild(estimateBadge());
        // The limit is one value, not a low end: it spans the value columns under its own label.
        var tgCells = [tg.label || t("target"),
          { cls: "num-cell", node: tgNode, span: hasBase ? 3 : 2, label: w1t("Giá trị", "Value") }];
        tgCells.push(w1CollectSources([tg.f], b.source), w1CollectPeriods([tg.f], b.period));
        rows.push({ _hl: false, cells: tgCells });
      }
      // The tech table carries its own class for its tech styles (T018); the board's phone list stays as it was.
      var docFig = chartDocTable(b, cols, rows, figs, ctx, ctx.phone ? "" : "vb-range-doc");
      badNotes(docFig);
      return docFig;
    }

    var fig = el("figure", "chart vb-range-wrap");
    addNote(fig, blockTitle(b));
    var vals = [];
    rowsData.forEach(function (rd) {
      if (isNum(rd.lf)) vals.push(rd.lf.value);
      if (isNum(rd.bf)) vals.push(rd.bf.value);
      if (isNum(rd.hf)) vals.push(rd.hf.value);
    });
    if (tv !== null) vals.push(tv);
    var dom = w1NiceDomain(vals, false);
    var lo = dom[0], hi = dom[1];

    var W = 560, LEFT = 200, RIGHT = 504, TOP = tg ? 30 : 14, ROW_H = 46, BOT = 18;
    var H = TOP + rowsData.length * ROW_H + BOT;
    var plotW = RIGHT - LEFT;
    var px = function (v) { return LEFT + clamp((v - lo) / (hi - lo), 0, 1) * plotW; };

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-range-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + rowsData.map(function (rd) {
      return str(rd.item.label) + " " + (rd.lf ? formatValue(rd.lf) : "?") + "–" + (rd.hf ? formatValue(rd.hf) : "?");
    }).join(", "));

    if (lo <= 0 && hi >= 0) {
      var zx = px(0);
      svg.appendChild(svgEl("line", { x1: zx.toFixed(1), x2: zx.toFixed(1), y1: TOP, y2: H - BOT, "class": "vb-chart-axis" }));
    }
    if (tv !== null) {
      var tx = px(tv);
      svg.appendChild(svgEl("line", { x1: tx.toFixed(1), x2: tx.toFixed(1), y1: TOP - 8, y2: H - BOT, "class": "vb-chart-target" }));
      var tLab = svgEl("text", { x: tx.toFixed(1), y: 16, "text-anchor": tx > RIGHT - 70 ? "end" : "middle", "font-size": 12, "class": "vb-chart-target-label" });
      tLab.textContent = targetText(tg);
      svg.appendChild(tLab);
    }

    var anyHl = rowsData.some(function (rd) { return rd.item.highlight === true; });
    rowsData.forEach(function (rd, i) {
      var cy = TOP + i * ROW_H + ROW_H / 2;
      var hl = !anyHl || rd.item.highlight === true;
      svgWrapText(svg, str(rd.item.label), LEFT - 12, cy + 4, 24, 14, {
        "text-anchor": "end", "font-size": 12, "class": "vb-hbar-label" + (hl ? " is-hl" : "")
      });
      svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: cy.toFixed(1), y2: cy.toFixed(1), "class": "vb-range-track" }));
      if (isNum(rd.lf) && isNum(rd.hf) && !rd.bad) {
        var x1 = px(rd.lf.value);
        var x2 = px(rd.hf.value);
        svg.appendChild(svgEl("rect", {
          x: x1.toFixed(1), y: (cy - 7).toFixed(1), width: Math.max(4, x2 - x1).toFixed(1), height: 14, rx: 7,
          "class": "vb-range-bar" + (hl ? " is-hl" : "")
        }));
        svg.appendChild(svgEl("circle", { cx: x1.toFixed(1), cy: cy.toFixed(1), r: 4.5, "class": "vb-range-end" + (hl ? " is-hl" : "") }));
        svg.appendChild(svgEl("circle", { cx: x2.toFixed(1), cy: cy.toFixed(1), r: 4.5, "class": "vb-range-end" + (hl ? " is-hl" : "") }));
        var loTxt = svgEl("text", { x: (x1 - 6).toFixed(1), y: (cy - 10).toFixed(1), "text-anchor": x1 < LEFT + 44 ? "start" : "end", "font-size": 11, "class": "vb-range-num" });
        loTxt.textContent = figText(rd.lf, true);
        svg.appendChild(loTxt);
        // An end label that would run across the limit guide moves to the bar's side of it (UI round 4).
        var hiLabel = figText(rd.hf, true);
        var hiW = hiLabel.length * 11 * 0.62;
        var crossesGuide = tx !== undefined && tx >= x2 && tx <= x2 + 6 + hiW + 4;
        var hiEnd = x2 > RIGHT - 44 || crossesGuide;
        var hiX = crossesGuide ? Math.min(x2 + 4, tx - 5) : (x2 + 6);
        // On a bar narrower than the label, that would reach the low label: take a line below the bar (review round 9 F4).
        var hiY = crossesGuide && x2 - x1 < hiW ? cy + 20 : cy - 10;
        var hiTxt = svgEl("text", { x: hiX.toFixed(1), y: hiY.toFixed(1), "text-anchor": hiEnd ? "end" : "start", "font-size": 11, "class": "vb-range-num" });
        hiTxt.textContent = hiLabel;
        svg.appendChild(hiTxt);
      }
      if (isNum(rd.bf)) {
        var bx = px(rd.bf.value);
        var dPath = "M" + bx.toFixed(1) + " " + (cy - 7).toFixed(1) + " L" + (bx + 6).toFixed(1) + " " + cy.toFixed(1) + " L" + bx.toFixed(1) + " " + (cy + 7).toFixed(1) + " L" + (bx - 6).toFixed(1) + " " + cy.toFixed(1) + " Z";
        svg.appendChild(svgEl("path", { d: dPath, "class": "vb-range-base" }));
        var bTxt = svgEl("text", { x: bx.toFixed(1), y: (cy + 19).toFixed(1), "text-anchor": "middle", "font-size": 11, "class": "vb-range-base-num" });
        bTxt.textContent = figText(rd.bf, true);
        svg.appendChild(bTxt);
      }
    });

    fig.appendChild(svg);
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    badNotes(fig);
    addNote(fig, w1ChartNote(b, figs, ctx));
    return fig;
  }
  register("chart/range", function (b, ctx) {
    return ctx.role === "doc" ? chartRange(b, ctx) : withPhoneList(chartRange(b, ctx), b, ctx, chartRange, false);
  });
