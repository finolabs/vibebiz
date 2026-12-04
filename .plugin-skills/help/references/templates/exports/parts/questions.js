  // vibebiz part: questions

  function questionCards(b, ctx) {
    var box = el("div", "cards");
    box.appendChild(el("div", "block-label", str(b.title) || t("openQuestions")));
    var items = arr(b.items).filter(isObj);
    items.filter(function (q) { return q.blocking === true; }).concat(items.filter(function (q) { return q.blocking !== true; })).forEach(function (q) {
      var card = el("div", "card is-q" + (q.blocking === true ? " is-blocking" : ""));
      var head = el("div", "card-head");
      head.appendChild(el("span", "card-id", str(q.id)));
      if (q.blocking === true) head.appendChild(el("span", "pill-block", t("blockingShort")));
      card.appendChild(head);
      var tx = el("div", "card-text");
      tx.appendChild(richText(q.text, ctx));
      card.appendChild(tx);
      var owner = el("div", "card-owner");
      owner.appendChild(icon("people"));
      if (q.owner) owner.appendChild(el("span", null, t("owner") + ": " + str(q.owner)));
      else owner.appendChild(gapBadge());
      card.appendChild(owner);
      box.appendChild(card);
    });
    return box;
  }
  register("questions", function (b, ctx) {
    if (ctx.role === "cards") return questionCards(b, ctx);
    var box = el("div", "questions");
    [[true, "blocking"], [false, "nonBlocking"]].forEach(function (group) {
      var items = arr(b.items).filter(function (q) { return isObj(q) && (q.blocking === true) === group[0]; });
      box.appendChild(el("h3", "q-group" + (group[0] ? " blocking" : ""), t(group[1])));
      if (!items.length) { box.appendChild(el("p", "muted", t("noneBlocking"))); return; }
      var ul = el("ul", "list");
      items.forEach(function (q) {
        var li = el("li");
        if (q.id) li.appendChild(el("span", "item-id", str(q.id)));
        li.appendChild(richText(q.text, ctx));
        if (q.owner) li.appendChild(el("span", "q-owner", " (" + t("owner") + ": " + str(q.owner) + ")"));
        ul.appendChild(li);
      });
      box.appendChild(ul);
    });
    return box;
  });
