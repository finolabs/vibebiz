  // vibebiz part: questions

  function qDue(q) { return /^\d{4}-\d{2}-\d{2}$/.test(str(q.due)) ? str(q.due) : ""; }
  register("questions", function (b, ctx) {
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
        var meta = [];
        if (q.owner) meta.push(t("owner") + ": " + str(q.owner));
        if (qDue(q)) meta.push(t("answerByDate", { date: formatDate(qDue(q)) }));
        if (meta.length) li.appendChild(el("span", "q-owner", " (" + meta.join("; ") + ")"));
        ul.appendChild(li);
      });
      box.appendChild(ul);
    });
    return box;
  });
