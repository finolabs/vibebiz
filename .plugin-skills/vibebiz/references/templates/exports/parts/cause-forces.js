  // vibebiz part: cause-forces

  function forcesItemNode(it, ctx, figs, iconName) {
    var o = isObj(it) ? it : { text: it };
    var li = el("li", "vb-force-item" + (o.highlight === true ? " is-hl" : ""));
    var span = el("span", "vb-force-text");
    if (o.ref) {
      var res = w2ValSpan(ctx, str(o.ref), ctx.role !== "doc");
      figs.push(res.f);
      span.appendChild(res.node);
      if (o.text || o.label) span.appendChild(document.createTextNode("; "));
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
        td.appendChild(gapBadge());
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

  // Board v4 (part 1 mock cause-forces): the change on one line, then the four forces in their standard reading,
  // present above and new way below, left pushing to the new way, right holding the old; a dashed balance line
  // and two equal opposed arrows between them show direction, not strength. Surface on both sides; accent only
  // on marked items; a figure bold after its words; a gap item in its dashed ring.
  function forcesBoardItem(it, ctx, figs) {
    var o = isObj(it) ? it : { text: it }, li = el("li", o.highlight === true ? "is-hl" : null);
    var words = o.text || o.label;
    if (o.gap) { li.appendChild(el("span", "tag-gap", resolveTokens(words, ctx) || t("gap"))); if (words) li.appendChild(el("span", "sr-only", " " + t("gap"))); }
    else if (words) li.appendChild(richText(words, ctx));
    if (o.ref) {
      var r = w2ValSpan(ctx, str(o.ref), true);
      figs.push(r.f);
      if (words) li.appendChild(document.createTextNode(", "));
      var bd = el("b");
      bd.appendChild(r.node);
      li.appendChild(bd);
    }
    if (!o.ref && !words && !o.gap) li.appendChild(gapBadge());
    return li;
  }
  function causeForcesBoard(b, ctx) {
    var F = { push: arr(b.push), pull: arr(b.pull), anxiety: arr(b.anxiety), habit: arr(b.habit) };
    if (!F.push.length && !F.pull.length && !F.anxiety.length && !F.habit.length && !b.gap) return fallbackBlock(b, ctx);
    var fig = el("figure", "vc-fig vb-forces-wrap"), figs = [], hf = [];
    Object.keys(F).forEach(function (k) { F[k].forEach(function (it) { if (isObj(it) && it.ref && figOf(str(it.ref))) hf.push(figOf(str(it.ref))); }); });
    vcHead(fig, b, null, hf);
    var ch = el("p", "vb-forces-change", w2t("Thay đổi: ", "Change: "));
    var cs = el("b");
    if (str(b.change)) cs.appendChild(richText(b.change, ctx)); else cs.appendChild(gapBadge());
    ch.appendChild(cs);
    if (b.gap) { ch.appendChild(document.createTextNode(" ")); ch.appendChild(w2GapMark(b.gap, ctx)); }
    fig.appendChild(ch);
    var grid = el("div", "vb-forces-grid");
    grid.appendChild(el("p", "vb-forces-side", w2t("Đẩy sang cách mới", "Pushes to the new way")));
    grid.appendChild(el("p", "vb-forces-side is-r", w2t("Giữ cách cũ", "Holds the old way")));
    [["push", w2t("Bất cập hiện tại", "Push of the present")], ["habit", w2t("Thói quen hiện tại", "Habit of the present")],
     ["pull", w2t("Sức hút của cách mới", "Pull of the new way")], ["anxiety", w2t("Lo ngại về cách mới", "Anxiety about the new way")]].forEach(function (q, i) {
      var box = el("div", "vb-forces-q");
      box.appendChild(el("p", "vb-forces-qh", q[1]));
      var ul = el("ul");
      F[q[0]].forEach(function (it) { ul.appendChild(forcesBoardItem(it, ctx, figs)); });
      if (!F[q[0]].length) { var none = el("li"); none.appendChild(gapBadge()); ul.appendChild(none); }
      box.appendChild(ul);
      grid.appendChild(box);
      if (i % 2 === 0) {
        var mid = svgEl("svg", { viewBox: "0 0 128 32", "class": "vb-forces-mid", "aria-hidden": "true" });
        mid.appendChild(svgEl("path", { d: "M8 8H100M94 3l7 5-7 5", "class": "is-to" }));
        mid.appendChild(svgEl("path", { d: "M120 24H28M34 19l-7 5 7 5", "class": "is-back" }));
        grid.appendChild(mid);
      }
    });
    fig.appendChild(grid);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("cause/forces", function (b, ctx) {
    return ctx.role === "doc" ? causeForcesDoc(b, ctx) : causeForcesBoard(b, ctx);
  });
