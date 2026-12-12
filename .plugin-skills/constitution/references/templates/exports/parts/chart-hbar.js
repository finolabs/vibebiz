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

    return hbarV4(b, ctx, rowsData, tg, tv, figs, missing);
  }
  // Board v4 (part 1 mock chart-hbar): names left, bars from a 1.5 px zero line, 24 tall and fully rounded at
  // the free end; the value 8 px after the bar; accent only on the marked row; a threshold is a dashed
  // --target-ink line across the rows with its label once above the plot; unit and period in the block head.
  function hbarV4(b, ctx, rowsData, tg, tv, figs, missing) {
    var unit = vcUnit(figs);
    var fig = el("figure", "vc-fig vc-hbar");
    vcHead(fig, b, unit, figs);
    var W = vcWidth(ctx), n = rowsData.length;
    var LX = Math.max(128, Math.min(320, Math.floor(W * 0.3 / 64) * 64));
    var maxVal = 0, maxTxt = "";
    rowsData.forEach(function (rd) { if (isNum(rd.f)) { maxVal = Math.max(maxVal, rd.f.value); var tx = vcNum(rd.f, unit); if (tx.length > maxTxt.length) maxTxt = tx; } });
    if (tv !== null) maxVal = Math.max(maxVal, tv);
    var LEN = Math.max(96, W - LX - vcTW(maxTxt, 16, true) - 16);
    var k = maxVal > 0 ? LEN / maxVal : 0;
    var BH = 24, TOP = tg ? 32 : 8, pitch = Math.max(40, Math.min(72, Math.floor((vcRoom(ctx) - TOP - 16) / Math.max(1, n) / 8) * 8));
    var H = TOP + 16 + (n - 1) * pitch + BH + 16;
    var svg = vcSvg(W, H, (b.title ? str(b.title) + ": " : "") + rowsData.map(function (rd) {
      return rd.label + " " + (rd.f ? figText(rd.f, true) : "");
    }).join(", ") + (tg && tv !== null ? "; " + (tg.label || t("target")) + " " + figText(tg.f, true) : ""));
    var anyHl = rowsData.some(function (rd) { return rd.item.highlight === true; });
    var est = false, vals = [];
    var top = TOP, bot = TOP + 16 + (n - 1) * pitch + BH + 16;
    rowsData.forEach(function (rd, i) {
      var y = TOP + 16 + i * pitch, hl = anyHl && rd.item.highlight === true;
      var mx = Math.max(10, Math.floor((LX - 24) / 8.2));
      vcWrap(svg, rd.label, 0, y + 18 - (vcLines(rd.label, mx).length - 1) * 12, mx, 24, hl ? "vc-lb" : "vc-l");
      if (isNum(rd.f)) {
        var w = Math.max(2, Math.max(0, rd.f.value) * k);
        vcPath(svg, vcBar(LX, y, w, BH, "right", BH / 2), hl ? "vc-ac" : "vc-mk");
        var txt = vcNum(rd.f, unit);
        vals.push([LX + w + 8, y + 18, txt, hl, isEstimate(rd.f)]);
        if (isEstimate(rd.f)) est = true;
      }
    });
    if (tg && tv !== null) {
      var tx = LX + tv * k, tText = (tg.label ? tg.label + ": " : "") + vcNum(tg.f, unit);
      vcLine(svg, tx, top, tx, bot, "vc-tgh");
      vcLine(svg, tx, top, tx, bot, "vc-tg");
      var anchor = tx + vcTW(tText, 14, true) / 2 > W ? "end" : "middle";
      vcT(svg, anchor === "end" ? W : tx, top - 8, "vc-tl", tText, anchor);
      if (isEstimate(tg.f)) est = true;
    }
    vcLine(svg, LX, top, LX, bot, "vc-base");
    vals.forEach(function (v) {
      vcT(svg, v[0], v[1], v[3] ? "vc-vk" : "vc-v", v[2]);
      if (v[4]) vcHz(svg, svg, v[0], v[1], vcTW(v[2], 16, true));
    });
    fig.appendChild(svg);
    if (est) vcEstFlag(fig);
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("chart/hbar", function (b, ctx) {
    return ctx.role === "doc" ? chartHbar(b, ctx) : withPhoneList(chartHbar(b, ctx), b, ctx, chartHbar, false);
  });
