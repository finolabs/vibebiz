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
        return { cls: "vb-status-" + st, text: str(s.label) + ", " + (st === "risk" ? w1t("Rủi ro", "Risk") : w1t("Cảnh báo", "Warning")) };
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

    // Board v4 (part 1 mock chart-stacked): columns 112 wide grouped from the left on a 1.5 px baseline, a 2 px
    // surface gap between segments, the stack rounded at its free end; the value of each segment inside it, the
    // total above the column; series named beside the last column (no swatch legend); unit and period once.
    var segFigs = [];
    catRows.forEach(function (cr) { cr.vals.forEach(function (e) { if (e.f) segFigs.push(e.f); }); });
    var unit = isPct ? null : vcUnit(segFigs);
    var fig = el("figure", "vc-fig vb-stacked-wrap");
    vcHead(fig, b, unit, segFigs);

    var tops = catRows.map(function (c) { return c.pos; }).concat(tv !== null ? [tv] : []);
    var bottoms = catRows.map(function (c) { return c.neg; }).concat(tv !== null ? [tv] : []);
    var maxTotal = isPct ? 100 : Math.max(0, maxOf(tops));
    var minTotal = isPct ? 0 : Math.min(0, minOf(bottoms));
    if (maxTotal - minTotal <= 0) maxTotal = minTotal + 1;

    var W = vcWidth(ctx), n = catRows.length;
    var keyW = Math.max.apply(null, series.map(function (s) { return vcTW(str(s.label), 16); })) + 24;
    var tText = tg ? (tg.label ? tg.label + ": " : "") + (tg.f ? vcNum(tg.f, unit) : "") : "";
    var plotRight = W - Math.max(keyW, tg && tv !== null && !isPct ? vcTW(tText, 14, true) + 24 : 0);
    var slotW = Math.min(192, Math.max(64, plotRight / Math.max(1, n)));
    var barW = Math.min(112, Math.round(slotW * 0.6));
    var TOP = 40, plotH = vcRoom(ctx) - 104, BOTTOM = TOP + plotH, H = BOTTOM + 64;
    var py = function (v) { return TOP + (1 - clamp((v - minTotal) / (maxTotal - minTotal), 0, 1)) * plotH; };
    var zeroY = py(0);
    var xe = (n - 1) * slotW + barW;

    var svg = vcSvg(W, H, (b.title ? str(b.title) + ": " : "") + catRows.map(function (c) { return c.label; }).join(", "));
    var est = false, lastMids = [];
    if (tv !== null && !isPct) {
      var ty = py(tv);
      vcLine(svg, 0, ty, xe + 8, ty, "vc-tgh");
      vcLine(svg, 0, ty, xe + 8, ty, "vc-tg");
      vcT(svg, xe + 24, ty + 5, "vc-tl", tText);
      if (isEstimate(tg.f)) est = true;
    }

    var unfit = [];  // a category with a label wider than its bar: every value not written in the bar is listed below
    catRows.forEach(function (cr, ci) {
      var left = [], wide = false;
      var bx = ci * slotW, cx = bx + barW / 2;
      var posAcc = 0, negAcc = 0;
      // The stack's free end is rounded: its segments are drawn inside the column's own rounded outline.
      var clipId = "vc-stk-" + String(++vcSeq);
      var clip = svgEl("clipPath", { id: clipId });
      var pTop = py(cr.pos), pBot = py(cr.neg);
      clip.appendChild(svgEl("path", { d: vcBar(bx, pTop, barW, Math.max(0, zeroY - pTop), "up") + (pBot > zeroY ? vcBar(bx, zeroY, barW, pBot - zeroY, "down") : "") }));
      svg.appendChild(clip);
      var g = svgEl("g", { "clip-path": "url(#" + clipId + ")" });
      svg.appendChild(g);
      var labs = [];
      cr.vals.forEach(function (entry, si) {
        var segVal = isPct ? (cr.base > 0 ? (entry.v / cr.base) * 100 : 0) : entry.v;
        var from = segVal >= 0 ? posAcc : negAcc;
        var yA = py(from), yB = py(from + segVal);
        var yTop = Math.min(yA, yB);
        var sh = Math.abs(yA - yB);
        if (segVal >= 0) posAcc += segVal; else negAcc += segVal;
        if (sh <= 0) return;
        // A segment gives up a sliver at each end (never more than a sixth of its height), so a strip of the
        // surface separates it from its neighbours (2 px at full size).
        var gap = sh >= 0.5 ? Math.min(1, sh / 6) : 0;
        g.appendChild(svgEl("rect", {
          x: bx.toFixed(1), y: (yTop + gap).toFixed(2), width: barW.toFixed(1), height: (sh - 2 * gap).toFixed(2),
          "class": "vb-stacked-seg " + serCls[si]
        }));
        if (ci === n - 1) lastMids.push([si, yTop + sh / 2]);
        var lbl = isPct ? w1ShareText(segVal) : (entry.f ? vcNum(entry.f, unit) : "");
        if (!lbl) return;
        var lw = w1BoldEms(lbl) * 14, fits = lw <= barW - 8;
        if (sh < 24 || !fits) {
          var parts = isPct ? { num: lbl, rest: "" } : figParts(entry.f, true);
          left.push({ name: str(series[si].label), num: parts.num, rest: parts.rest });
          if (!fits && sh >= 24) wide = true;
          return;
        }
        labs.push([bx + Math.min(12, Math.max(4, (barW - lw) / 2)), yTop + sh / 2 + 5, lbl, serCls[si], isEstimate(entry.f)]);
      });
      labs.forEach(function (l) {
        var tx = svgEl("text", { x: l[0].toFixed(1), y: l[1].toFixed(1), "class": "vb-stacked-seglab " + l[3] });
        tx.textContent = l[2];
        svg.appendChild(tx);
        if (l[4]) { vcHz(svg, svg, l[0], l[1] - 2, vcTW(l[2], 14, true)); est = true; }
      });
      if (wide) {
        // A unit every value shares is written once, after the last one.
        var same = left.every(function (v) { return v.rest === left[0].rest; });
        unfit.push(cr.label + ": " + left.map(function (v, vi) {
          return v.name + " " + v.num + (v.rest && (!same || vi === left.length - 1) ? " " + v.rest : "");
        }).join("; "));
      }
      if (!isPct) {
        var firstF = cr.vals.find(function (e) { return !!e.f; });
        var p0 = firstF ? figParts(firstF.f, true) : { rest: "" };
        var totText = formatPlain({ value: cr.sum }) + (unit === null && firstF && firstF.f.unit ? (firstF.f.unit === "%" ? "%" : " " + str(firstF.f.unit)) : (p0.rest === "" && firstF && firstF.f.unit === "%" ? "%" : ""));
        var ty2 = py(posAcc) - 18;
        vcT(svg, bx, ty2, "vc-v vb-stacked-total", totText);
        if (cr.vals.some(function (e) { return isEstimate(e.f); })) { vcHz(svg, svg, bx, ty2, vcTW(totText, 16, true)); est = true; }
      }
      vcWrap(svg, cr.label, bx, BOTTOM + 33, Math.max(8, Math.floor(slotW / 9)), 24, "vc-l");
    });
    vcLine(svg, -8, zeroY, xe + 8, zeroY, "vc-base");
    // Series named beside the last column, at each segment's middle, pushed apart to one line each.
    lastMids.sort(function (a, c) { return c[1] - a[1]; });
    var prev = Infinity;
    lastMids.forEach(function (m) {
      var y = Math.min(m[1] + 5, prev - 24);
      vcT(svg, xe + 16, y, "vc-l vb-stacked-key", str(series[m[0]].label));
      prev = y;
    });

    fig.appendChild(svg);
    if (unfit.length) {
      var vals = el("div", "vb-chart-legend vb-stacked-vals");
      unfit.forEach(function (line) { vals.appendChild(el("span", null, line)); });
      fig.appendChild(vals);
    }
    if (est || figs.some(isEstimate)) vcEstFlag(fig);
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  // A share as a whole percent, keeping one decimal when rounding would show 0% or 100% for a part
  // that is neither (99.5 reads "99,5%", not "100%"); on the idea page, below 0.05 or from 99.95 it reads
  // "<0,1%" or ">99,9%", while the board and tech views keep their rounding (spec 008 P11).
  function w1ShareText(v) {
    if (EVERY_DIGIT && v > 0 && v < 0.05) return "<" + formatPlain({ value: 0.1 }) + "%";
    if (EVERY_DIGIT && v >= 99.95 && v < 100) return ">" + formatPlain({ value: 99.9 }) + "%";
    var r = Math.round(v);
    var keep = (r === 0 && v > 0) || (r === 100 && v < 100);
    return formatPlain({ value: keep ? Math.round(v * 10) / 10 : r }) + "%";
  }
  register("chart/stacked", function (b, ctx) {
    return ctx.role === "doc" ? chartStacked(b, ctx) : withPhoneList(chartStacked(b, ctx), b, ctx, chartStacked, stackedAsTable(b));
  });
