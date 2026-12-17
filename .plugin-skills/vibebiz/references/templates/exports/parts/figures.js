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

  // Slides: a secondary figure, value then caption; an estimate's label follows the value so it is hatched.
  function metricTile(it, ctx) {
    var box = el("div", "tile" + (it.highlight === true ? " is-hl" : ""));
    box.appendChild(itemValue(it, ctx, "tile-value", true));
    if (itemEstimate(it)) box.appendChild(estimateBadge());
    if (it.caption) { var c = el("div", "tile-caption"); c.appendChild(richText(it.caption, ctx)); box.appendChild(c); }
    return box;
  }

  // A highlighted from→to pair in one unit, both numbers at zero or more: the before/after form can draw it.
  function baPair(it) {
    if (it.highlight !== true || !it.to_ref) return null;
    var a = figOf(str(it.ref)), b = figOf(str(it.to_ref));
    if (!isNum(a) || !isNum(b) || str(a.unit) !== str(b.unit) || a.value < 0 || b.value < 0 || Math.max(a.value, b.value) <= 0) return null;
    return [a, b];
  }

  // Before/after (Storytelling with Data; a bullet graph's gap to target with no scale drawn): two columns on
  // one baseline, each as tall as its value against the larger, so the larger fills the slot. A measured
  // figure is a solid ink column; any other is a soft accent column with a dashed outline. Value above, kind
  // and period below, all from data; an estimate keeps its label for the hatched underline.
  function beforeAfter(it, pair, ctx) {
    var box = el("div", "fig-ba");
    if (it.caption) { var c = el("div", "fig-ba-cap"); c.appendChild(richText(it.caption, ctx)); box.appendChild(c); }
    var plot = el("div", "fig-ba-plot");
    var keys = el("div", "fig-ba-keys");
    var max = Math.max(pair[0].value, pair[1].value);
    [str(it.ref), str(it.to_ref)].forEach(function (id, i) {
      var f = pair[i];
      var col = el("div", "fig-ba-col" + (f.label === "measured" ? " is-measured" : " is-assumed"));
      var v = el("div", "fig-ba-value");
      v.appendChild(figNode(ctx, id, "fig-ba-num", true));
      if (isEstimate(f)) v.appendChild(estimateBadge());
      col.appendChild(v);
      var bar = el("div", "fig-ba-bar");
      bar.setAttribute("aria-hidden", "true");
      bar.setAttribute("style", "--ba-v: " + String(Math.round(f.value / max * 1000) / 1000));
      col.appendChild(bar);
      plot.appendChild(col);
      var k = el("div", "fig-ba-key");
      k.appendChild(kindText(f));
      if (str(f.period)) k.appendChild(el("span", "fig-ba-period", str(f.period)));
      keys.appendChild(k);
    });
    box.appendChild(plot);
    box.appendChild(keys);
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
    // Only the hero slot has the room for the before/after columns; elsewhere the pair stays a tile.
    var baAt = -1;
    if (ctx.role === "hero") for (var i = 0; i < items.length && baAt < 0; i++) if (baPair(items[i])) baAt = i;
    var main = box;
    if (baAt >= 0) { box.className += " has-ba"; main = el("div", "nums-main"); box.appendChild(main); }
    if (ctx.role === "hero" && items.length && baAt !== 0) {
      main.appendChild(heroNumber(items[0], ctx));
      rest = items.slice(1);
    }
    var ba = baAt >= 0 ? items[baAt] : null;
    rest = rest.filter(function (it) { return it !== ba; });
    if (rest.length) {
      var tiles = el("div", "tiles");
      rest.forEach(function (it) { tiles.appendChild(metricTile(it, ctx)); });
      main.appendChild(tiles);
    }
    if (ba) box.appendChild(beforeAfter(ba, baPair(ba), ctx));
    if (main !== box && !main.childNodes.length) box.removeChild(main);
    return box;
  });
