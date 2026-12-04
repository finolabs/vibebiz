  // vibebiz part: options

  // Options as rows: name, the measure bar, gains, costs.
  function optionRows(b, ctx) {
    var items = arr(b.items).filter(isObj);
    var withMeasure = items.some(function (o) { return !!o.ref; });
    var max = 0;
    items.forEach(function (o) {
      [o.ref, o.ref_high].forEach(function (id) { var f = id ? figOf(str(id)) : null; if (isNum(f) && f.value > max) max = f.value; });
    });
    var box = el("div", "opt-rows" + (withMeasure ? " has-measure" : ""));
    var head = el("div", "opt-row opt-head");
    head.appendChild(el("div", null, t("optName")));
    if (withMeasure) head.appendChild(el("div", null, str(b.measure)));
    head.appendChild(el("div", null, t("optPros")));
    head.appendChild(el("div", null, t("optCons")));
    box.appendChild(head);
    items.forEach(function (o) {
      var chosen = o.chosen === true;
      var row = el("div", "opt-row" + (chosen ? " is-chosen" : ""));
      var nameCell = el("div", "opt-namecell");
      var name = el("div", "opt-name");
      name.appendChild(richText(o.name, ctx));
      nameCell.appendChild(name);
      if (chosen) {
        var tag = el("div", "opt-chosen");
        tag.appendChild(icon("check"));
        tag.appendChild(document.createTextNode(t("chosen")));
        nameCell.appendChild(tag);
      }
      // An option without a figure shows its own summary in the measure column instead of a placeholder.
      var summaryAsMeasure = withMeasure && !o.ref && !!o.summary;
      if (o.summary && !summaryAsMeasure) { var s = el("div", "opt-summary"); s.appendChild(richText(o.summary, ctx)); nameCell.appendChild(s); }
      row.appendChild(nameCell);
      if (summaryAsMeasure) {
        var sm = el("div", "opt-measure");
        var sml = el("span", "opt-measure-label");
        sml.appendChild(richText(o.summary, ctx));
        sm.appendChild(sml);
        row.appendChild(sm);
      } else if (withMeasure) row.appendChild(optionMeasure(o, ctx, max));
      [["pros", "plus", "opt-pro"], ["cons", "minus", "opt-con"]].forEach(function (k) {
        var cell = el("div", "opt-line " + k[2]);
        if (o[k[0]]) {
          cell.appendChild(icon(k[1]));
          var span = el("span");
          span.appendChild(richText(o[k[0]], ctx));
          cell.appendChild(span);
        }
        row.appendChild(cell);
      });
      box.appendChild(row);
    });
    return box;
  }

  function optionMeasure(o, ctx, max) {
    var cell = el("div", "opt-measure");
    // No figure for this option: say so instead of an empty track that reads as zero.
    if (!o.ref) { cell.appendChild(el("span", "opt-measure-label muted", t("noMeasure"))); return cell; }
    var track = el("div", "opt-track");
    cell.appendChild(track);
    var lo = useFig(ctx, str(o.ref));
    var hi = o.ref_high ? useFig(ctx, str(o.ref_high)) : null;
    var a = isNum(lo) && max > 0 ? Math.max(0, lo.value) / max * 100 : 0;
    var fill = el("span", "opt-fill");
    fill.style.width = a.toFixed(2) + "%";
    track.appendChild(fill);
    if (isNum(hi) && max > 0 && hi.value > (isNum(lo) ? lo.value : 0)) {
      var seg = el("span", "opt-fill-hi");
      seg.style.left = a.toFixed(2) + "%";
      seg.style.width = ((hi.value / max) * 100 - a).toFixed(2) + "%";
      track.appendChild(seg);
    }
    if (!lo) cell.appendChild(el("span", "missing", t("missingFigure", { id: str(o.ref) })));
    else if (o.ref_high && !hi) cell.appendChild(el("span", "missing", t("missingFigure", { id: str(o.ref_high) })));
    else cell.appendChild(el("span", "opt-measure-label", hi ? rangeText(lo, hi, true) : figText(lo, true)));
    if (isEstimate(lo) || isEstimate(hi)) cell.appendChild(estimateBadge());
    return cell;
  }

  // Options as cards (tech document), with the measure as a line.
  function optionCards(b, ctx) {
    var box = el("div", "options");
    arr(b.items).forEach(function (o) {
      if (!isObj(o)) return;
      var chosen = o.chosen === true;
      var col = el("div", "opt" + (chosen ? " is-chosen" : ""));
      var name = el("div", "opt-name");
      name.appendChild(richText(o.name, ctx));
      col.appendChild(name);
      if (chosen) {
        var tag = el("div", "opt-chosen");
        tag.appendChild(icon("check"));
        tag.appendChild(document.createTextNode(t("chosen")));
        col.appendChild(tag);
      }
      if (o.summary) { var s = el("div", "opt-summary"); s.appendChild(richText(o.summary, ctx)); col.appendChild(s); }
      [["pros", "plus", "opt-pro"], ["cons", "minus", "opt-con"]].forEach(function (k) {
        if (!o[k[0]]) return;
        var line = el("div", "opt-line " + k[2]);
        line.appendChild(icon(k[1]));
        var span = el("span");
        span.appendChild(richText(o[k[0]], ctx));
        line.appendChild(span);
        col.appendChild(line);
      });
      if (o.ref) {
        var m = el("div", "opt-line");
        m.appendChild(icon("clock"));
        var ms = el("span");
        if (b.measure) ms.appendChild(document.createTextNode(str(b.measure) + ": "));
        ms.appendChild(richText("{{" + str(o.ref) + "}}" + (o.ref_high ? " → {{" + str(o.ref_high) + "}}" : ""), ctx));
        m.appendChild(ms);
        col.appendChild(m);
      }
      box.appendChild(col);
    });
    return box;
  }
  register("options", function (b, ctx) {
    return ctx.role === "doc" ? optionCards(b, ctx) : optionRows(b, ctx);
  });
