  // vibebiz part: list

  // Spec 009 list: one row grammar for the board. A blocking item (`blocking: true`) comes first, in a full-width
  // soft box with "blocking" and its answerer on the right; an item marked `blocking: false` is grey; an item
  // with no text shows the gap form. No icon and no leading number.
  function listRows(b, ctx) {
    var items = arr(b.items).map(function (it) { return isObj(it) ? it : { text: it }; });
    items = items.filter(function (o) { return o.blocking === true; }).concat(items.filter(function (o) { return o.blocking !== true; }));
    var ul = el(b.ordered ? "ol" : "ul", "vb-list-items");
    items.forEach(function (o) {
      var li = el("li", "vb-list-item" + (o.blocking === true ? " is-blocking" : (o.blocking === false ? " is-later" : "")));
      var main = el("div", "vb-list-main");
      var tx = el("div", "vb-list-text");
      if (o.text !== undefined && o.text !== null && str(o.text) !== "") tx.appendChild(richText(o.text, ctx)); else tx.appendChild(gapBadge());
      main.appendChild(tx);
      if (o.id) main.appendChild(el("div", "vb-list-id", str(o.id)));
      li.appendChild(main);
      if (o.blocking === true) {
        var side = el("div", "vb-list-side");
        side.appendChild(el("div", "vb-list-flag", t("blockingShort")));
        if (o.owner) side.appendChild(el("div", "vb-list-owner", t("owner") + ": " + str(o.owner)));
        else side.appendChild(gapBadge());
        li.appendChild(side);
      }
      ul.appendChild(li);
    });
    return ul;
  }

  // Lists in the appendix: the title, then the rows.
  function listCards(b, ctx) {
    var box = el("div", "cards vb-list");
    box.appendChild(el("div", "block-label", str(b.title) || t("assumptionsTitle")));
    box.appendChild(listRows(b, ctx));
    return box;
  }

  // Short phrases beside a chart: plain labels in one row, no pill.
  function chips(b, ctx) {
    var ul = el("ul", "vb-list-chips");
    arr(b.items).forEach(function (it) {
      var o = isObj(it) ? it : { text: it };
      var li = el("li", "vb-list-chip");
      if (o.text !== undefined && o.text !== null && str(o.text) !== "") li.appendChild(richText(o.text, ctx)); else li.appendChild(gapBadge());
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
    if (ctx.role !== "doc") node = listRows(b, ctx);
    else if (items.length && items.every(function (it) { return isObj(it) && it.id; })) {
      var rows = items.map(function (it) { return [str(it.id), str(it.text)]; });
      node = table([t("colId"), t("colText")], rows, ctx);
      var cells = node.querySelectorAll("tbody tr td:first-child");
      for (var i = 0; i < cells.length; i++) cells[i].className = "item-id";
    } else {
      node = el(b.ordered ? "ol" : "ul", "list");
      items.forEach(function (it) {
        var li = el("li");
        var span = el("span");
        if (isObj(it)) {
          if (it.id) span.appendChild(el("span", "item-id", str(it.id)));
          span.appendChild(richText(it.text, ctx));
        } else {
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
