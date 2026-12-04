  // vibebiz part: cause-forces

  function forcesItemNode(it, ctx, figs, iconName) {
    var o = isObj(it) ? it : { text: it };
    var li = el("li", "vb-force-item" + (o.highlight === true ? " is-hl" : ""));
    if (iconName) li.appendChild(icon(iconName, "vb-force-ico"));
    var span = el("span", "vb-force-text");
    if (o.ref) {
      var res = w2ValSpan(ctx, str(o.ref), ctx.role !== "doc");
      figs.push(res.f);
      span.appendChild(res.node);
      if (o.text || o.label) span.appendChild(document.createTextNode(" · "));
    }
    if (o.text || o.label) span.appendChild(richText(o.text || o.label, ctx));
    if (o.gap) {
      span.appendChild(document.createTextNode(" "));
      span.appendChild(w2GapMark(o.gap, ctx));
    }
    if (!o.ref && !o.text && !o.label && !o.gap) span.appendChild(gapBadge());
    li.appendChild(span);
    return li;
  }

  function causeForcesDoc(b, ctx) {
    var push = arr(b.push), pull = arr(b.pull), anxiety = arr(b.anxiety), habit = arr(b.habit);
    var box = el("div", "vb-forces-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];

    var ch = el("p", "vb-forces-change-doc");
    ch.appendChild(el("strong", null, w2t("Thay đổi mục tiêu: ", "Target change: ")));
    if (str(b.change)) ch.appendChild(richText(b.change, ctx));
    else ch.appendChild(gapBadge());
    if (b.gap) {
      ch.appendChild(document.createTextNode(" "));
      ch.appendChild(w2GapMark(b.gap, ctx));
    }
    box.appendChild(ch);

    function listCell(label, list) {
      var td = el("td");
      td.appendChild(el("div", "vb-forces-doc-sub", label));
      if (list.length) {
        var ul = el("ul", "list");
        list.forEach(function (it) { ul.appendChild(forcesItemNode(it, ctx, figs, null)); });
        td.appendChild(ul);
      } else {
        td.appendChild(b.gap ? gapBadge() : el("span", "muted", "—"));
      }
      return td;
    }

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, w2t("Lực đẩy (Thúc đẩy thay đổi)", "Driving forces (For change)")));
    hr.appendChild(el("th", null, w2t("Lực cản (Giữ nguyên hiện trạng)", "Restraining forces (Status quo)")));
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    var r1 = el("tr");
    r1.appendChild(listCell(w2t("Bất cập hiện tại (Push)", "Push of situation"), push));
    r1.appendChild(listCell(w2t("Lo ngại chuyển đổi (Anxiety)", "Anxiety of switching"), anxiety));
    tbody.appendChild(r1);

    var r2 = el("tr");
    r2.appendChild(listCell(w2t("Sức hút giải pháp mới (Pull)", "Pull of new solution"), pull));
    r2.appendChild(listCell(w2t("Thói quen hiện tại (Habit)", "Habit of present"), habit));
    tbody.appendChild(r2);

    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function causeForcesBoard(b, ctx) {
    var push = arr(b.push), pull = arr(b.pull), anxiety = arr(b.anxiety), habit = arr(b.habit);
    if (!push.length && !pull.length && !anxiety.length && !habit.length && !b.gap) {
      return fallbackBlock(b, ctx);
    }
    var fig = el("figure", "vb-forces-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];

    var changeBar = el("div", "vb-forces-change");
    changeBar.appendChild(el("span", "vb-forces-change-tag", w2t("Thay đổi", "Change")));
    var changeTxt = el("div", "vb-forces-change-text");
    if (str(b.change)) changeTxt.appendChild(richText(b.change, ctx));
    else changeTxt.appendChild(gapBadge());
    changeBar.appendChild(changeTxt);
    if (b.gap) changeBar.appendChild(w2GapMark(b.gap, ctx));
    fig.appendChild(changeBar);

    var grid = el("div", "vb-forces-grid");

    var drv = el("div", "vb-forces-col is-driving");
    drv.appendChild(el("div", "vb-forces-col-title", w2t("Lực đẩy thay đổi", "Driving forces")));
    if (push.length) {
      var pGrp = el("div", "vb-forces-sub");
      pGrp.appendChild(el("div", "vb-forces-sub-label", w2t("Bất cập hiện tại (Push)", "Push")));
      var pUl = el("ul", "vb-forces-list");
      push.forEach(function (it) { pUl.appendChild(forcesItemNode(it, ctx, figs, "plus")); });
      pGrp.appendChild(pUl);
      drv.appendChild(pGrp);
    }
    if (pull.length) {
      var lGrp = el("div", "vb-forces-sub");
      lGrp.appendChild(el("div", "vb-forces-sub-label", w2t("Sức hút mới (Pull)", "Pull")));
      var lUl = el("ul", "vb-forces-list");
      pull.forEach(function (it) { lUl.appendChild(forcesItemNode(it, ctx, figs, "arrow")); });
      lGrp.appendChild(lUl);
      drv.appendChild(lGrp);
    }
    if (!push.length && !pull.length) drv.appendChild(gapBadge());

    var vs = el("div", "vb-forces-vs");
    vs.setAttribute("aria-hidden", "true");
    vs.appendChild(el("span", "vb-forces-vs-badge", "⇄"));

    var res = el("div", "vb-forces-col is-restraining");
    res.appendChild(el("div", "vb-forces-col-title", w2t("Lực cản giữ hiện trạng", "Restraining forces")));
    if (anxiety.length) {
      var aGrp = el("div", "vb-forces-sub");
      aGrp.appendChild(el("div", "vb-forces-sub-label", w2t("Lo ngại (Anxiety)", "Anxiety")));
      var aUl = el("ul", "vb-forces-list");
      anxiety.forEach(function (it) { aUl.appendChild(forcesItemNode(it, ctx, figs, "alert")); });
      aGrp.appendChild(aUl);
      res.appendChild(aGrp);
    }
    if (habit.length) {
      var hGrp = el("div", "vb-forces-sub");
      hGrp.appendChild(el("div", "vb-forces-sub-label", w2t("Thói quen (Habit)", "Habit")));
      var hUl = el("ul", "vb-forces-list");
      habit.forEach(function (it) { hUl.appendChild(forcesItemNode(it, ctx, figs, "minus")); });
      hGrp.appendChild(hUl);
      res.appendChild(hGrp);
    }
    if (!anxiety.length && !habit.length) res.appendChild(gapBadge());

    grid.appendChild(drv);
    grid.appendChild(vs);
    grid.appendChild(res);
    fig.appendChild(grid);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("cause/forces", function (b, ctx) {
    return ctx.role === "doc" ? causeForcesDoc(b, ctx) : causeForcesBoard(b, ctx);
  });
