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
    items.forEach(function (it) {
      var f = figOf(str(it.ref));
      if (isNum(f) && f.value > max) max = f.value;
    });
    // With a target the values sit in their own lane after the track, so the guide never crosses one
    // (UI round 6); without one they follow their bar, which needs room after the longest.
    var scale = max > 0 ? max * (tg ? 1.06 : 1.25) : 0;
    var anyHl = items.some(function (it) { return it.highlight === true; });
    var box = el("div", "bars" + (tg ? " has-target" : ""));
    var figs = [];
    var above = { hl: 0, rest: 0 };  // the two fills of an above-target bar; the legend shows each one used
    var below = 0;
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
      label.style.gridRow = String(i + 1);
      label.style.gridColumn = "1";
      var track = el("div", "bar-track" + cls);
      track.style.gridRow = String(i + 1);
      track.style.gridColumn = "2";
      var bar = el("span", "bar-fill");
      var pct = v !== null && scale > 0 ? Math.max(0.6, (Math.max(0, v) / scale) * 100) : 0;
      bar.style.width = pct.toFixed(2) + "%";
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
        val.style.gridRow = String(i + 1);
        val.style.gridColumn = "3";
        box.appendChild(val);
      } else {
        track.appendChild(val);
      }
    });
    if (tg) {
      figs.push(tg.f);
      var zone = el("div", "bar-target" + (tv !== null && scale > 0 ? "" : " is-missing"));
      zone.style.gridRow = "1 / span " + Math.max(1, items.length);
      var line = el("div", "bar-target-line");
      if (tv !== null && scale > 0) line.style.left = ((tv / scale) * 100).toFixed(2) + "%";
      var lab = el("span", "bar-target-label", targetText(tg));
      if (isEstimate(tg.f)) lab.appendChild(estimateBadge());
      line.appendChild(lab);
      zone.appendChild(line);
      box.appendChild(zone);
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
  register("chart/bar", barChart);
