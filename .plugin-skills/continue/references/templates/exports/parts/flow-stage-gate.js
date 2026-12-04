  // vibebiz part: flow-stage-gate

  function flowStageGateDoc(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-flow-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    [
      w1t("Giai đoạn", "Stage"),
      w1t("Thời lượng / Chỉ số", "Span / Metric"),
      w1t("Cổng duyệt", "Gate"),
      w1t("Điều kiện qua cổng", "Pass condition"),
      w1t("Điều kiện dừng", "Kill rule")
    ].forEach(function (c) { hr.appendChild(el("th", null, c)); });
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    stages.forEach(function (st, idx) {
      var tr = el("tr");
      var tdStage = el("td");
      tdStage.appendChild(el("strong", null, String(idx + 1) + ". " + str(st.label)));
      if (st.gap) { tdStage.appendChild(document.createTextNode(" ")); tdStage.appendChild(w1GapMark(st.gap, ctx)); }
      if (st.summary) {
        var sm = el("div", "muted");
        sm.appendChild(richText(st.summary, ctx));
        tdStage.appendChild(sm);
      }
      tr.appendChild(tdStage);

      var tdMetric = el("td", "num-cell");
      if (st.span) tdMetric.appendChild(el("div", null, str(st.span)));
      if (st.ref) {
        var res = w1ValSpan(ctx, str(st.ref), false);
        figs.push(res.f);
        tdMetric.appendChild(res.node);
      }
      if (!st.span && !st.ref) tdMetric.textContent = "—";
      tr.appendChild(tdMetric);

      var g = isObj(st.gate) ? st.gate : null;
      if (!g) {
        // No gate after this stage (as on the board): one plain note, not three dashes.
        var tdNone = el("td", "muted", w1t("Không có cổng sau giai đoạn này", "No gate after this stage"));
        tdNone.setAttribute("colspan", "3");
        tr.appendChild(tdNone);
        tbody.appendChild(tr);
        return;
      }
      tr.appendChild(el("td", null, str(g.label) || w1t("Cổng", "Gate")));
      var tdCond = el("td");
      if (g.condition) tdCond.appendChild(richText(g.condition, ctx));
      if (g.threshold_ref) {
        var thRes = w1ValSpan(ctx, str(g.threshold_ref), false);
        figs.push(thRes.f);
        if (g.condition) tdCond.appendChild(document.createTextNode(" ("));
        tdCond.appendChild(thRes.node);
        if (g.condition) tdCond.appendChild(document.createTextNode(")"));
      }
      if (!g.condition && !g.threshold_ref) tdCond.appendChild(gapBadge());
      tr.appendChild(tdCond);

      var tdKill = el("td");
      if (g.kill_rule) tdKill.appendChild(richText(g.kill_rule, ctx)); else tdKill.appendChild(gapBadge());
      tr.appendChild(tdKill);
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function flowStageGateBoard(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-flow-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var row = el("div", "vb-flow-stagegate");
    stages.forEach(function (st, idx) {
      var card = el("div", "vb-sg-stage");
      var top = el("div", "vb-sg-top");
      top.appendChild(el("span", "vb-chevron-num", String(idx + 1)));
      if (st.span) top.appendChild(el("span", "vb-sg-span", str(st.span)));
      card.appendChild(top);
      card.appendChild(el("div", "vb-sg-label", str(st.label)));
      if (st.gap) card.appendChild(w1GapMark(st.gap, ctx));
      if (st.ref) {
        var valWrap = el("div", "vb-sg-val");
        var res = w1ValSpan(ctx, str(st.ref), true);
        figs.push(res.f);
        valWrap.appendChild(res.node);
        card.appendChild(valWrap);
      }
      if (st.summary) {
        var sum = el("div", "vb-sg-sum");
        sum.appendChild(richText(st.summary, ctx));
        card.appendChild(sum);
      }
      row.appendChild(card);

      if (isObj(st.gate)) {
        var g = st.gate;
        var gateBox = el("div", "vb-sg-gate");
        var badge = el("div", "vb-gate-badge");
        badge.appendChild(el("span", "vb-gate-diamond", ""));
        badge.appendChild(el("span", "vb-gate-label", str(g.label || w1t("Cổng", "Gate"))));
        gateBox.appendChild(badge);
        if (g.condition) {
          var cond = el("div", "vb-gate-cond");
          cond.appendChild(el("strong", "vb-gate-go", w1t("Đi tiếp: ", "Go: ")));
          cond.appendChild(richText(g.condition, ctx));
          gateBox.appendChild(cond);
        }
        if (g.threshold_ref) {
          var thWrap = el("div", "vb-gate-th");
          var thRes = w1ValSpan(ctx, str(g.threshold_ref), true);
          figs.push(thRes.f);
          thWrap.appendChild(thRes.node);
          gateBox.appendChild(thWrap);
        }
        if (g.kill_rule) {
          var kill = el("div", "vb-gate-kill");
          kill.appendChild(icon("stop"));
          var ks = el("span");
          ks.appendChild(richText(g.kill_rule, ctx));
          kill.appendChild(ks);
          gateBox.appendChild(kill);
        }
        row.appendChild(gateBox);
      }
    });
    fig.appendChild(row);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("flow/stage-gate", function (b, ctx) {
    return ctx.role === "doc" ? flowStageGateDoc(b, ctx) : flowStageGateBoard(b, ctx);
  });
