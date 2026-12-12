  // vibebiz part: chart-waterfall

  function chartWaterfall(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var figs = [];
    if (tg) figs.push(tg.f);

    // The signed contribution is computed once and used by the bar, its label,
    // the accessible label and the tech table: a delta steps down when
    // sign is -1 or its figure is negative. An unknown figure makes the
    // running balance unknown until a known start or total resets it.
    // is-pos and is-neg mean good and bad, not up and down: with better "lower"
    // a decrease (or no change) is good and an increase is bad.
    var lowerIsBetter = b.better === "lower";
    var running = 0, parts = [0];
    var bars = [];
    var missing = [];
    items.forEach(function (it, idx) {
      var f = useFig(ctx, str(it.ref));
      figs.push(f);
      if (!f) missing.push(str(it.ref));
      var role = str(it.role) || (idx === 0 ? "start" : "delta");
      var known = isNum(f);
      var raw = known ? f.value : null;
      var y0 = null, y1 = null, tone = "total", signed = raw;
      if (role === "start") {
        y0 = 0; y1 = raw; running = raw; parts = [raw]; tone = "start";
      } else if (role === "total") {
        y0 = 0; y1 = known ? raw : running; running = y1; if (known) parts = [raw]; tone = "total";
      } else {
        signed = known ? (it.sign === -1 ? -Math.abs(raw) : raw) : null;
        y0 = running;
        y1 = running !== null && signed !== null ? running + signed : null;
        running = y1;
        parts = parts.concat(signed);
        tone = signed === null ? "gap" : ((lowerIsBetter ? signed <= 0 : signed >= 0) ? "pos" : "neg");
      }
      if (y1 === null) y0 = null;
      bars.push({ item: it, f: f, role: role, y0: y0, y1: y1, signed: signed, tone: tone, sum: y1 === null ? null : calc(parts, y1) });
    });
    // The shown value of a bar: a signed change for a delta, the figure otherwise.
    var barText = function (br, short) {
      if (!br.f || br.signed === null) return br.f ? figText(br.f, short) : t("gap");
      return br.role === "delta" ? deltaText(br.signed, br.f.unit, short) : figText(br.f, short);
    };
    // When a start or total is an estimate or assumption, every endpoint names its kind,
    // so a modelled end value never reads as an achieved one.
    var projEnd = function (f) { return !!f && (f.estimate === true || f.label === "assumed" || f.label === "estimate"); };
    var isEnd = function (br) { return br.role === "start" || br.role === "total"; };
    var labelEnds = bars.some(function (br) { return isEnd(br) && projEnd(br.f); });
    var endKind = function (br) {
      if (!labelEnds || !isEnd(br) || !br.f) return "";
      return projEnd(br.f) ? w1t("Dự kiến", "Projected") : w1t("Thực tế", "Actual");
    };

    if (ctx.role === "doc") {
      var roleText = function (r) {
        if (r === "start") return w1t("Điểm đầu", "Start");
        if (r === "total") return w1t("Tổng", "Total");
        return w1t("Biến động", "Delta");
      };
      var rows = bars.map(function (br) {
        var valNode = document.createDocumentFragment();
        if (br.f) {
          var vs = el("span", "fig-inline", barText(br, false));
          vs.setAttribute("data-figure", str(br.item.ref));
          valNode.appendChild(vs);
          if (endKind(br)) valNode.appendChild(el("span", "vb-wf-kind", endKind(br)));
          if (isEstimate(br.f)) valNode.appendChild(estimateBadge());
        } else {
          valNode.appendChild(el("span", "missing", t("missingFigure", { id: str(br.item.ref) })));
        }
        var unit = br.f && br.f.unit ? (br.f.unit === "%" ? "%" : " " + str(br.f.unit)) : "";
        var cumNode = br.y1 === null ? gapBadge() : document.createTextNode(br.sum === null ? "—" : formatPlain({ value: br.sum }) + unit);
        return {
          _hl: br.item.highlight === true,
          cells: [
            str(br.item.label),
            roleText(br.role),
            { cls: "num-cell", node: valNode },
            { cls: "num-cell", node: cumNode },
            w1CollectSources([br.f], b.source),
            w1CollectPeriods([br.f], b.period)
          ]
        };
      });
      if (tg) {
        var tgNode = document.createDocumentFragment();
        tgNode.appendChild(document.createTextNode(tg.f ? formatValue(tg.f) : t("missingFigure", { id: tg.id })));
        if (isEstimate(tg.f)) tgNode.appendChild(estimateBadge());
        rows.push({
          _hl: false,
          cells: [tg.label || t("target"), t("target"), { cls: "num-cell", node: tgNode }, "—", w1CollectSources([tg.f], b.source), w1CollectPeriods([tg.f], b.period)]
        });
      }
      return chartDocTable(b, [
        w1t("Khoản mục", "Item"), w1t("Vai trò", "Role"), t("colValue"),
        w1t("Lũy kế", "Cumulative"), t("source"), t("period")
      ], rows, figs, ctx, "vb-wf-doc");
    }

    // Board v4 (part 1 mock chart-waterfall): columns 128 wide on a 1.5 px zero line, start and end rooted at 0
    // and rounded at the free end, steps floating with rx 6 and thin connectors at each running level; colour
    // by role (ends --ink-2, steps --mark-2) and accent only where the data marks an item; the signed value
    // 16/600 on the column's left edge above it (inside when the dashed ceiling would cross it); unit once.
    var unit = vcUnit(figs);
    var fig = el("figure", "vc-fig vb-wf-wrap");
    vcHead(fig, b, unit, figs);
    var vals = [0];
    bars.forEach(function (br) { if (br.y1 !== null) vals.push(br.y0, br.y1); });
    if (tv !== null) vals.push(tv);
    var lo = minOf(vals), hi = maxOf(vals);
    if (hi === lo) hi = lo + 1;
    var n = bars.length, W = vcWidth(ctx);
    var tText = tg ? (tg.label ? tg.label + ": " : "") + (tg.f ? vcNum(tg.f, unit) : "") : "";
    var plotW = W - (tv !== null ? vcTW(tText, 14, true) + 32 : 0);
    var slotW = Math.min(192, plotW / Math.max(1, n));
    var barW = Math.round(Math.min(128, slotW * 0.67));
    var TOP = 40, plotH = vcRoom(ctx) - 104, BOTTOM = TOP + plotH, H = BOTTOM + 64;
    var py = function (v) { return TOP + (1 - (v - lo) / (hi - lo)) * plotH; };
    var xe = (n - 1) * slotW + barW;
    var svg = vcSvg(W, H, (b.title ? str(b.title) + ": " : "") + bars.map(function (br) {
      return str(br.item.label) + " " + barText(br, false);
    }).join(", "));
    svg.setAttribute("class", "vc vb-wf-svg");
    var zeroY = py(0), ty = tv !== null ? py(tv) : null, est = false;
    var later = [];
    bars.forEach(function (br, i) {
      var bx = i * slotW;
      var known = br.y1 !== null;
      var topY = known ? py(Math.max(br.y0, br.y1)) : zeroY;
      var botY = known ? py(Math.min(br.y0, br.y1)) : zeroY;
      var bh = Math.max(3, botY - topY);
      var hl = br.item.highlight === true;
      if (i > 0 && known && bars[i - 1].y1 !== null && (br.role === "delta" || br.role === "total")) {
        var prevEndY = py(bars[i - 1].y1);
        vcLine(svg, (i - 1) * slotW + barW + 8, prevEndY, bx - 8, prevEndY, "vb-wf-conn");
      }
      // A step whose position is unknown draws no bar, only its label.
      if (known) {
        var shape = br.role === "delta" ? svgEl("rect", { x: bx.toFixed(1), y: topY.toFixed(1), width: barW, height: bh.toFixed(1), rx: Math.min(6, bh / 2) })
          : svgEl("path", { d: vcBar(bx, topY, barW, bh, "up") });
        shape.setAttribute("class", "vb-wf-bar is-" + br.tone + (hl ? " is-hl" : ""));
        if (br.role !== "delta") shape.setAttribute("width", String(barW));
        svg.appendChild(shape);
      }
      var txt = known ? (br.role === "delta" ? vcDelta(br, unit) : vcNum(br.f, unit)) : t("gap");
      var w = vcTW(txt, 16, true), valY = topY - 18, inside = false;
      // Off the dashed ceiling: inside an end column (on its own ink), else above the line.
      if (ty !== null && ty >= valY - 20 && ty <= valY + 14) {
        if (known && br.role !== "delta" && bh >= 48) { valY = topY + 28; inside = true; } else valY = ty - 10;
      }
      later.push([bx, valY, txt, br, hl, inside, w, known, topY, botY, bh]);
      vcWrap(svg, str(br.item.label), bx, BOTTOM + 33, Math.max(8, Math.floor(slotW / 9)), 24, hl ? "vc-lb" : "vc-l");
    });
    if (ty !== null) {
      vcLine(svg, -8, ty, xe + 8, ty, "vc-tgh");
      vcLine(svg, -8, ty, xe + 8, ty, "vc-tg");
      vcT(svg, xe + 24, ty + 5, "vc-tl", tText);
      if (isEstimate(tg.f)) est = true;
    }
    later.forEach(function (l) {
      var br = l[3], g = svgEl("g", { "class": "vb-wf-lab" + (l[4] ? " is-hl" : "") + (l[5] ? " is-in is-" + br.tone : "") });
      if (!l[5]) vcBack(g, l[0] - 4, l[1] - 20, l[6] + 8, 28);
      var v = svgEl("text", { x: l[0].toFixed(1), y: l[1].toFixed(1), "class": "vb-chart-val is-" + (l[7] ? br.tone : "gap") });
      v.textContent = l[2];
      if (!l[7]) vcGap(g, l[0], l[1], "", null); else g.appendChild(v);
      if (l[7] && isEstimate(br.f)) { vcHz(g, svg, l[0], l[1], Math.min(l[6], 48), null, l[5]); est = true; }
      var kindText = l[7] ? endKind(br) : "";
      if (kindText) {
        // Inside the column's foot when it has room, else just above the value.
        var inBar = l[10] >= 72;
        var kind = svgEl("text", { x: l[0].toFixed(1), y: (inBar ? l[9] - 12 : l[1] - 22).toFixed(1), "class": "vb-wf-kind" + (inBar ? " is-in" : "") });
        kind.textContent = kindText;
        g.appendChild(kind);
      }
      svg.appendChild(g);
    });
    vcLine(svg, -8, zeroY, xe + 8, zeroY, "vc-base");
    fig.appendChild(svg);
    if (est || figs.some(isEstimate)) vcEstFlag(fig);
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  // A step's signed value; with a unit stated in the head, the number alone ("+90", "−340").
  function vcDelta(br, unit) {
    var full = deltaText(br.signed, br.f.unit, true);
    var p = figParts(br.f, true);
    return unit !== null && p.rest === unit && p.rest ? full.replace(new RegExp("\\s*" + p.rest.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "$"), "") : full;
  }

  // On a phone the chart keeps its shape and its values follow as readable rows.
  register("chart/waterfall", function (b, ctx) {
    return ctx.role === "doc" ? chartWaterfall(b, ctx) : withPhoneList(chartWaterfall(b, ctx), b, ctx, chartWaterfall, false);
  });
