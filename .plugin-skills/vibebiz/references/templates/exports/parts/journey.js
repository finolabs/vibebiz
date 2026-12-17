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
    // Journey lanes (spec 009, journey v5 B): a time axis with an arrow carries the phases; under it each
    // lane is a line of touchpoint nodes, the plain lane dashed grey, the emphasised lane solid accent. A
    // node holds a line icon only when its cell names one; its words sit under it. The phase columns start
    // on 64 px majors after a 256 px lane-name column (pitch rounded to 64 on a 1152 px body).
    var hl = typeof b.highlight === "number" ? b.highlight : -1;
    var n = Math.max(steps.length, 1);
    var fig = el("figure", "journey is-lanes");
    var pitch = 64 * Math.max(1, Math.round(896 / (64 * n)));
    if (896 - (n - 1) * pitch < pitch / 2) pitch = 64 * Math.max(1, Math.floor(896 / (64 * n)));
    var pct = function (v) { return String(Math.round(v / 1152 * 100000) / 1000) + "%"; };
    var cols = [pct(256)];
    for (var c = 0; c < n; c++) cols.push(c < n - 1 ? pct(pitch) : "minmax(0, 1fr)");
    fig.style.setProperty("--j-cols", cols.join(" "));
    // The track runs from the first node's centre to the last's: its right end leaves the last column.
    fig.style.setProperty("--j-last", String(Math.round((896 - (n - 1) * pitch) / 896 * 100000) / 1000) + "%");
    var place = function (node, row, col, span) {
      node.style.setProperty("grid-row", String(row));
      node.style.setProperty("grid-column", span ? col + " / -1" : String(col));
      return node;
    };

    fig.appendChild(place(el("div", "j-corner"), 1, 1));
    fig.appendChild(place(el("div", "j-axis"), 1, 2, true));
    var labels = steps.map(function (s) { return journeyStepLabel(s, ctx); });
    labels.forEach(function (label, k) {
      var step = el("div", "j-step" + (k === hl ? " is-hl" : ""));
      step.appendChild(label.cloneNode(true));
      fig.appendChild(place(step, 1, k + 2));
    });
    lanes.forEach(function (ln, r) {
      var emph = ln.emphasis === true;
      var row = r + 2;
      fig.appendChild(place(el("div", "j-lane" + (emph ? " is-emph" : ""), str(ln.label)), row, 1));
      fig.appendChild(place(el("div", "j-track" + (emph ? " is-emph" : "")), row, 2, true));
      for (var k = 0; k < n; k++) {
        var o = cellOf(ln, k);
        var cell = el("div", "j-cell" + (emph ? " is-emph" : "") + (emph && k === hl ? " is-hl" : "") + (o && o.empty === true ? " is-empty" : ""));
        var step = el("span", "j-cell-step");
        if (labels[k]) step.appendChild(labels[k].cloneNode(true));
        cell.appendChild(step);
        var node = el("span", "j-node");
        if (o && o.icon && hasOwn.call(ICONS, str(o.icon))) node.appendChild(icon(str(o.icon)));
        cell.appendChild(node);
        if (!o || !o.text) {
          cell.appendChild(gapBadge());
        } else {
          var tx = el("span", "j-text");
          tx.appendChild(richText(o.text, ctx));
          cell.appendChild(tx);
        }
        fig.appendChild(place(cell, row, k + 2));
      }
    });
    return fig;
  });
