  // vibebiz part: journey

  // The tech view shows exact amounts, like its figures register; the board
  // keeps the short form.
  function journeyStepLabel(text, ctx) {
    var figs = [];
    var label = document.createDocumentFragment();
    label.appendChild(document.createTextNode(resolveTokens(text, ctx, figs, ctx && ctx.role === "doc")));
    if (figs.some(isEstimate)) {
      label.appendChild(document.createTextNode(" "));
      label.appendChild(estimateBadge());
    }
    return label;
  }
  register("journey", function (b, ctx) {
    var steps = arr(b.steps).map(str);
    var lanes = arr(b.lanes).filter(isObj);
    var cellOf = function (ln, i) {
      var c = arr(ln.cells)[i];
      return isObj(c) ? c : (typeof c === "string" ? { text: c } : null);
    };
    if (ctx.role === "doc") {
      var rows = lanes.map(function (ln) {
        return [str(ln.label)].concat(steps.map(function (s, i) { var c = cellOf(ln, i); return c && c.text ? str(c.text) : t("gap"); }));
      });
      return table([""].concat(steps), rows, ctx, journeyStepLabel);
    }
    var hl = typeof b.highlight === "number" ? b.highlight : -1;
    var n = Math.max(steps.length, 1);
    var fig = el("figure", "journey");
    var cols = ["var(--j-label)"];
    for (var i = 0; i < n; i++) { if (i) cols.push("var(--j-arrow)"); cols.push("minmax(0, 1fr)"); }
    fig.style.setProperty("--j-cols", cols.join(" "));
    fig.appendChild(el("div", "j-corner"));
    var labels = steps.map(function (s) { return journeyStepLabel(s, ctx); });
    labels.forEach(function (label, k) {
      if (k) fig.appendChild(el("div", "j-gap"));
      var step = el("div", "j-step" + (k === hl ? " is-hl" : ""));
      step.appendChild(label.cloneNode(true));
      fig.appendChild(step);
    });
    lanes.forEach(function (ln) {
      var emph = ln.emphasis === true;
      fig.appendChild(el("div", "j-lane" + (emph ? " is-emph" : ""), str(ln.label)));
      for (var k = 0; k < n; k++) {
        if (k) {
          var ar = el("div", "j-arrow" + (emph ? " is-emph" : ""));
          ar.appendChild(icon("arrow"));
          fig.appendChild(ar);
        }
        var o = cellOf(ln, k);
        var cell = el("div", "j-cell" + (emph ? " is-emph" : "") + (emph && k === hl ? " is-hl" : "") + (o && o.empty === true ? " is-empty" : ""));
        var step = el("span", "j-cell-step");
        if (labels[k]) step.appendChild(labels[k].cloneNode(true));
        cell.appendChild(step);
        if (!o || !o.text) {
          cell.appendChild(gapBadge());
        } else {
          var ic = el("span", "j-ico");
          ic.appendChild(icon(str(o.icon || "dot")));
          cell.appendChild(ic);
          var tx = el("span", "j-text");
          tx.appendChild(richText(o.text, ctx));
          cell.appendChild(tx);
        }
        fig.appendChild(cell);
      }
    });
    return fig;
  });
