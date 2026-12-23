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
    var rows = lanes.map(function (ln) {
      return [str(ln.label)].concat(steps.map(function (s, i) { var c = cellOf(ln, i); return c && c.text ? str(c.text) : t("gap"); }));
    });
    return table([""].concat(steps), rows, ctx, journeyStepLabel);
  });
