  // vibebiz part: chart-stacked

  // The one-colour ramp has five tones; a stack with more series is drawn as its table in both views.
  var W1_STACK_SERIES = 5;
  function stackedAsTable(b) { return str(b.kind) === "stacked" && arr(b.series).filter(isObj).length > W1_STACK_SERIES; }

  // An upper bound of a bold label's width, in ems, over the system faces the exports use. Only the
  // characters of Vietnamese and English labels are measured; any other (CJK, fullwidth) has no bound.
  function w1BoldEms(text) {
    if (/[^\u0000-\u007f\u00a0-\u024f\u0300-\u036f\u1e00-\u1eff\u2009\u2010-\u2015\u202f\u2212\u20ab\u20ac]/.test(text)) return Infinity;
    var w = 0;
    for (var i = 0; i < text.length; i++) {
      var c = text.charAt(i);
      w += /[\s.,:;'|]/.test(c) ? 0.34 : /[iljtrfI()\-]/.test(c) ? 0.47 : /[mwMW%@]/.test(c) ? 1.1 : /[0-9a-z\u00df-\u00ff\u0111]/.test(c) || c !== c.toUpperCase() ? 0.67 : 0.8;
    }
    return w;
  }

  function chartStacked(b, ctx) {
    var series = arr(b.series).filter(isObj);
    var cats = arr(b.categories).filter(isObj);
    if (!series.length || !cats.length) return fallbackBlock(b, ctx);
    var isPct = b.mode === "percent";
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var figs = [];
    if (tg) figs.push(tg.f);
    var missing = [];

    // Absolute mode stacks positive amounts up and negative ones down from zero
    // and labels the signed net; percent mode shares only non-negative amounts
    // (the package check rejects a negative one there).
    var catRows = cats.map(function (c) {
      var refs = arr(c.refs);
      var vals = [];
      var sum = 0, pos = 0, neg = 0, whole = true;
      series.forEach(function (_, si) {
        var id = str(refs[si]);
        var f = id ? useFig(ctx, id) : null;
        figs.push(f);
        if (id && !f) { missing.push(id); whole = false; }
        var v = isNum(f) ? (isPct ? Math.max(0, f.value) : f.value) : 0;
        vals.push({ id: id, f: f, v: v });
        sum += v;
        if (v > 0) pos += v; else neg += v;
      });
      var total = isPct ? sum : calc(vals.map(function (e) { return e.v; }), sum);
      return { label: str(c.label), vals: vals, total: total, sum: sum, pos: pos, neg: neg, base: whole ? sum : 0 };  // base: what a share is of; a missing part leaves it unknown
    });

    if (ctx.role === "doc" || stackedAsTable(b)) {
      var cellText = function (f) { return ctx.role === "doc" ? formatValue(f) : figText(f, true); };
      // The board's table and its phone cards keep a warning or risk series' status, as its colour and a word.
      var marked = stackedAsTable(b) && (ctx.role !== "doc" || ctx.phone);
      var statusOf = function (s) {
        if (!marked || (s.tone !== "warning" && s.tone !== "risk")) return "";
        return s.tone;
      };
      var cols = [w1t("Nhóm", "Category")].concat(series.map(function (s) {
        var st = statusOf(s);
        if (!st) return str(s.label);
        return { cls: "vb-status-" + st, text: str(s.label) + " · " + (st === "risk" ? w1t("Rủi ro", "Risk") : w1t("Cảnh báo", "Warning")) };
      }));
      if (!isPct) cols.push(w1t("Tổng", "Total"));
      var rows = catRows.map(function (cr) {
        var cells = [cr.label];
        cr.vals.forEach(function (entry, si) {
          var frag = document.createDocumentFragment();
          if (entry.f) {
            var txt = cellText(entry.f);
            if (isPct && cr.base > 0) txt += " (" + w1ShareText((entry.v / cr.base) * 100) + ")";
            frag.appendChild(document.createTextNode(txt));
            if (isEstimate(entry.f)) frag.appendChild(estimateBadge());
          } else {
            frag.appendChild(el("span", "missing", t("missingFigure", { id: entry.id })));
          }
          var st = statusOf(series[si]);
          cells.push({ cls: "num-cell" + (st ? " vb-status-" + st : ""), node: frag });
        });
        if (!isPct) {
          var firstF = cr.vals.find(function (e) { return !!e.f; });
          var unit = firstF && firstF.f.unit ? (firstF.f.unit === "%" ? "%" : " " + str(firstF.f.unit)) : "";
          cells.push({ cls: "num-cell", node: document.createTextNode(cr.total === null ? "—" : formatPlain({ value: cr.total }) + unit) });
        }
        return { _hl: false, cells: cells };
      });
      if (tg) {
        var tgNode = document.createDocumentFragment();
        tgNode.appendChild(document.createTextNode(tg.f ? cellText(tg.f) : t("missingFigure", { id: tg.id })));
        if (isEstimate(tg.f)) tgNode.appendChild(estimateBadge());
        var tgCell = { cls: "num-cell", node: tgNode };
        // On the slide the target is the whole chart's: one value across the series, named for itself on a phone card.
        if (marked) { tgCell.cls += " vb-span-all"; tgCell.span = cols.length - 1; tgCell.label = w1t("Giá trị", "Value"); }
        var tgCells = [tg.label || t("target"), tgCell];
        while (!marked && tgCells.length < cols.length) tgCells.push("—");
        rows.push({ _hl: false, cells: tgCells });
      }
      return chartDocTable(b, cols, rows, figs, ctx);
    }

    // Each series' classes: its place, then a tone of the one colour, or the status its author gave it.
    var isStatus = function (s) { return s.tone === "warning" || s.tone === "risk"; };
    var plain = series.filter(function (s) { return !isStatus(s); });
    var serCls = series.map(function (s, si) {
      return "is-s" + (si % 5) + " vb-tone " + (isStatus(s) ? "is-tone-" + s.tone : "vb-t" + seriesTone(plain.indexOf(s), plain.length));
    });

    var fig = el("figure", "chart vb-stacked-wrap");
    addNote(fig, blockTitle(b));

    var legend = el("div", "vb-chart-legend");
    series.forEach(function (s, si) {
      var item = el("span", "vb-legend-item");
      var sw = el("span", "vb-legend-swatch " + serCls[si]);
      item.appendChild(sw);
      item.appendChild(document.createTextNode(str(s.label)));
      legend.appendChild(item);
    });
    fig.appendChild(legend);

    var tops = catRows.map(function (c) { return c.pos; }).concat(tv !== null ? [tv] : []);
    var bottoms = catRows.map(function (c) { return c.neg; }).concat(tv !== null ? [tv] : []);
    var maxTotal = isPct ? 100 : Math.max(0, maxOf(tops)) * 1.15;
    var minTotal = isPct ? 0 : Math.min(0, minOf(bottoms)) * 1.15;
    if (maxTotal - minTotal <= 0) maxTotal = minTotal + 1;

    var W = Math.max(520, catRows.length * 96 + 64);
    var H = 290, LEFT = 32, RIGHT = W - 28, TOP = 30, BOTTOM = 232;
    var plotW = RIGHT - LEFT, plotH = BOTTOM - TOP;
    var py = function (v) { return TOP + (1 - clamp((v - minTotal) / (maxTotal - minTotal), 0, 1)) * plotH; };
    var zeroY = py(0);
    var slotW = plotW / Math.max(1, catRows.length);
    var barW = Math.min(64, slotW * 0.56);

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-stacked-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + catRows.map(function (c) { return c.label; }).join(", "));

    svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: zeroY.toFixed(1), y2: zeroY.toFixed(1), "class": "vb-chart-axis" }));

    if (tv !== null && !isPct) {
      var ty = py(tv);
      svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: ty.toFixed(1), y2: ty.toFixed(1), "class": "vb-chart-target" }));
      var tLab = svgEl("text", { x: RIGHT, y: (ty - 6).toFixed(1), "text-anchor": "end", "font-size": 12, "class": "vb-chart-target-label" });
      tLab.textContent = targetText(tg);
      svg.appendChild(tLab);
    }

    var unfit = [];  // a category with a label wider than its bar: every value not written in the bar is listed below
    catRows.forEach(function (cr, ci) {
      var left = [], wide = false;
      var cx = LEFT + (ci + 0.5) * slotW;
      var bx = cx - barW / 2;
      var posAcc = 0, negAcc = 0;
      cr.vals.forEach(function (entry, si) {
        var segVal = isPct ? (cr.base > 0 ? (entry.v / cr.base) * 100 : 0) : entry.v;
        var from = segVal >= 0 ? posAcc : negAcc;
        var yA = py(from), yB = py(from + segVal);
        var yTop = Math.min(yA, yB);
        var sh = Math.abs(yA - yB);
        if (segVal >= 0) posAcc += segVal; else negAcc += segVal;
        if (sh <= 0) return;
        // A segment of half a unit or more gives up up to a quarter unit at each end (never more
        // than a quarter of its height), so a strip of the surface separates it from its
        // neighbours and at least half its fill stays; a thinner one keeps all of its fill.
        var gap = sh >= 0.5 ? Math.min(0.25, sh / 4) : 0;
        svg.appendChild(svgEl("rect", {
          x: bx.toFixed(1), y: (yTop + gap).toFixed(2), width: barW.toFixed(1), height: (sh - 2 * gap).toFixed(2),
          "class": "vb-stacked-seg " + serCls[si]
        }));
        var lbl = isPct ? w1ShareText(segVal) : (entry.f ? figText(entry.f, true) : "");
        if (!lbl) return;
        var fits = w1BoldEms(lbl) * 11 <= barW - 2;
        if (sh < 18 || !fits) {
          var parts = isPct ? { num: lbl, rest: "" } : figParts(entry.f, true);
          left.push({ name: str(series[si].label), num: parts.num, rest: parts.rest });
          if (!fits && sh >= 18) wide = true;
          return;
        }
        var txt = svgEl("text", {
          x: cx.toFixed(1), y: (yTop + sh / 2 + 4).toFixed(1),
          "text-anchor": "middle", "font-size": 11,
          "class": "vb-stacked-seglab " + serCls[si]
        });
        txt.textContent = lbl;
        svg.appendChild(txt);
      });
      if (wide) {
        // A unit every value shares is written once, after the last one.
        var same = left.every(function (v) { return v.rest === left[0].rest; });
        unfit.push(cr.label + ": " + left.map(function (v, vi) {
          return v.name + " " + v.num + (v.rest && (!same || vi === left.length - 1) ? " " + v.rest : "");
        }).join(" · "));
      }
      if (!isPct) {
        var firstF = cr.vals.find(function (e) { return !!e.f; });
        var totText = formatPlain({ value: cr.sum }) + (firstF && firstF.f.unit ? (firstF.f.unit === "%" ? "%" : " " + str(firstF.f.unit)) : "");
        var totNode = svgEl("text", { x: cx.toFixed(1), y: (py(posAcc) - 7).toFixed(1), "text-anchor": "middle", "font-size": 12, "class": "vb-chart-val" });
        totNode.textContent = totText;
        svg.appendChild(totNode);
      }
      // The name uses its column's width (about 7 units a character at 12px); the full name stays in a title.
      var xlab = svgWrapText(svg, cr.label, cx.toFixed(1), BOTTOM + 20, Math.max(10, Math.floor(slotW / 7)), 14, {
        "text-anchor": "middle", "font-size": 12, "class": "vb-chart-xlab"
      });
      var xtitle = svgEl("title", {});
      xtitle.textContent = str(cr.label);
      xlab.appendChild(xtitle);
    });

    fig.appendChild(svg);
    if (unfit.length) {
      var vals = el("div", "vb-chart-legend vb-stacked-vals");
      unfit.forEach(function (line) { vals.appendChild(el("span", null, line)); });
      fig.appendChild(vals);
    }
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

  // A share as a whole percent, keeping one decimal when rounding would show 0% or 100% for a part
  // that is neither (99.5 reads "99,5%", not "100%").
  function w1ShareText(v) {
    var r = Math.round(v);
    var keep = (r === 0 && v > 0) || (r === 100 && v < 100);
    return formatPlain({ value: keep ? Math.round(v * 10) / 10 : r }) + "%";
  }
  register("chart/stacked", function (b, ctx) {
    return ctx.role === "doc" ? chartStacked(b, ctx) : withPhoneList(chartStacked(b, ctx), b, ctx, chartStacked, stackedAsTable(b));
  });
