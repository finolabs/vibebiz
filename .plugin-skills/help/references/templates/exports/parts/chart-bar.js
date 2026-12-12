  // vibebiz part: chart-bar

  function lowerFirst(s) {
    if (!s) return s;
    try { return s.charAt(0).toLocaleLowerCase(lang) + s.slice(1); } catch (e) { return s.charAt(0).toLowerCase() + s.slice(1); }
  }

  function barChart(b, ctx) {
    var fig = el("figure", "chart");
    addNote(fig, blockTitle(b));
    var items = figItems(b);
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var max = tv !== null && tv > 0 ? tv : 0;
    var min = tv !== null && tv < 0 ? tv : 0;  // a loss runs left from a shared zero, as on the board
    items.forEach(function (it) {
      var f = figOf(str(it.ref));
      if (isNum(f) && f.value > max) max = f.value;
      if (isNum(f) && f.value < min) min = f.value;
    });
    // With a target the values sit in their own lane after the track, so the guide never crosses one
    // (UI round 6); without one they follow their bar, which needs room after the longest.
    var scale = (max - min) * (tg ? 1.06 : 1.25);
    var at = function (v) { return (v - min) / scale; };
    var anyHl = items.some(function (it) { return it.highlight === true; });
    var box = el("div", "bars" + (tg ? " has-target" : ""));
    var figs = [];
    var above = { hl: 0, rest: 0 };  // the two fills of an above-target bar; the legend shows each one used
    var below = 0;
    var row0 = tg ? 2 : 1;  // with a target, row 1 holds its name and grows as the name wraps
    items.forEach(function (it, i) {
      var f = useFig(ctx, str(it.ref));
      figs.push(f);
      var v = isNum(f) ? f.value : null;
      var cls = "";
      if (!anyHl || it.highlight === true) cls += " bar-row-hl";
      if (tv !== null && v !== null) {
        if (v >= tv) { cls += " bar-row-above"; above[!anyHl || it.highlight === true ? "hl" : "rest"]++; } else { cls += " bar-row-below"; below++; }
      }
      var label = el("div", "bar-label" + cls, str(it.caption || it.ref));
      label.style.gridRow = String(i + row0);
      label.style.gridColumn = "1";
      var track = el("div", "bar-track" + cls);
      track.style.gridRow = String(i + row0);
      track.style.gridColumn = "2";
      var bar = el("span", "bar-fill");
      var pct = v !== null && scale > 0 ? Math.max(0.6, (Math.abs(v) / scale) * 100) : 0;
      bar.style.width = pct.toFixed(2) + "%";
      if (min < 0 && v !== null) {
        bar.style.marginLeft = (at(Math.min(0, v)) * 100).toFixed(2) + "%";
        if (v < 0) bar.className += " is-neg";
      }
      track.appendChild(bar);
      var val = el("span", "bar-value");
      if (f) {
        val.appendChild(document.createTextNode(figText(f, true)));
        if (isEstimate(f)) val.appendChild(estimateBadge());
      } else {
        val.appendChild(el("span", "missing", t("missingFigure", { id: str(it.ref) })));
      }
      box.appendChild(label);
      box.appendChild(track);
      if (tg) {
        val.className = "bar-value bar-lane" + cls;
        val.style.gridRow = String(i + row0);
        val.style.gridColumn = "3";
        box.appendChild(val);
      } else {
        track.appendChild(val);
      }
    });
    if (tg) {
      figs.push(tg.f);
      var zone = el("div", "bar-target" + (tv !== null && scale > 0 ? "" : " is-missing"));
      zone.style.gridRow = "1 / span " + (Math.max(1, items.length) + 1);
      var line = el("div", "bar-target-line");
      // The target's name is its own element, so the tech record names it as the board does (2c). It sits in
      // its own grid row beside the line, so a name that wraps pushes the bars down instead of covering one.
      var lab = el("span", "bar-target-label");
      if (tv !== null && scale > 0) {
        line.style.left = (at(tv) * 100).toFixed(2) + "%";
        // How far along the track the line stands, so a wide page sets the name beside it, on its left past the
        // middle where the room is.
        lab.style.setProperty("--at", at(tv).toFixed(4));
        if (at(tv) > 0.5) lab.className += " is-far";
      }
      if (tg.label) { lab.appendChild(el("span", null, tg.label)); lab.appendChild(document.createTextNode(" ")); }
      lab.appendChild(document.createTextNode(tg.f ? figText(tg.f, true) : t("missingFigure", { id: tg.id })));
      if (isEstimate(tg.f)) lab.appendChild(estimateBadge());
      zone.appendChild(line);
      box.appendChild(zone);
      box.appendChild(lab);
    }
    fig.appendChild(box);
    if (tg && tv !== null && (above.hl || above.rest || below)) {
      var legend = el("div", "chips");
      var name = lowerFirst(tg.label) || lowerFirst(t("target"));
      [[(above.hl ? ["is-above is-hl"] : []).concat(above.rest ? ["is-above"] : []), "aboveTarget"],
        [below ? [""] : [], "belowTarget"]].forEach(function (k) {
        if (!k[0].length) return;
        var chip = el("span", "chip");
        k[0].forEach(function (c) { chip.appendChild(el("span", "chip-dot" + (c ? " " + c : ""))); });
        chip.appendChild(document.createTextNode(t(k[1], { label: name })));
        legend.appendChild(chip);
      });
      fig.appendChild(legend);
    }
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  // Board v4 (part 1 mock chart-bar): columns from a 1.5 px baseline, fully rounded at the top; accent only on
  // the item the data marks, the rest --mark-2 (no mark → all one colour); the value above its column, left on
  // the column's edge like the category under it; unit and period once in the block head; a target is a
  // dashed --target-ink line across the columns with its label in its own right margin.
  function barColumns(b, ctx) {
    var items = figItems(b);
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var figs = items.map(function (it) { return useFig(ctx, str(it.ref)); });
    var all = figs.concat(tg ? [tg.f] : []);
    var unit = vcUnit(all);
    var fig = el("figure", "vc-fig vc-bar");
    vcHead(fig, b, unit, all);
    var vals = [0];
    figs.forEach(function (f) { if (isNum(f)) vals.push(f.value); });
    if (tv !== null) vals.push(tv);
    var hi = maxOf(vals), lo = minOf(vals);
    var W = vcWidth(ctx), n = Math.max(1, items.length);
    var tText = tg ? (tg.label ? tg.label + ": " : "") + (tg.f ? vcNum(tg.f, unit) : t("missingFigure", { id: tg.id })) : "";
    var tW = tg ? vcTW(tText, 14, true) + 32 : 0;
    var plotW = Math.max(160, W - tW);
    var pitch = Math.min(256, plotW / n), bw = Math.min(96, Math.round(pitch * 0.6));
    var TOP = 40, SPAN = vcRoom(ctx) - 104, k = hi - lo > 0 ? SPAN / (hi - lo) : 0;
    var base = TOP + hi * k;
    var bottom = TOP + SPAN;
    var H = bottom + 64;
    var xe = (n - 1) * pitch + bw;
    var svg = vcSvg(W, H, (b.title ? str(b.title) + ": " : "") + items.map(function (it, i) {
      return str(it.caption || it.ref) + " " + (isNum(figs[i]) ? figText(figs[i], true) : "");
    }).join(", ") + (tg && tv !== null ? "; " + tText : ""));
    var anyHl = items.some(function (it) { return it.highlight === true; });
    var labels = [], est = false;
    items.forEach(function (it, i) {
      var f = figs[i], x = i * pitch, hl = anyHl && it.highlight === true;
      if (isNum(f)) {
        var y = base - Math.max(0, f.value) * k, h = Math.abs(f.value) * k;
        if (f.value < 0) vcPath(svg, vcBar(x, base, bw, Math.max(2, h), "down"), "vc-mk");
        else vcPath(svg, vcBar(x, y, bw, Math.max(2, h), "up"), hl ? "vc-ac" : "vc-mk");
        var vy = f.value < 0 ? base + h + 22 : y - 18, txt = vcNum(f, unit), w = vcTW(txt, 16, true);
        labels.push([x, vy, txt, hl, isEstimate(f), w]);
        if (isEstimate(f)) est = true;
      }
      vcWrap(svg, str(it.caption || it.ref), x, bottom + 33, Math.max(8, Math.floor(pitch / 9)), 24, hl ? "vc-lb" : "vc-l");
    });
    if (tg && tv !== null) {
      var ty = base - tv * k;
      vcLine(svg, 0, ty, xe + 8, ty, "vc-tgh");
      vcLine(svg, 0, ty, xe + 8, ty, "vc-tg");
      vcT(svg, xe + 32, ty + 5, "vc-tl", tText);
      if (isEstimate(tg.f) && tg.f) {
        var lead = tg.label ? tg.label + ": " : "";
        vcHz(svg, svg, xe + 32 + vcTW(lead, 14, true), ty + 5, vcTW(vcNum(tg.f, unit), 14, true));
        est = true;
      }
    }
    labels.forEach(function (l) {
      vcBack(svg, l[0] - 4, l[1] - 22, l[5] + 8, l[4] ? 34 : 28);
      vcT(svg, l[0], l[1], l[3] ? "vc-vk" : "vc-v", l[2]);
      if (l[4]) vcHz(svg, svg, l[0], l[1], Math.min(l[5], 48));
    });
    vcLine(svg, 0, base, xe + 8, base, "vc-base");
    fig.appendChild(svg);
    if (est) vcEstFlag(fig);
    items.forEach(function (it, i) { if (!figs[i]) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(it.ref) }))); });
    addNote(fig, sourceNote(b.source, all, ctx));
    return fig;
  }
  register("chart/bar", function (b, ctx) { return ctx.role === "doc" ? barChart(b, ctx) : withPhoneList(barColumns(b, ctx), b, ctx, barChart, true); });
