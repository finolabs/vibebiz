  // vibebiz part: options
  // Board options (spec 009 v3): side-by-side cells compared on the same criteria (the measure, gains,
  // costs). The chosen option is the deep cell with its figure large. One shared scale is drawn only when
  // every option has a numeric figure in the data. More than five options read as a compact table, no scale.
  var OPT_CELLS_MAX = 5;

  function optLines(o, ctx, box) {
    [["pros", "plus", "is-pro"], ["cons", "minus", "is-con"]].forEach(function (k) {
      if (!o[k[0]]) return;
      var line = el("div", "vb-opt-line " + k[2]);
      line.appendChild(icon(k[1]));
      var span = el("span");
      span.appendChild(richText(o[k[0]], ctx));
      line.appendChild(span);
      box.appendChild(line);
    });
  }

  // The option's figure (or range), its unit smaller; an estimate keeps its badge for the hatched mark.
  function optValue(o, ctx) {
    var box = el("div", "vb-opt-value");
    var id = str(o.ref);
    var node = o.ref_high ? rangeNode(ctx, id, str(o.ref_high), "vb-opt-num", true) : figNode(ctx, id, "vb-opt-num", true);
    box.appendChild(node);
    if (isEstimate(figOf(id)) || (o.ref_high && isEstimate(figOf(str(o.ref_high))))) box.appendChild(estimateBadge());
    return box;
  }

  // One shared scale from 0 to the largest figure: a dot for a single figure, a segment for a range,
  // hatched when an estimate. Only when every option has a numeric figure (never a made-up scale).
  function optScale(items, ctx) {
    var spans = [];
    var max = 0;
    var maxFig = null;
    for (var i = 0; i < items.length; i++) {
      var lo = items[i].ref ? figOf(str(items[i].ref)) : null;
      var hi = items[i].ref_high ? figOf(str(items[i].ref_high)) : null;
      if (!isNum(lo) || (items[i].ref_high && !isNum(hi))) return null;
      spans.push([lo, hi]);
      [lo, hi].forEach(function (f) { if (isNum(f) && f.value > max) { max = f.value; maxFig = f; } });
    }
    if (!(max > 0)) return null;
    var box = el("div", "vb-opt-scale");
    box.setAttribute("aria-hidden", "true");
    // One lane per option on the same axis, so marks never overlap; the names sit in one column before it.
    items.forEach(function (o, k) {
      var lo = spans[k][0];
      var hi = spans[k][1];
      var est = isEstimate(lo) || isEstimate(hi);
      var a = Math.max(0, lo.value) / max * 100;
      var b = hi ? Math.max(a, hi.value / max * 100) : a;
      var lane = el("div", "vb-opt-lane" + (o.chosen === true ? " is-chosen" : ""));
      var mark = el("span", "vb-opt-mark" + (hi ? " is-range" : "") + (est ? " is-est" : ""));
      mark.style.left = a.toFixed(2) + "%";
      if (hi) mark.style.width = (b - a).toFixed(2) + "%";
      lane.appendChild(el("span", "vb-opt-mark-name", str(o.name)));
      var track = el("span", "vb-opt-track");
      track.appendChild(mark);
      lane.appendChild(track);
      box.appendChild(lane);
    });
    var ticks = el("div", "vb-opt-ticks");
    ticks.appendChild(el("span"));
    ticks.appendChild(el("span", null, "0"));
    ticks.appendChild(el("span", null, figText(maxFig, true)));
    box.appendChild(ticks);
    return box;
  }

  function optCell(o, b, ctx, withMeasure, scale, caption) {
    var chosen = o.chosen === true;
    var cell = el("li", "vb-opt-cell" + (chosen ? " is-chosen" : ""));
    var head = el("div", "vb-opt-head");
    var name = el("div", "vb-opt-name");
    if (str(o.name)) name.appendChild(richText(o.name, ctx)); else name.appendChild(gapBadge());
    head.appendChild(name);
    if (chosen) head.appendChild(el("div", "vb-opt-tag", t("chosen")));
    cell.appendChild(head);
    if (o.ref) {
      cell.appendChild(optValue(o, ctx));
      if (b.measure && caption) cell.appendChild(el("div", "vb-opt-measure", str(b.measure)));
      if (o.summary) { var s = el("div", "vb-opt-summary"); s.appendChild(richText(o.summary, ctx)); cell.appendChild(s); }
    } else if (withMeasure) {
      // No figure: the option's own summary stands in its place, else it says it has none.
      var m = el("div", "vb-opt-summary" + (o.summary ? "" : " is-none"));
      if (o.summary) m.appendChild(richText(o.summary, ctx)); else m.appendChild(document.createTextNode(t("noMeasure")));
      cell.appendChild(m);
    } else if (o.summary) {
      var sm = el("div", "vb-opt-summary");
      sm.appendChild(richText(o.summary, ctx));
      cell.appendChild(sm);
    }
    if (chosen && scale) cell.appendChild(scale);
    var lines = el("div", "vb-opt-lines");
    optLines(o, ctx, lines);
    if (lines.childNodes.length) cell.appendChild(lines);
    return cell;
  }

  function optionCells(b, ctx) {
    var items = arr(b.items).filter(isObj);
    var withMeasure = items.some(function (o) { return !!o.ref; });
    var compact = items.length > OPT_CELLS_MAX;
    var chosen = items.filter(function (o) { return o.chosen === true; })[0] || null;
    var scale = compact ? null : optScale(items, ctx);
    var box = el("div", "vb-opt" + (compact ? " is-compact" : "") + (chosen && !compact ? " has-chosen" : ""));
    var list = el("ul", "vb-opt-cells");
    if (compact) {
      var cols = el("li", "vb-opt-cols");
      cols.setAttribute("aria-hidden", "true");
      [t("optName"), withMeasure ? str(b.measure) : "", t("optPros"), t("optCons")].forEach(function (h) { cols.appendChild(el("span", null, h)); });
      list.appendChild(cols);
    }
    // Beside the chosen cell, options with a figure come first so the figures sit next to each other.
    var others = items.filter(function (o) { return o !== chosen; });
    if (chosen && !compact) others = others.filter(function (o) { return !!o.ref; }).concat(others.filter(function (o) { return !o.ref; }));
    var order = chosen && !compact ? [chosen].concat(others) : items;
    // The measure is named once: under the chosen figure, or under each figure when no option is chosen.
    order.forEach(function (o) { list.appendChild(optCell(o, b, ctx, withMeasure, scale, !compact && (!chosen || o === chosen))); });
    if (chosen && !compact) {
      var n = others.length;
      var c = n > 1 ? 2 : 1;
      list.style.setProperty("--opt-cols", String(c));
      list.style.setProperty("--opt-rows", String(Math.max(1, Math.ceil(n / c))));
      if (n > 1 && n % 2 === 1) list.children[1].className += " is-wide";
    } else if (!compact) list.style.setProperty("--opt-cols", String(Math.max(1, items.length)));
    box.appendChild(list);
    // No chosen cell to hold it: the shared scale sits under the cells.
    if (scale && !(chosen && !compact)) box.appendChild(scale);
    return box;
  }

  // Options as cards (tech document), with the measure as a line.
  function optionCards(b, ctx) {
    var box = el("div", "options");
    arr(b.items).forEach(function (o) {
      if (!isObj(o)) return;
      var chosen = o.chosen === true;
      var col = el("div", "opt" + (chosen ? " is-chosen" : ""));
      var name = el("div", "opt-name");
      name.appendChild(richText(o.name, ctx));
      col.appendChild(name);
      if (chosen) {
        var tag = el("div", "opt-chosen");
        tag.appendChild(document.createTextNode(t("chosen")));
        col.appendChild(tag);
      }
      if (o.summary) { var s = el("div", "opt-summary"); s.appendChild(richText(o.summary, ctx)); col.appendChild(s); }
      [["pros", "plus", "opt-pro"], ["cons", "minus", "opt-con"]].forEach(function (k) {
        if (!o[k[0]]) return;
        var line = el("div", "opt-line " + k[2]);
        line.appendChild(icon(k[1]));
        var span = el("span");
        span.appendChild(richText(o[k[0]], ctx));
        line.appendChild(span);
        col.appendChild(line);
      });
      if (o.ref) {
        var m = el("div", "opt-line");
        var ms = el("span");
        if (b.measure) ms.appendChild(document.createTextNode(str(b.measure) + ": "));
        ms.appendChild(richText("{{" + str(o.ref) + "}}" + (o.ref_high ? " → {{" + str(o.ref_high) + "}}" : ""), ctx));
        m.appendChild(ms);
        col.appendChild(m);
      }
      box.appendChild(col);
    });
    return box;
  }
  register("options", function (b, ctx) {
    return ctx.role === "doc" ? optionCards(b, ctx) : optionCells(b, ctx);
  });
