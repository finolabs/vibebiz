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

  // Board v4 (part 1 mock flow-stage-gate): one rail across the block; each stage a rounded bar as long as its
  // weeks (equal when a span names no weeks), its name, span, value and summary above it. A gate is an ink
  // diamond on the boundary after its stage, with a lead down to its block: name, the condition to go on, the
  // threshold (hatched when estimated) and the stop rule in ink, since a rule is not yet a breach. Columns start
  // on 64 px majors; on a phone the stages stack.
  function sgWeeks(span) {
    var m = /(\d+)\s*[–—-]\s*(\d+)/.exec(str(span));
    return m && +m[2] >= +m[1] ? +m[2] - +m[1] + 1 : null;
  }
  function sgValue(ctx, id, figs) {
    var f = useFig(ctx, id), p = el("p", "vb-sg-val");
    figs.push(f);
    if (!f) { p.appendChild(el("span", "missing", t("missingFigure", { id: id }))); return p; }
    var parts = isNum(f) ? figParts(f, true) : null;
    var v = el("span", "fig-inline");
    v.setAttribute("data-figure", id);
    if (parts && parts.rest && parts.rest !== "%") {
      v.appendChild(document.createTextNode(parts.num));
      v.appendChild(el("small", null, " " + parts.rest));
    } else v.textContent = figText(f, true);
    p.appendChild(v);
    if (isEstimate(f)) p.appendChild(estimateBadge());
    return p;
  }
  function flowStageGateBoard(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vc-fig vb-flow-wrap vb-sg-wrap");
    var figs = [];
    stages.forEach(function (st) {
      if (st.ref) figs.push(figOf(str(st.ref)));
      if (isObj(st.gate) && st.gate.threshold_ref) figs.push(figOf(str(st.gate.threshold_ref)));
    });
    vcHead(fig, b, null, figs.filter(Boolean));
    figs = [];
    var n = stages.length;
    var wk = stages.map(function (st) { return sgWeeks(st.span); });
    var weights = wk.every(function (w) { return w; }) ? wk : stages.map(function () { return 1; });
    var grid = el("div", "vb-flow-stagegate");
    grid.style.setProperty("grid-template-columns", weights.map(function (w) { return "minmax(0, " + w + "fr)"; }).join(" "));
    var anyHl = stages.some(function (st) { return st.highlight === true; });
    var place = function (node, row, col) { node.style.setProperty("grid-row", String(row)); node.style.setProperty("grid-column", String(col)); return node; };
    stages.forEach(function (st, i) {
      var hl = anyHl && st.highlight === true;
      var head = place(el("div", "vb-sg-stage" + (hl ? " is-hl" : "")), 1, i + 1);
      head.appendChild(el("p", "vb-sg-label", str(st.label)));
      if (st.span) head.appendChild(el("p", "vb-sg-span", str(st.span)));
      if (st.ref) head.appendChild(sgValue(ctx, str(st.ref), figs));
      if (st.gap) head.appendChild(w1GapMark(st.gap, ctx));
      if (st.summary) { var sm = el("p", "vb-sg-sum"); sm.appendChild(richText(st.summary, ctx)); head.appendChild(sm); }
      grid.appendChild(head);
      var g = isObj(st.gate) ? st.gate : null;
      var prevGate = i > 0 && isObj(stages[i - 1].gate);
      var bar = place(el("div", "vb-sg-bar" + (hl ? " is-hl" : "") + (g ? " has-gate" : (i === n - 1 ? " is-end" : "")) + (prevGate ? " after-gate" : "")), 2, i + 1);
      bar.setAttribute("aria-hidden", "true");
      if (g) bar.appendChild(el("i", "vb-gate-diamond"));
      grid.appendChild(bar);
      if (!g) return;
      var gate = place(el("div", "vb-sg-gate" + (i === n - 1 ? " is-end" : "")), 3, Math.min(i + 2, n));
      gate.appendChild(el("p", "vb-gate-label", str(g.label || w1t("Cổng", "Gate"))));
      var cond = el("p", "vb-gate-cond");
      cond.appendChild(document.createTextNode(w1t("Đi tiếp khi: ", "Go on when: ")));
      if (g.condition) cond.appendChild(richText(g.condition, ctx)); else cond.appendChild(gapBadge());
      gate.appendChild(cond);
      var dl = el("dl", "vb-gate-dl");
      var th = el("div", "vb-gate-th");
      th.appendChild(el("dt", null, w1t("Ngưỡng đi tiếp", "Threshold to go on")));
      var thd = el("dd");
      if (g.threshold_ref) {
        var res = w1ValSpan(ctx, str(g.threshold_ref), true);
        figs.push(res.f);
        thd.appendChild(res.node);
      } else thd.appendChild(gapBadge());
      th.appendChild(thd);
      dl.appendChild(th);
      var kill = el("div", "vb-gate-kill");
      kill.appendChild(el("dt", null, w1t("Điều kiện dừng", "Stop rule")));
      var kd = el("dd");
      if (g.kill_rule) kd.appendChild(richText(g.kill_rule, ctx)); else kd.appendChild(gapBadge());
      kill.appendChild(kd);
      dl.appendChild(kill);
      gate.appendChild(dl);
      grid.appendChild(gate);
    });
    fig.appendChild(grid);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("flow/stage-gate", function (b, ctx) {
    return ctx.role === "doc" ? flowStageGateDoc(b, ctx) : flowStageGateBoard(b, ctx);
  });
