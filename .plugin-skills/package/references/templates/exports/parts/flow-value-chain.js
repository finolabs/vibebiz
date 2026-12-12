  // vibebiz part: flow-value-chain

  function flowValueChainDoc(b, ctx) {
    var support = arr(b.support).filter(isObj);
    var primary = arr(b.primary).filter(isObj);
    if (!support.length && !primary.length) return fallbackBlock(b, ctx);

    var box = el("div", "vb-flow-doc vb-vc-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    [
      w3t("Nhóm hoạt động", "Activity group"),
      w3t("Hoạt động", "Activity"),
      w3t("Chỉ số", "Metric"),
      w3t("Ghi chú", "Note")
    ].forEach(function (c) { hr.appendChild(el("th", null, c)); });
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    function appendGroup(groupLabel, list) {
      list.forEach(function (it, idx) {
        var tr = el("tr", ((it.highlight === true ? "is-hl " : "") + (idx > 0 ? "is-cont" : "")).trim() || null);
        // Later rows name their group again on a wide table; on a phone they continue the group's record.
        tr.appendChild(el("td", idx > 0 ? "muted" : null, idx === 0 ? groupLabel : "↳ " + groupLabel));
        var tdLab = el("td");
        tdLab.appendChild(el("strong", null, str(it.label)));
        tr.appendChild(tdLab);
        var tdRef = el("td", "num-cell");
        if (it.ref) {
          var r = w3ValSpan(ctx, str(it.ref), false);
          figs.push(r.f);
          if (str(it.measure)) tdRef.appendChild(document.createTextNode(str(it.measure) + ": "));
          tdRef.appendChild(r.node);
        } else {
          tdRef.textContent = "—";
        }
        tr.appendChild(tdRef);
        var tdNote = el("td");
        if (it.note) tdNote.appendChild(richText(it.note, ctx)); else tdNote.textContent = "—";
        tr.appendChild(tdNote);
        tbody.appendChild(tr);
      });
    }

    appendGroup(w3t("Hoạt động hỗ trợ", "Support activities"), support);
    appendGroup(w3t("Hoạt động chính", "Primary activities"), primary);
    if (isObj(b.margin) && (b.margin.label || b.margin.ref)) {
      appendGroup(w3t("Biên giá trị", "Margin"), [b.margin]);
    }

    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  // Board v4 (part 1 mock flow-value-chain): Porter's shape. The support activities are bands across the top,
  // the primary activities columns beneath, the margin an arrow on the right as tall as both; neutral fills,
  // the marked items on the soft accent. Group names sit quiet in a left gutter. In a column: the measure's name
  // over its value, then the activity's name and its note at the foot; no step numbers.
  function flowValueChainBoard(b, ctx) {
    var support = arr(b.support).filter(isObj);
    var primary = arr(b.primary).filter(isObj);
    if (!support.length && !primary.length) return fallbackBlock(b, ctx);
    var hasMargin = isObj(b.margin) && (b.margin.label || b.margin.ref);
    var fig = el("figure", "vc-fig vb-flow-wrap vb-vc-wrap");
    var ids = primary.map(function (p) { return p.ref; }).concat(hasMargin ? [b.margin.ref] : []).filter(Boolean);
    vcHead(fig, b, null, ids.map(function (id) { return figOf(str(id)); }).filter(Boolean));
    var figs = [], P = Math.max(1, primary.length), S = support.length;
    var grid = el("div", "vb-value-chain" + (hasMargin ? " has-margin" : ""));
    grid.style.setProperty("--p", String(P));
    var at = function (node, row, col) { node.style.setProperty("grid-area", row); if (col) node.style.setProperty("grid-column", col); return node; };
    if (S) grid.appendChild(at(el("p", "vb-vc-group", w3t("Hỗ trợ", "Support")), "1 / 1 / 2 / 2"));
    support.forEach(function (s, i) {
      var row = at(el("div", "vb-vc-support-item" + (s.highlight === true ? " is-hl" : "")), String(i + 1), "2 / span " + P);
      var lab = el("p", "vb-vc-sup-label");
      lab.appendChild(richText(s.label, ctx));
      row.appendChild(lab);
      if (s.note) { var nt = el("p", "vb-vc-sup-note"); nt.appendChild(richText(s.note, ctx)); row.appendChild(nt); }
      grid.appendChild(row);
    });
    if (primary.length) grid.appendChild(at(el("p", "vb-vc-group", w3t("Chính", "Primary")), String(S + 1), "1"));
    primary.forEach(function (p, i) {
      var col = at(el("div", "vb-vc-primary-step" + (p.highlight === true ? " is-hl" : "")), String(S + 1), String(i + 2));
      if (p.ref) {
        if (str(p.measure)) col.appendChild(el("p", "vb-vc-step-measure", str(p.measure)));
        var v = el("p", "vb-vc-step-val"), r = w3ValSpan(ctx, str(p.ref), true);
        figs.push(r.f);
        v.appendChild(r.node);
        col.appendChild(v);
      }
      var lab = el("p", "vb-vc-step-label");
      lab.appendChild(richText(p.label, ctx));
      col.appendChild(lab);
      if (p.note) { var nt = el("p", "vb-vc-step-note"); nt.appendChild(richText(p.note, ctx)); col.appendChild(nt); }
      grid.appendChild(col);
    });
    if (hasMargin) {
      var margin = at(el("div", "vb-vc-margin"), "1 / " + (P + 2) + " / " + (S + 2) + " / " + (P + 3));
      margin.appendChild(el("p", "vb-vc-margin-label", str(b.margin.label || w3t("Biên giá trị", "Margin"))));
      if (b.margin.ref) {
        var mr = w3ValSpan(ctx, str(b.margin.ref), true);
        figs.push(mr.f);
        var mv = el("p", "vb-vc-margin-val");
        mv.appendChild(mr.node);
        margin.appendChild(mv);
      }
      grid.appendChild(margin);
    }
    fig.appendChild(grid);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("flow/value-chain", function (b, ctx) {
    return ctx.role === "doc" ? flowValueChainDoc(b, ctx) : flowValueChainBoard(b, ctx);
  });
