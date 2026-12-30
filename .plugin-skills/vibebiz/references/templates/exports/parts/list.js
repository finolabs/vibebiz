  // vibebiz part: list

  register("list", function (b, ctx) {
    var items = arr(b.items);
    // A list of numbered items (FR-001, SC-001...) reads best as a table.
    var node;
    if (items.length && items.every(function (it) { return isObj(it) && it.id; })) {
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
