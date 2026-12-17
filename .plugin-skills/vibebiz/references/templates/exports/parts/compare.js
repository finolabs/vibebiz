  // vibebiz part: compare

  // Compare, plain: two columns with an arrow (the tech document form); `relation: "contrast"` drops the arrow.
  function comparePlain(b, ctx, sides, emph) {
    var wrap = el("figure", "compare-wrap");
    addNote(wrap, blockTitle(b));
    var box = el("div", "compare");
    var figs = [];
    sides.forEach(function (sd, i) {
      if (i && b.relation !== "contrast") box.appendChild(icon("arrow", "compare-arrow"));
      var col = el("div", "side" + (i === emph ? " is-emph" : ""));
      if (!isObj(sd)) { col.appendChild(gapBadge()); box.appendChild(col); return; }
      if (sd.label) col.appendChild(el("div", "side-label", str(sd.label)));
      if (sd.ref) {
        var f = useFig(ctx, str(sd.ref));
        figs.push(f);
        var v = el("div", "side-value");
        if (f) { v.textContent = formatValue(f); v.setAttribute("data-figure", str(sd.ref)); }
        else { v.className += " missing"; v.textContent = t("missingFigure", { id: str(sd.ref) }); }
        col.appendChild(v);
        if (isEstimate(f)) col.appendChild(estimateBadge());
      }
      if (sd.caption) { var c = el("div", "side-caption"); c.appendChild(richText(sd.caption, ctx)); col.appendChild(c); }
      var items = arr(sd.items);
      if (items.length) {
        var ul = el("ul", "side-list");
        items.forEach(function (it) {
          var o = isObj(it) ? it : { text: it };
          var li = el("li");
          var span = el("span");
          if (o.ref) {
            span.appendChild(figNode(ctx, str(o.ref), "fig-inline", false));
            if (isEstimate(figOf(str(o.ref)))) span.appendChild(estimateBadge());
            span.appendChild(document.createTextNode("; "));
          }
          span.appendChild(richText(o.text, ctx));
          li.appendChild(span);
          ul.appendChild(li);
        });
        col.appendChild(ul);
      }
      if (!sd.ref && !items.length && !sd.caption) col.appendChild(gapBadge());
      box.appendChild(col);
    });
    wrap.appendChild(box);
    if (figs.length || b.source) addNote(wrap, sourceNote(b.source, figs, ctx));
    return wrap;
  }

  // Compare as two vertical bars from zero (baseline to target).
  function compareBars(b, ctx, sides, emph) {
    var wrap = el("figure", "compare-wrap");
    addNote(wrap, blockTitle(b));
    var figs = sides.map(function (sd) { return isObj(sd) && sd.ref ? useFig(ctx, str(sd.ref)) : null; });
    var max = 0;
    figs.forEach(function (f) { if (isNum(f) && f.value > max) max = f.value; });
    var box = el("div", "cbars");
    var labels = el("div", "cbar-labels");
    sides.forEach(function (sd, i) {
      var col = el("div", "cbar" + (i === emph ? " is-emph" : ""));
      var f = figs[i];
      if (!isObj(sd) || !sd.ref) {
        col.appendChild(gapBadge());
      } else {
        col.appendChild(figNode(ctx, str(sd.ref), "cbar-value", true));
        if (isEstimate(f)) col.appendChild(estimateBadge());
        var bar = el("div", "cbar-bar");
        var pct = isNum(f) && max > 0 ? Math.max(2, (Math.max(0, f.value) / max) * 75) : 0;
        bar.style.height = pct.toFixed(1) + "%";
        col.appendChild(bar);
      }
      box.appendChild(col);
      var lab = el("div", i === emph ? "is-emph" : null);
      if (isObj(sd) && sd.label) lab.appendChild(richText(sd.label, ctx));
      labels.appendChild(lab);
    });
    wrap.appendChild(box);
    wrap.appendChild(labels);
    addNote(wrap, sourceNote(b.source, figs, ctx));
    return wrap;
  }

  // Spec 009 compare v7: two groups of rows. On a wide slot the emphasised group sits in a deep circle,
  // white text, and the other group stays outside in neutral grey; each item is one 80 px row under a
  // hairline, with its figure, when the data gives one, at the row's end. A narrow slot keeps the rows
  // and drops the circle.
  function compareRows(b, ctx, sides, emph) {
    var wrap = el("figure", "compare-wrap vb-cmp" + (emph === 1 ? " is-flip" : ""));
    addNote(wrap, blockTitle(b));
    var grid = el("div", "vb-cmp-grid");
    var figs = [];
    sides.forEach(function (sd, i) {
      var col = el("div", "vb-cmp-side " + (i === emph ? "is-in" : "is-out"));
      // `relation: "sequence"`: the second group follows the first, so its head opens on an arrow.
      if (isObj(sd) && sd.label) {
        var head = el("div", "vb-cmp-head");
        if (i === 1 && b.relation === "sequence") {
          head.appendChild(icon("arrow", "vb-cmp-rel"));
          head.appendChild(el("span", "sr-only", t("sequenceNext")));
        }
        head.appendChild(document.createTextNode(str(sd.label)));
        col.appendChild(head);
      }
      if (isObj(sd) && (sd.ref || sd.caption)) {
        var lead = el("div", "vb-cmp-lead");
        if (sd.ref) {
          var f = useFig(ctx, str(sd.ref));
          figs.push(f);
          lead.appendChild(figNode(ctx, str(sd.ref), "vb-cmp-value", true));
          if (isEstimate(f)) lead.appendChild(estimateBadge());
        }
        if (sd.caption) { var c = el("div", "vb-cmp-caption"); c.appendChild(richText(sd.caption, ctx)); lead.appendChild(c); }
        col.appendChild(lead);
      }
      var items = isObj(sd) ? arr(sd.items) : [];
      if (items.length) {
        var ul = el("ul", "vb-cmp-rows");
        items.forEach(function (it) {
          var o = isObj(it) ? it : { text: it };
          var li = el("li", "vb-cmp-row");
          var tx = el("span", "vb-cmp-text");
          if (o.text) tx.appendChild(richText(o.text, ctx)); else tx.appendChild(gapBadge());
          li.appendChild(tx);
          if (o.ref) {
            var num = el("span", "vb-cmp-num");
            num.appendChild(figNode(ctx, str(o.ref), "fig-inline", true));
            if (isEstimate(figOf(str(o.ref)))) num.appendChild(estimateBadge());
            li.appendChild(num);
          }
          ul.appendChild(li);
        });
        col.appendChild(ul);
      }
      if (!isObj(sd) || (!items.length && !sd.ref && !sd.caption)) col.appendChild(gapBadge());
      grid.appendChild(col);
    });
    wrap.appendChild(grid);
    if (figs.length || b.source) addNote(wrap, sourceNote(b.source, figs, ctx));
    return wrap;
  }
  register("compare", function (b, ctx) {
    var emph = b.emphasis === 0 ? 0 : 1;
    var sides = arr(b.sides).slice(0, 2);
    while (sides.length < 2) sides.push(null);
    if (ctx.role !== "doc" && b.form === "bars") return compareBars(b, ctx, sides, emph);
    if (ctx.role !== "doc") return compareRows(b, ctx, sides, emph);
    return comparePlain(b, ctx, sides, emph);
  });
