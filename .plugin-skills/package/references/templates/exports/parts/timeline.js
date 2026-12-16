  // vibebiz part: timeline

  function tlMark(kind) {
    var mark = svgEl("svg", { viewBox: "0 0 24 24", "aria-hidden": "true", focusable: "false", "class": "tl-mark" });
    if (kind === "decision") mark.appendChild(svgEl("path", { d: "M9.9 4.6Q12 2.5 14.1 4.6L19.4 9.9Q21.5 12 19.4 14.1L14.1 19.4Q12 21.5 9.9 19.4L4.6 14.1Q2.5 12 4.6 9.9Z", "class": "tl-diamond" }));
    else mark.appendChild(svgEl("circle", { cx: 12, cy: 12, r: 7.5, "class": "tl-dot" + (kind === "first" ? " is-first" : "") }));
    return mark;
  }

  // Timeline, plain: horizontal points (also the tech document form).
  function timelinePlain(b, ctx) {
    var fig = el("figure", "timeline-wrap");
    addNote(fig, blockTitle(b));
    var ol = el("ol", "tl");
    arr(b.items).forEach(function (it) {
      if (!isObj(it)) return;
      var dec = !!it.decision;
      var li = el("li", "tl-item" + (dec ? " is-decision" : ""));
      li.appendChild(tlMark(dec ? "decision" : "dot"));
      var when = el("div", "tl-when");
      if (it.when) when.appendChild(richText(it.when, ctx)); else when.appendChild(gapBadge());
      li.appendChild(when);
      if (it.what) { var w = el("div", "tl-what"); w.appendChild(richText(it.what, ctx)); li.appendChild(w); }
      if (dec) {
        var d = el("div", "tl-decision");
        var span = el("span");
        // One line per "\n" (UI round 7): each metric stays with its threshold, and an operator before a
        // figure never wraps away from it.
        str(it.decision).split("\n").forEach(function (part) {
          var line = el("span", "tl-dec-line");
          line.appendChild(richText(part.trim().replace(/([≥≤<>=]) (?=\{\{)/g, "$1 "), ctx));
          span.appendChild(line);
        });
        d.appendChild(span);
        li.appendChild(d);
      }
      ol.appendChild(li);
    });
    fig.appendChild(ol);
    if (b.source) addNote(fig, sourceNote(b.source, [], ctx));
    return fig;
  }

  // Timeline as vertical steps (a slide's side column).
  function timelineSteps(b, ctx) {
    var fig = el("figure", "steps-wrap");
    addNote(fig, blockTitle(b));
    var ol = el("ol", "steps");
    arr(b.items).filter(isObj).forEach(function (it, i) {
      var dec = !!it.decision;
      var li = el("li", "step" + (dec ? " is-decision" : ""));
      li.appendChild(tlMark(dec ? "decision" : (i === 0 ? "first" : "dot")));
      var when = el("div", "step-when");
      if (it.when) when.appendChild(richText(it.when, ctx)); else when.appendChild(gapBadge());
      li.appendChild(when);
      if (it.what) { var w = el("div", "step-what"); w.appendChild(richText(it.what, ctx)); li.appendChild(w); }
      if (dec) { var d = el("div", "tl-decision"); d.appendChild(richText(it.decision, ctx)); li.appendChild(d); }
      ol.appendChild(li);
    });
    fig.appendChild(ol);
    if (b.source) addNote(fig, sourceNote(b.source, [], ctx));
    return fig;
  }

  function position(v) { var n = Number(v); return v !== null && v !== "" && isFinite(n) ? Math.round(n) : null; }

  function ganttSpan(b, ctx) {
    var span = 0;
    if (b.span_ref) { var f = useFig(ctx, str(b.span_ref)); if (isNum(f)) span = Math.round(f.value); }
    if (!(span > 0)) {
      arr(b.lanes).forEach(function (ln) {
        if (isObj(ln)) arr(ln.bars).forEach(function (br) { if (isObj(br)) span = Math.max(span, position(br.to) || 0, position(br.from) || 0); });
      });
      arr(b.items).forEach(function (it) { if (isObj(it)) span = Math.max(span, position(it.at) || 0); });
    }
    return clamp(span || 1, 1, 60);
  }

  // Grid placement through custom properties, so the narrow layout can override it.
  function place(node, c1, c2, r1, r2) {
    node.style.setProperty("--c1", String(c1));
    node.style.setProperty("--c2", String(c2));
    node.style.setProperty("--r1", String(r1));
    node.style.setProperty("--r2", String(r2 || r1 + 1));
    return node;
  }

  function rangeLabel(axis, from, to) { return (axis ? axis + " " : "") + from + (to > from ? "–" + to : ""); }

  // Timeline as a standard Gantt chart (spec 009, timeline v4): a task-name column on the left, the period
  // scale on top with a thin rule per period, a bold line per group, one row per task with its bar from its
  // start period, each gap under its bar, and the decision points as milestone rows: a diamond at the period
  // with a dashed line up to the scale.
  function timelineGantt(b, ctx) {
    var fig = el("figure", "gantt-wrap");
    addNote(fig, blockTitle(b));
    var lanes = arr(b.lanes).filter(isObj);
    var span = ganttSpan(b, ctx);
    var axis = str(b.axis_label);
    var grid = el("div", "gantt is-std");
    grid.style.setProperty("--span", String(span));
    var marks = arr(b.items).filter(function (it) { return isObj(it) && position(it.at) !== null; });
    var rules = el("div", "g-rules");
    rules.setAttribute("aria-hidden", "true");
    grid.appendChild(rules);
    grid.appendChild(place(el("div", "g-axis-label", axis), 1, 2, 1));
    for (var i = 1; i <= span; i++) grid.appendChild(place(el("div", "g-tick", String(i)), i + 1, i + 2, 1));
    var row = 2;
    lanes.forEach(function (ln) {
      var emph = ln.emphasis === true;
      var lab = el("div", "g-group" + (emph ? " is-emph" : ""));
      if (ln.ref) {
        var f = useFig(ctx, str(ln.ref));
        var n = f ? el("span", "g-lane-n", formatPlain(f)) : el("span", "g-lane-n missing", t("missingFigure", { id: str(ln.ref) }));
        if (f) n.setAttribute("data-figure", str(ln.ref));
        lab.appendChild(n);
        if (isEstimate(f)) lab.appendChild(estimateBadge());
        if (ln.label) lab.appendChild(document.createTextNode(" "));
      }
      if (ln.label) lab.appendChild(document.createTextNode(str(ln.label)));
      grid.appendChild(place(lab, 1, span + 2, row));
      row++;
      arr(ln.bars).forEach(function (br) {
        if (!isObj(br)) return;
        var from = clamp(position(br.from) || 1, 1, span);
        var to = clamp(position(br.to) || from, from, span);
        var task = el("div", "g-task" + (br.emphasis === true ? " is-emph" : ""));
        if (br.text) task.appendChild(richText(br.text, ctx)); else task.appendChild(gapBadge());
        grid.appendChild(place(task, 1, 2, row));
        var bar = el("div", "g-bar" + (br.emphasis === true ? " is-emph" : "") + (emph ? " in-emph" : ""));
        bar.setAttribute("title", rangeLabel(axis, from, to));
        bar.appendChild(el("span", "g-range", rangeLabel(axis, from, to)));
        grid.appendChild(place(bar, from + 1, to + 2, row));
        row++;
        if (br.gap) {
          var gn = el("div", "g-gapnote");
          gn.appendChild(gapBadge(str(br.gap)));
          if (ctx.shownGaps) ctx.shownGaps.push(str(br.gap));
          grid.appendChild(place(gn, from + 1, span + 2, row));
          row++;
        }
      });
    });
    if (marks.length) {
      grid.appendChild(place(el("div", "g-group", isVi ? "Điểm quyết định" : "Decision points"), 1, span + 2, row));
      row++;
      marks.forEach(function (it) {
        var at = clamp(position(it.at), 1, span);
        var name = el("div", "g-task");
        if (it.what) name.appendChild(richText(it.what, ctx)); else name.appendChild(document.createTextNode(rangeLabel(axis, at, at)));
        grid.appendChild(place(name, 1, 2, row));
        // The dashed line runs from the scale down to the diamond, at the end of period "at".
        grid.appendChild(place(el("div", "g-mark"), at + 1, at + 2, 1, row + 1));
        var late = at > span / 2;
        var ms = el("div", "g-ms" + (late ? " is-late" : ""));
        ms.style.setProperty("--at", String(Math.round(at / span * 100000) / 1000) + "%");
        ms.appendChild(el("span", "g-diamond"));
        var lbl = el("span", "g-ms-label");
        var when = el("strong", "g-when");
        if (it.when) when.appendChild(richText(it.when, ctx)); else when.appendChild(document.createTextNode(rangeLabel(axis, at, at)));
        lbl.appendChild(when);
        if (it.decision) {
          lbl.appendChild(document.createTextNode(": "));
          var d = el("span", "g-decision");
          d.appendChild(richText(it.decision, ctx));
          lbl.appendChild(d);
        }
        ms.appendChild(lbl);
        grid.appendChild(place(ms, 2, span + 2, row));
        row++;
      });
    }
    place(rules, 2, span + 2, 1, row);
    fig.appendChild(grid);
    if (marks.length) footKey(fig, [["is-diamond", isVi ? "Hình thoi: điểm quyết định" : "Diamond: decision point"]]);
    addNote(fig, sourceNote(b.source, [], ctx));
    return fig;
  }

  // Gantt in the tech document: a table of lanes and periods, then the decision points.
  function timelineGanttDoc(b, ctx) {
    var box = el("div", "gantt-doc");
    var axis = str(b.axis_label);
    var span = ganttSpan(b, ctx);
    var rows = [];
    arr(b.lanes).filter(isObj).forEach(function (ln) {
      var who = str(ln.label) + (ln.ref ? " ({{" + str(ln.ref) + "}})" : "");
      arr(ln.bars).filter(isObj).forEach(function (br) {
        var from = clamp(position(br.from) || 1, 1, span);
        var to = clamp(position(br.to) || from, from, span);
        rows.push([who, rangeLabel("", from, to), str(br.text) + (br.gap ? " (" + t("gapField", { field: gapText(br.gap) }) + ")" : "")]);
      });
    });
    box.appendChild(table([t("colGroup"), axis || t("colWhen"), t("colWork")], rows, ctx));
    if (arr(b.items).length) box.appendChild(timelinePlain({ items: b.items, source: b.source }, ctx));
    return box;
  }
  register("timeline", function (b, ctx) {
    if (b.form === "gantt" && arr(b.lanes).length) return ctx.role === "doc" ? timelineGanttDoc(b, ctx) : timelineGantt(b, ctx);
    if (ctx.role !== "doc" && (b.form === "steps" || ctx.role === "aside")) return timelineSteps(b, ctx);
    return timelinePlain(b, ctx);
  });
