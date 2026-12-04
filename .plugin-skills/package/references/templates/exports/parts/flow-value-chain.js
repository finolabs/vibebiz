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

  function flowValueChainBoard(b, ctx) {
    var support = arr(b.support).filter(isObj);
    var primary = arr(b.primary).filter(isObj);
    if (!support.length && !primary.length) return fallbackBlock(b, ctx);

    var fig = el("figure", "vb-flow-wrap vb-vc-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var hasMargin = isObj(b.margin) && (b.margin.label || b.margin.ref);

    var shell = el("div", "vb-value-chain" + (hasMargin ? " has-margin" : ""));
    var main = el("div", "vb-vc-main");

    if (support.length) {
      var supBand = el("div", "vb-vc-support");
      supBand.appendChild(el("div", "vb-vc-band-title", w3t("Hoạt động hỗ trợ", "Support activities")));
      var supRows = el("div", "vb-vc-support-rows");
      support.forEach(function (s) {
        var row = el("div", "vb-vc-support-item" + (s.highlight === true ? " is-hl" : ""));
        var lab = el("span", "vb-vc-sup-label");
        lab.appendChild(richText(s.label, ctx));
        row.appendChild(lab);
        if (s.note) {
          var nt = el("span", "vb-vc-sup-note");
          nt.appendChild(richText(s.note, ctx));
          row.appendChild(nt);
        }
        supRows.appendChild(row);
      });
      supBand.appendChild(supRows);
      main.appendChild(supBand);
    }

    if (primary.length) {
      var priWrap = el("div", "vb-vc-primary-wrap");
      priWrap.appendChild(el("div", "vb-vc-band-title", w3t("Hoạt động chính", "Primary activities")));
      var priRow = el("ol", "vb-vc-primary");
      primary.forEach(function (p, idx) {
        var step = el("li", "vb-vc-primary-step" + (p.highlight === true ? " is-hl" : ""));
        var top = el("div", "vb-vc-step-top");
        top.appendChild(el("span", "vb-vc-step-num", String(idx + 1)));
        if (p.ref) {
          var valWrap = el("span", "vb-vc-step-val");
          // The measure's name sits beside its figure (UI round 7).
          if (str(p.measure)) valWrap.appendChild(el("span", "vb-vc-step-measure", str(p.measure)));
          var r = w3ValSpan(ctx, str(p.ref), true);
          figs.push(r.f);
          valWrap.appendChild(r.node);
          top.appendChild(valWrap);
        }
        step.appendChild(top);
        var lab = el("div", "vb-vc-step-label");
        lab.appendChild(richText(p.label, ctx));
        step.appendChild(lab);
        if (p.note) {
          var nt = el("div", "vb-vc-step-note");
          nt.appendChild(richText(p.note, ctx));
          step.appendChild(nt);
        }
        priRow.appendChild(step);
      });
      priWrap.appendChild(priRow);
      main.appendChild(priWrap);
    }

    shell.appendChild(main);

    if (hasMargin) {
      var margin = el("div", "vb-vc-margin");
      margin.appendChild(icon("arrow", "vb-vc-margin-ico"));
      margin.appendChild(el("div", "vb-vc-margin-label", str(b.margin.label || w3t("Biên giá trị", "Margin"))));
      if (b.margin.ref) {
        var mr = w3ValSpan(ctx, str(b.margin.ref), true);
        figs.push(mr.f);
        var mv = el("div", "vb-vc-margin-val");
        mv.appendChild(mr.node);
        margin.appendChild(mv);
      }
      shell.appendChild(margin);
    }

    fig.appendChild(shell);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("flow/value-chain", function (b, ctx) {
    return ctx.role === "doc" ? flowValueChainDoc(b, ctx) : flowValueChainBoard(b, ctx);
  });
