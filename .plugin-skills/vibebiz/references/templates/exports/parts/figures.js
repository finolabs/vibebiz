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
  register("figures", function (b, ctx) {
    // A key-figure strip leaves out a figure the slide's body already shows, by figure id (FR-012).
    var skip = arr(ctx.skipRefs);
    var items = figItems(b).filter(function (it) { return skip.indexOf(str(it.ref)) < 0; });
    var row = el("div", "nums nums-row");
    items.forEach(function (it) { row.appendChild(numTile(it, ctx, "sub")); });
    return row;
  });
