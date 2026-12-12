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

  // Board v4 (part 1 mock flow-chevron): a band of chevrons naming the stages (the active one, or the one the
  // data marks, in the accent), then under each its status, its value (unit once in the head), its summary and
  // any gap. No cards, numbers or arrows.
  function flowChevronBoard(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vc-fig vb-flow-wrap");
    var figs = [];
    stages.forEach(function (st) { if (st.ref) figs.push(useFig(ctx, str(st.ref))); });
    var unit = vcUnit(figs.filter(Boolean));
    vcHead(fig, b, unit, figs.filter(Boolean));
    var anyHl = stages.some(function (st) { return st.highlight === true; });
    var row = el("ol", "vb-flow-chevron");
    row.style.setProperty("--n", String(stages.length));
    stages.forEach(function (st) {
      var statusCls = w1ToneClass(st.status, ["done", "active", "next"], "next");
      var on = anyHl ? st.highlight === true : statusCls === "active";
      var li = el("li", "vb-chevron-step is-" + statusCls + (on ? " is-on" : ""));
      var shape = el("div", "vb-chevron-label");
      shape.appendChild(richText(st.label, ctx));
      li.appendChild(shape);
      li.appendChild(el("p", "vb-chevron-status", st.status ? flowStatusLabel(statusCls) : ""));
      if (st.ref) {
        var res = w1ValSpan(ctx, str(st.ref), true);
        var f = res.f;
        var v = el("p", "vb-chevron-val");
        if (f && unit !== null && isNum(f)) {
          v.appendChild(el("span", "fig-inline", vcNum(f, unit)));
          v.firstChild.setAttribute("data-figure", str(st.ref));
          if (isEstimate(f)) v.appendChild(estimateBadge());
        } else v.appendChild(res.node);
        li.appendChild(v);
      }
      if (st.gap) li.appendChild(w1GapMark(st.gap, ctx));
      if (st.summary) {
        var sum = el("p", "vb-chevron-sum");
        sum.appendChild(richText(st.summary, ctx));
        li.appendChild(sum);
      }
      row.appendChild(li);
    });
    fig.appendChild(row);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("flow/chevron", function (b, ctx) {
    return ctx.role === "doc" ? flowChevronDoc(b, ctx) : flowChevronBoard(b, ctx);
  });
