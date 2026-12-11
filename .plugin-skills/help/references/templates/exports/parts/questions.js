  // vibebiz part: questions

  // Board question register (spec 009 v3): one lane per answerer, lanes holding a blocking question first.
  // Each lane names its answerer (or the gap form), its count and the answer-by line: the earliest `due` of its
  // questions, or the gap form when none has one while another lane has one; with no `due` in the block the
  // line is left out, as before the field existed (spec 009 SC-004). Each question carries a plain "blocking"
  // or "not blocking" label. Many questions or answerers read as a compact register, one row per question.
  var Q_LANES_MAX = 3;
  var Q_ITEMS_MAX = 4;
  function qDue(q) { return /^\d{4}-\d{2}-\d{2}$/.test(str(q.due)) ? str(q.due) : ""; }

  function questionLanes(b, ctx) {
    var items = arr(b.items).filter(isObj);
    var lanes = [];
    var byOwner = {};
    items.forEach(function (q) {
      var key = str(q.owner) ? "o:" + str(q.owner) : "gap";
      if (!hasOwn.call(byOwner, key)) { byOwner[key] = { owner: str(q.owner), items: [] }; lanes.push(byOwner[key]); }
      byOwner[key].items.push(q);
    });
    lanes.forEach(function (l) {
      l.blocking = l.items.some(function (q) { return q.blocking === true; });
      l.items = l.items.filter(function (q) { return q.blocking === true; }).concat(l.items.filter(function (q) { return q.blocking !== true; }));
    });
    lanes = lanes.filter(function (l) { return l.blocking; }).concat(lanes.filter(function (l) { return !l.blocking; }));
    var anyDue = items.some(function (q) { return !!qDue(q); });
    var compact = lanes.length > Q_LANES_MAX || items.length > Q_ITEMS_MAX;
    var box = el("div", "vb-q" + (compact ? " is-compact" : ""));
    if (ctx.role === "cards") box.appendChild(el("div", "block-label", str(b.title) || t("openQuestions")));
    var list = el("ul", "vb-q-lanes");
    lanes.forEach(function (l) {
      var lane = el("li", "vb-q-lane" + (l.blocking ? " is-blocking" : ""));
      var who = el("div", "vb-q-who");
      var owner = el("div", "vb-q-owner");
      if (l.owner) owner.appendChild(document.createTextNode(l.owner)); else owner.appendChild(gapBadge(t("owner").toLowerCase()));
      who.appendChild(owner);
      var line = el("div", "vb-q-line");
      line.appendChild(el("span", "vb-q-count", t("qCount", { n: l.items.length })));
      var dates = l.items.map(qDue).filter(Boolean).sort();
      if (anyDue) {
        var due = el("span", "vb-q-due");
        if (dates.length) due.appendChild(document.createTextNode(t("answerByDate", { date: formatDate(dates[0]) })));
        else due.appendChild(gapBadge(t("answerBy")));
        line.appendChild(due);
      }
      who.appendChild(line);
      lane.appendChild(who);
      var qs = el("ul", "vb-q-items");
      l.items.forEach(function (q) {
        var li = el("li", "vb-q-item" + (q.blocking === true ? " is-blocking" : ""));
        var tx = el("div", "vb-q-text");
        if (str(q.text)) tx.appendChild(richText(q.text, ctx)); else tx.appendChild(gapBadge());
        li.appendChild(tx);
        var meta = el("div", "vb-q-meta");
        if (q.id) meta.appendChild(el("span", "vb-q-id", str(q.id)));
        meta.appendChild(el("span", "vb-q-flag", t(q.blocking === true ? "blockingShort" : "nonBlockingShort")));
        li.appendChild(meta);
        qs.appendChild(li);
      });
      lane.appendChild(qs);
      list.appendChild(lane);
    });
    box.appendChild(list);
    return box;
  }
  register("questions", function (b, ctx) {
    if (ctx.role !== "doc") return questionLanes(b, ctx);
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
