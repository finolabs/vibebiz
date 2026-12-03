  // vibebiz part: compare

  // Compare, plain: two columns with an arrow (also the tech document form).
  function comparePlain(b, ctx, sides, emph) {
    var wrap = el("figure", "compare-wrap");
    addNote(wrap, blockTitle(b));
    var box = el("div", "compare");
    var figs = [];
    sides.forEach(function (sd, i) {
      if (i) box.appendChild(icon("arrow", "compare-arrow"));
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
          li.appendChild(icon(i === emph ? "check" : "dot"));
          var span = el("span");
          if (o.ref) {
            span.appendChild(figNode(ctx, str(o.ref), "fig-inline", false));
            if (isEstimate(figOf(str(o.ref)))) span.appendChild(estimateBadge());
            span.appendChild(document.createTextNode(" · "));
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

  // Compare as two groups of cards under a count (now and later).
  function compareCards(b, ctx, sides, emph) {
    var wrap = el("figure", "compare-wrap");
    addNote(wrap, blockTitle(b));
    var box = el("div", "ccards");
    sides.forEach(function (sd, i) {
      if (i) box.appendChild(icon("arrow", "compare-arrow"));
      var col = el("div", "cgroup" + (i === emph ? " is-emph" : ""));
      var items = isObj(sd) ? arr(sd.items) : [];
      col.style.flexGrow = String(Math.max(1, items.length));
      var head = el("div", "cgroup-head");
      if (items.length) head.appendChild(el("span", "cgroup-count", String(items.length)));
      if (isObj(sd) && sd.label) head.appendChild(el("span", "cgroup-label", str(sd.label)));
      col.appendChild(head);
      if (!items.length) { col.appendChild(gapBadge()); box.appendChild(col); return; }
      var grid = el("div", "ccard-grid");
      items.forEach(function (it) {
        var o = isObj(it) ? it : { text: it };
        var card = el("div", "ccard");
        card.appendChild(icon(str(o.icon || "dot"), "ccard-ico"));
        var body = el("div", "ccard-body");
        if (o.ref) {
          body.appendChild(figNode(ctx, str(o.ref), "ccard-value", true));
          if (isEstimate(figOf(str(o.ref)))) body.appendChild(estimateBadge());
        }
        var tx = el("div", "ccard-text");
        tx.appendChild(richText(o.text, ctx));
        body.appendChild(tx);
        card.appendChild(body);
        grid.appendChild(card);
      });
      col.appendChild(grid);
      box.appendChild(col);
    });
    wrap.appendChild(box);
    if (b.source) addNote(wrap, sourceNote(b.source, [], ctx));
    return wrap;
  }
  register("compare", function (b, ctx) {
    var emph = b.emphasis === 0 ? 0 : 1;
    var sides = arr(b.sides).slice(0, 2);
    while (sides.length < 2) sides.push(null);
    if (ctx.role !== "doc" && b.form === "bars") return compareBars(b, ctx, sides, emph);
    if (ctx.role !== "doc" && b.form === "cards") return compareCards(b, ctx, sides, emph);
    return comparePlain(b, ctx, sides, emph);
  });
