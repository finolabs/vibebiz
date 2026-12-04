  // vibebiz part: flow-chevron

  // ---- 3. Flow block (chevron, stage-gate, funnel) ----

  function flowStatusLabel(st) {
    if (st === "done") return w1t("Hoàn tất", "Done");
    if (st === "active") return w1t("Đang làm", "Active");
    if (st === "next") return w1t("Tiếp theo", "Next");
    return "";
  }

  function flowChevronDoc(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-flow-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    [w1t("Giai đoạn", "Stage"), w1t("Trạng thái", "Status"), w1t("Chỉ số", "Metric"), w1t("Tóm tắt", "Summary")].forEach(function (c) {
      hr.appendChild(el("th", null, c));
    });
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    stages.forEach(function (st, idx) {
      var tr = el("tr");
      if (st.highlight === true) tr.className = "is-hl";
      var tdLab = el("td");
      tdLab.appendChild(el("span", "item-id", String(idx + 1) + "."));
      tdLab.appendChild(richText(st.label, ctx));
      if (st.gap) { tdLab.appendChild(document.createTextNode(" ")); tdLab.appendChild(w1GapMark(st.gap, ctx)); }
      tr.appendChild(tdLab);
      tr.appendChild(el("td", null, flowStatusLabel(str(st.status)) || "—"));
      var tdVal = el("td", "num-cell");
      if (st.ref) {
        var res = w1ValSpan(ctx, str(st.ref), false);
        figs.push(res.f);
        tdVal.appendChild(res.node);
      } else {
        tdVal.textContent = "—";
      }
      tr.appendChild(tdVal);
      var tdSum = el("td");
      if (st.summary) tdSum.appendChild(richText(st.summary, ctx)); else tdSum.textContent = "—";
      tr.appendChild(tdSum);
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function flowChevronBoard(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-flow-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var row = el("ol", "vb-flow-chevron");
    stages.forEach(function (st, idx) {
      if (idx) {
        var sep = el("li", "vb-chevron-sep");
        sep.setAttribute("aria-hidden", "true");
        sep.appendChild(icon("arrow"));
        row.appendChild(sep);
      }
      var statusCls = w1ToneClass(st.status, ["done", "active", "next"], "next");
      var card = el("li", "vb-chevron-step is-" + statusCls + (st.highlight === true ? " is-hl" : ""));
      var head = el("div", "vb-chevron-head");
      head.appendChild(el("span", "vb-chevron-num", String(idx + 1)));
      if (st.status) head.appendChild(el("span", "vb-chevron-status is-" + statusCls, flowStatusLabel(statusCls)));
      card.appendChild(head);
      var lab = el("div", "vb-chevron-label");
      lab.appendChild(richText(st.label, ctx));
      card.appendChild(lab);
      if (st.ref) {
        var valWrap = el("div", "vb-chevron-val");
        var res = w1ValSpan(ctx, str(st.ref), true);
        figs.push(res.f);
        valWrap.appendChild(res.node);
        card.appendChild(valWrap);
      }
      if (st.summary) {
        var sum = el("div", "vb-chevron-sum");
        sum.appendChild(richText(st.summary, ctx));
        card.appendChild(sum);
      }
      if (st.gap) card.appendChild(w1GapMark(st.gap, ctx));
      row.appendChild(card);
    });
    fig.appendChild(row);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("flow/chevron", function (b, ctx) {
    return ctx.role === "doc" ? flowChevronDoc(b, ctx) : flowChevronBoard(b, ctx);
  });
