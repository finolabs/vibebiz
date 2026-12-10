  // vibebiz part: figures

  // Tech document: a figure tile (value, caption).
  function numTile(it, ctx, size) {
    var f = useFig(ctx, str(it.ref));
    var tile = el("div", "num num-" + size);
    var body = el("div", "num-body");
    var v = el("div", "num-value");
    if (f) {
      var to = it.to_ref ? useFig(ctx, str(it.to_ref)) : null;
      var txt = to ? rangeText(f, to, false) : formatValue(f);
      v.textContent = txt;
      if (txt.length > 9) v.className += " is-long";
      v.setAttribute("data-figure", str(it.ref));
      if (it.to_ref && !to) body.appendChild(el("span", "missing", t("missingFigure", { id: str(it.to_ref) })));
    } else {
      v.className += " missing";
      v.textContent = t("missingFigure", { id: str(it.ref) });
    }
    body.insertBefore(v, body.firstChild);
    if (it.caption) { var c = el("div", "num-caption"); c.appendChild(richText(it.caption, ctx)); body.appendChild(c); }
    if (itemEstimate(it)) body.appendChild(estimateBadge());
    tile.appendChild(body);
    return tile;
  }

  // Slides: the hero number, label above, unit smaller.
  function heroNumber(it, ctx) {
    var box = el("div", "num-hero");
    if (it.caption) { var c = el("div", "num-label"); c.appendChild(richText(it.caption, ctx)); box.appendChild(c); }
    box.appendChild(itemValue(it, ctx, "num-value", true));
    if (itemEstimate(it)) box.appendChild(estimateBadge());
    return box;
  }

  // Slides: a metric tile with an optional icon.
  function metricTile(it, ctx) {
    var box = el("div", "tile" + (it.highlight === true ? " is-hl" : ""));
    box.appendChild(itemValue(it, ctx, "tile-value", true));
    if (it.caption) { var c = el("div", "tile-caption"); c.appendChild(richText(it.caption, ctx)); box.appendChild(c); }
    if (itemEstimate(it)) box.appendChild(estimateBadge());
    return box;
  }

  // figures form "all" on a slide (UI round 7): every item is required, so the items are one gate of equal
  // conditions joined by "và"; the slide's one estimate badge sits in its kicker row as on every slide.
  function allConditions(items, ctx) {
    var gate = el("div", "nums nums-all");
    var row = el("div", "nums-all-row");
    items.forEach(function (it, i) {
      if (i) row.appendChild(el("span", "nums-and", t("condAnd")));
      var cond = el("div", "nums-cond");
      if (it.caption) { var c = el("div", "nums-cond-caption"); c.appendChild(richText(it.caption, ctx)); cond.appendChild(c); }
      cond.appendChild(itemValue(it, ctx, "nums-cond-value", true));
      if (itemEstimate(it)) cond.appendChild(estimateBadge());
      row.appendChild(cond);
    });
    gate.appendChild(row);
    return gate;
  }
  register("figures", function (b, ctx) {
    // A key-figure strip leaves out a figure the slide's body already shows, by figure id (FR-012).
    var skip = arr(ctx.skipRefs);
    var items = figItems(b).filter(function (it) { return skip.indexOf(str(it.ref)) < 0; });
    if (ctx.role === "doc") {
      var row = el("div", "nums nums-row");
      items.forEach(function (it) { row.appendChild(numTile(it, ctx, "sub")); });
      return row;
    }
    if (b.form === "all" && items.length > 1) return allConditions(items, ctx);
    var box = el("div", "nums");
    var rest = items;
    if (ctx.role === "hero" && items.length) {
      box.appendChild(heroNumber(items[0], ctx));
      rest = items.slice(1);
    }
    if (rest.length) {
      var tiles = el("div", "tiles");
      rest.forEach(function (it) { tiles.appendChild(metricTile(it, ctx)); });
      box.appendChild(tiles);
    }
    return box;
  });
