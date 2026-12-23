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

  function rangeLabel(axis, from, to) { return (axis ? axis + " " : "") + from + (to > from ? "–" + to : ""); }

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
    if (b.form === "gantt" && arr(b.lanes).length) return timelineGanttDoc(b, ctx);
    return timelinePlain(b, ctx);
  });
