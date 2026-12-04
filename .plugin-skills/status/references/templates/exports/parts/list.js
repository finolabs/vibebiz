  // vibebiz part: list

  // Lists as cards (appendix assumptions).
  function listCards(b, ctx) {
    var box = el("div", "cards");
    box.appendChild(el("div", "block-label", str(b.title) || t("assumptionsTitle")));
    arr(b.items).forEach(function (it) {
      var o = isObj(it) ? it : { text: it };
      var card = el("div", "card");
      if (o.id || o.icon) {
        var head = el("div", "card-head");
        if (o.id) head.appendChild(el("span", "card-id", str(o.id)));
        if (o.icon) head.appendChild(icon(str(o.icon)));
        card.appendChild(head);
      }
      var tx = el("div", "card-text");
      tx.appendChild(richText(o.text, ctx));
      card.appendChild(tx);
      box.appendChild(card);
    });
    return box;
  }

  function chips(b, ctx) {
    var ul = el("ul", "chips");
    arr(b.items).forEach(function (it) {
      var o = isObj(it) ? it : { text: it };
      var li = el("li", "chip");
      if (o.icon) li.appendChild(icon(str(o.icon)));
      var span = el("span");
      span.appendChild(richText(o.text, ctx));
      li.appendChild(span);
      ul.appendChild(li);
    });
    return ul;
  }
  register("list", function (b, ctx) {
    var items = arr(b.items);
    if (ctx.role === "cards") return listCards(b, ctx);
    if (b.form === "chips" && ctx.role !== "doc") return chips(b, ctx);
    // In the tech document a list of numbered items (FR-001, SC-001...) reads best as a table.
    var node;
    if (ctx.role === "doc" && items.length && items.every(function (it) { return isObj(it) && it.id; })) {
      var rows = items.map(function (it) { return [str(it.id), str(it.text)]; });
      node = table([t("colId"), t("colText")], rows, ctx);
      var cells = node.querySelectorAll("tbody tr td:first-child");
      for (var i = 0; i < cells.length; i++) cells[i].className = "item-id";
    } else {
      var withIcons = items.some(function (it) { return isObj(it) && it.icon; });
      node = el(b.ordered ? "ol" : "ul", "list" + (withIcons ? " list-ico" : ""));
      items.forEach(function (it) {
        var li = el("li");
        var span = el("span");
        if (isObj(it)) {
          if (withIcons) li.appendChild(icon(str(it.icon)));
          if (it.id) span.appendChild(el("span", "item-id", str(it.id)));
          span.appendChild(richText(it.text, ctx));
        } else {
          if (withIcons) li.appendChild(icon("dot"));
          span.appendChild(richText(it, ctx));
        }
        li.appendChild(span);
        node.appendChild(li);
      });
    }
    if (!b.title) return node;
    var wrap = el("div", "list-block");
    wrap.appendChild(el("div", "block-title", str(b.title)));
    wrap.appendChild(node);
    return wrap;
  });
