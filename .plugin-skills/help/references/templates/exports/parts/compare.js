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
  register("compare", function (b, ctx) {
    var emph = b.emphasis === 0 ? 0 : 1;
    var sides = arr(b.sides).slice(0, 2);
    while (sides.length < 2) sides.push(null);
    return comparePlain(b, ctx, sides, emph);
  });
