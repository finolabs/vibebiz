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
  register("chart/bar", function (b, ctx) { return barChart(b, ctx); });
