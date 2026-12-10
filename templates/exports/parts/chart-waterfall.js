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

    var fig = el("figure", "chart vb-wf-wrap");
    addNote(fig, blockTitle(b));
    var domVals = [0];
    bars.forEach(function (br) { if (br.y1 !== null) domVals.push(br.y0, br.y1); });
    if (tv !== null) domVals.push(tv);
    var dom = w1NiceDomain(domVals, true);
    var lo = dom[0], hi = dom[1];

    var n = bars.length;
    var rightPad = tv !== null ? 138 : 28;
    var W = Math.max(ctx.wide ? 1000 : 540, n * 86 + 36 + rightPad);  // a hero-full bridge spans the body (UI round 9)
    var H = 300, LEFT = 28, RIGHT = W - rightPad, TOP = 34, BOTTOM = 236;
    var plotW = RIGHT - LEFT, plotH = BOTTOM - TOP;
    var py = function (v) { return TOP + (1 - (v - lo) / (hi - lo)) * plotH; };
    var slotW = plotW / Math.max(1, n);
    var barW = Math.min(ctx.wide ? 96 : 54, slotW * 0.58);

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-wf-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + bars.map(function (br) {
      return str(br.item.label) + " " + barText(br, false);
    }).join(", "));

    var zeroY = py(0);
    svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: zeroY.toFixed(1), y2: zeroY.toFixed(1), "class": "vb-chart-axis" }));

    if (tv !== null) {
      var ty = py(tv);
      svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: ty.toFixed(1), y2: ty.toFixed(1), "class": "vb-chart-target" }));
      svgWrapText(svg, targetText(tg), RIGHT + 8, ty - 2, 17, 13, {
        "text-anchor": "start", "font-size": 11.5, "class": "vb-chart-target-label"
      });
    }

    bars.forEach(function (br, i) {
      var cx = LEFT + (i + 0.5) * slotW;
      var bx = cx - barW / 2;
      var known = br.y1 !== null;
      var topY = known ? py(Math.max(br.y0, br.y1)) : zeroY;
      var botY = known ? py(Math.min(br.y0, br.y1)) : zeroY;
      var bh = Math.max(3, botY - topY);

      if (i > 0 && known && bars[i - 1].y1 !== null && (br.role === "delta" || br.role === "total")) {
        var prevEndY = py(bars[i - 1].y1);
        var prevRightX = LEFT + (i - 0.5) * slotW + barW / 2;
        svg.appendChild(svgEl("line", {
          x1: prevRightX.toFixed(1), x2: bx.toFixed(1),
          y1: prevEndY.toFixed(1), y2: prevEndY.toFixed(1),
          "class": "vb-wf-conn"
        }));
      }

      // A step whose position is unknown draws no bar, only its label.
      if (known) {
        svg.appendChild(svgEl("rect", {
          x: bx.toFixed(1), y: topY.toFixed(1), width: barW.toFixed(1), height: bh.toFixed(1), rx: 4,
          "class": "vb-wf-bar is-" + br.tone + (br.item.highlight === true ? " is-hl" : "")
        }));
      }

      var goDown = known && br.y1 < br.y0;
      var valY = goDown ? botY + 15 : topY - 7;
      // Keep the label off the dashed target line.
      if (tv !== null && ty >= valY - 11 && ty <= valY + 3) valY = goDown ? ty + 14 : ty - 5;
      var valNode = svgEl("text", {
        x: cx.toFixed(1), y: valY.toFixed(1),
        "text-anchor": "middle", "font-size": 12,
        "class": "vb-chart-val is-" + (known ? br.tone : "gap")
      });
      valNode.textContent = barText(br, true);
      if (valNode.textContent === t("gap")) svgGapRing(svg, cx, valY, 12, "middle", t("gap"));
      svg.appendChild(valNode);
      var kindText = known ? endKind(br) : "";
      if (kindText) {
        // Inside the bar's foot when it has room, else just above the value.
        var inBar = bh >= 34;
        var kind = svgEl("text", {
          x: cx.toFixed(1), y: (inBar ? botY - 9 : valY - 15).toFixed(1),
          "text-anchor": "middle", "font-size": 11.5,
          "class": "vb-wf-kind" + (inBar ? " is-in" : "")
        });
        kind.textContent = kindText;
        svg.appendChild(kind);
      }

      svgWrapText(svg, str(br.item.label), cx.toFixed(1), BOTTOM + 22, 14, 14, {
        "text-anchor": "middle", "font-size": 12, "class": "vb-chart-xlab"
      });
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

  // On a phone the chart keeps its shape and its values follow as readable rows.
  register("chart/waterfall", function (b, ctx) {
    return ctx.role === "doc" ? chartWaterfall(b, ctx) : withPhoneList(chartWaterfall(b, ctx), b, ctx, chartWaterfall, false);
  });
