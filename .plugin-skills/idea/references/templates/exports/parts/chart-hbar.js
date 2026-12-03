  // vibebiz part: chart-hbar

  function chartHbar(b, ctx) {
    var rawItems = figItems(b);
    if (!rawItems.length) return fallbackBlock(b, ctx);
    var sortMode = str(b.sort) || "none";
    var items = rawItems.slice();
    if (sortMode === "desc" || sortMode === "asc") {
      items.sort(function (a, c) {
        var fa = figOf(str(a.ref)), fc = figOf(str(c.ref));
        var va = isNum(fa) ? fa.value : -Infinity;
        var vc = isNum(fc) ? fc.value : -Infinity;
        if (va === -Infinity && vc === -Infinity) return 0;
        if (va === -Infinity) return 1;
        if (vc === -Infinity) return -1;
        return sortMode === "desc" ? vc - va : va - vc;
      });
    }

    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var figs = [];
    if (tg) figs.push(tg.f);
    var missing = [];
    var rowsData = items.map(function (it) {
      var f = useFig(ctx, str(it.ref));
      figs.push(f);
      if (!f) missing.push(str(it.ref));
      return { item: it, f: f, label: str(it.label || it.caption || it.ref) };
    });

    if (ctx.role === "doc") {
      var rows = rowsData.map(function (rd) {
        var res = w1ValSpan(ctx, str(rd.item.ref), false);
        return {
          _hl: rd.item.highlight === true,
          cells: [
            rd.label,
            { cls: "num-cell", node: res.node },
            w1CollectSources([rd.f], b.source),
            w1CollectPeriods([rd.f], b.period)
          ]
        };
      });
      if (tg) {
        var tgNode = document.createDocumentFragment();
        tgNode.appendChild(document.createTextNode(tg.f ? formatValue(tg.f) : t("missingFigure", { id: tg.id })));
        if (isEstimate(tg.f)) tgNode.appendChild(estimateBadge());
        rows.push({
          _hl: false,
          cells: [tg.label || t("target"), { cls: "num-cell", node: tgNode }, w1CollectSources([tg.f], b.source), w1CollectPeriods([tg.f], b.period)]
        });
      }
      return chartDocTable(b, [w1t("Hạng mục", "Item"), t("colValue"), t("source"), t("period")], rows, figs, ctx);
    }

    var fig = el("figure", "chart vb-hbar-wrap");
    addNote(fig, blockTitle(b));
    var vals = [0];
    rowsData.forEach(function (rd) { if (isNum(rd.f)) vals.push(rd.f.value); });
    if (tv !== null) vals.push(tv);
    var lo = minOf(vals);
    var hi = maxOf(vals);
    if (hi === lo) hi = lo + 1;
    if (hi > 0) hi = hi * 1.18;

    // Values sit in their own lane right of the plot, so a target guide never crosses one (UI round 6).
    var W = 560, LEFT = 196, RIGHT = 448, TOP = tg ? 30 : 12, ROW_H = 42, BOT = 16;
    var H = TOP + rowsData.length * ROW_H + BOT;
    var plotW = RIGHT - LEFT;
    var px = function (v) { return LEFT + ((v - lo) / (hi - lo)) * plotW; };
    var zeroX = px(0);

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-hbar-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + rowsData.map(function (rd) {
      return rd.label + " " + (rd.f ? formatValue(rd.f) : "");
    }).join(", "));

    svg.appendChild(svgEl("line", { x1: zeroX.toFixed(1), x2: zeroX.toFixed(1), y1: TOP, y2: H - BOT, "class": "vb-chart-axis" }));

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
      svgWrapText(svg, rd.label, LEFT - 12, cy + 4, 24, 14, {
        "text-anchor": "end", "font-size": 12,
        "class": "vb-hbar-label" + (hl ? " is-hl" : "")
      });
      if (isNum(rd.f)) {
        var vx = px(rd.f.value);
        var bx = Math.min(zeroX, vx);
        var bw = Math.max(3, Math.abs(vx - zeroX));
        svg.appendChild(svgEl("rect", {
          x: bx.toFixed(1), y: (cy - 11).toFixed(1), width: bw.toFixed(1), height: 22, rx: 4,
          "class": "vb-hbar-fill" + (hl ? " is-hl" : "") + (rd.f.value < 0 ? " is-neg" : "")
        }));
        var valNode = svgEl("text", {
          x: (RIGHT + 10).toFixed(1), y: (cy + 4).toFixed(1),
          "text-anchor": "start", "font-size": 13,
          "class": "vb-chart-val vb-val-lane" + (hl ? " is-hl" : "")
        });
        valNode.textContent = figText(rd.f, true);
        svg.appendChild(valNode);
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
    addNote(fig, w1ChartNote(b, figs, ctx));
    return fig;
  }
  register("chart/hbar", function (b, ctx) {
    return ctx.role === "doc" ? chartHbar(b, ctx) : withPhoneList(chartHbar(b, ctx), b, ctx, chartHbar, false);
  });
