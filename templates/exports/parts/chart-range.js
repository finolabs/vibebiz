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

    // Board v4 (part 1 mock chart-range): names on the left, a 3 px range with 9 px end caps on a light vertical
    // grid, low and high values above their caps, the base a dot with its value below; accent only on the
    // marked item; the ceiling dashed --target-ink with its label beside it; the unit once in the head.
    var unit = vcUnit(figs);
    var fig = el("figure", "vc-fig vb-range-wrap");
    vcHead(fig, b, unit, figs, hasBase ? w1t("thấp và cao ở hai đầu, cơ sở là chấm", "low and high at the ends, base as the dot") : "");
    var vals = [];
    rowsData.forEach(function (rd) {
      [rd.lf, rd.bf, rd.hf].forEach(function (f) { if (isNum(f)) vals.push(f.value); });
    });
    if (tv !== null) vals.push(tv);
    var dom = w1NiceDomain(vals.length ? vals : [0, 1], false);
    var ticks = vcTicks(dom[0], dom[1], 5);
    var lo = Math.min(dom[0], ticks[0]), hi = Math.max(dom[1], ticks[ticks.length - 1]);
    if (hi === lo) hi = lo + 1;
    var W = vcWidth(ctx);
    var tText = tg ? (tg.label ? tg.label + ": " : "") + (tg.f ? vcNum(tg.f, unit) : "") : "";
    var LX = Math.round(Math.min(320, W * 0.3)), RX = W - (tv !== null && W >= 900 ? vcTW(tText, 14, true) + 32 : 24);
    var TOP = tv !== null && W < 900 ? 32 : 8, RH = 104, n = rowsData.length, H = TOP + n * RH + 24;
    var px = function (v) { return LX + clamp((v - lo) / (hi - lo), 0, 1) * (RX - LX); };
    var svg = vcSvg(W, H, (b.title ? str(b.title) + ": " : "") + rowsData.map(function (rd) {
      return str(rd.item.label) + " " + (rd.lf ? formatValue(rd.lf) : "?") + "–" + (rd.hf ? formatValue(rd.hf) : "?");
    }).join(", "));
    svg.setAttribute("class", "vc vb-range-svg");
    var bot = TOP + n * RH;
    ticks.forEach(function (tv2) {
      var x = px(tv2);
      vcLine(svg, x, TOP, x, bot, "vc-grid");
      vcT(svg, x, bot + 20, "vc-tk", vcFmt(tv2), "middle");
    });
    var tx = tv !== null ? px(tv) : null, est = false;
    if (tx !== null) {
      vcLine(svg, tx, TOP - (W < 900 ? 24 : 0), tx, bot, "vc-tgh");
      vcLine(svg, tx, TOP - (W < 900 ? 24 : 0), tx, bot, "vc-tg");
      if (W >= 900) vcT(svg, tx + 12, TOP + 12, "vc-tl", tText);
      else vcT(svg, tx - 8, TOP - 14, "vc-tl", tText, "end");
      if (tg.f && isEstimate(tg.f)) est = true;
    }
    var anyHl = rowsData.some(function (rd) { return rd.item.highlight === true; });
    var val = function (f, x, y, anchor, hl) {
      var w = vcTW(vcNum(f, unit), 16, true);
      var g = svgEl("g", { "class": "vb-range-lab" + (hl ? " is-hl" : "") });
      var x0 = anchor === "middle" ? x - w / 2 : (anchor === "end" ? x - w : x);
      vcBack(g, x0 - 4, y - 20, w + 8, 28);
      var t0 = svgEl("text", { x: x.toFixed(1), y: y.toFixed(1), "text-anchor": anchor, "class": "vc-v vb-range-num" });
      t0.textContent = vcNum(f, unit);
      g.appendChild(t0);
      if (isEstimate(f)) { vcHz(g, svg, x, y, Math.min(w, 40), anchor); est = true; }
      svg.appendChild(g);
      return [x0, x0 + w];
    };
    rowsData.forEach(function (rd, i) {
      var cy = TOP + i * RH + 60;
      var hl = anyHl && rd.item.highlight === true;
      var on = anyHl ? hl : true;
      vcWrap(svg, str(rd.item.label), 0, cy + 6, Math.max(10, Math.floor((LX - 24) / 9)), 24, hl ? "vc-lb" : "vc-l");
      if (isNum(rd.lf) && isNum(rd.hf) && !rd.bad) {
        var x1 = px(rd.lf.value), x2 = px(rd.hf.value), cls = "vb-range-line" + (on && anyHl ? " is-hl" : "");
        vcLine(svg, x1, cy, x2, cy, cls);
        vcLine(svg, x1, cy - 4.5, x1, cy + 4.5, cls);
        vcLine(svg, x2, cy - 4.5, x2, cy + 4.5, cls);
        var a = val(rd.lf, x1, cy - 20, "middle", hl);
        // A high value that would cross the ceiling ends at its cap; one that would meet the low value
        // takes a line below the bar.
        var hw = vcTW(vcNum(rd.hf, unit), 16, true), anc = "middle", hy = cy - 20;
        if (tx !== null && tx >= x2 && x2 + hw / 2 + 4 > tx) anc = "end";
        var hx0 = anc === "end" ? x2 - hw : x2 - hw / 2;
        if (hx0 < a[1] + 8) { hy = cy + 32; anc = "middle"; }
        if (anc === "end") hx0 = x2;
        val(rd.hf, x2, hy, anc, hl);
      } else if (!rd.bad) vcGap(svg, LX, cy + 5, "", null);
      if (isNum(rd.bf) && !rd.bad) {
        var bx = px(rd.bf.value);
        svg.appendChild(svgEl("circle", { cx: bx.toFixed(1), cy: cy.toFixed(1), r: 3.5, "class": "vc-dot vb-range-base" + (anyHl && !hl ? " is-off" : "") }));
        val(rd.bf, bx, cy + 32, "middle", hl);
      }
    });
    fig.appendChild(svg);
    if (est || figs.some(isEstimate)) vcEstFlag(fig);
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    badNotes(fig);
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("chart/range", function (b, ctx) {
    return ctx.role === "doc" ? chartRange(b, ctx) : withPhoneList(chartRange(b, ctx), b, ctx, chartRange, false);
  });
