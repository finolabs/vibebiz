  // vibebiz part: controls
  // A stop item's `threshold_ref` (a % figure) as 100 dots with that many lit, and its `months` one sheet each.
  function ctlMonths(it) { var n = it.months; return typeof n == "number" && n % 1 === 0 && n >= 1 && n <= 12 ? n : 0; }

  register("controls", function (b, ctx) {
    var items = arr(b.items).map(function (it) { return isObj(it) ? it : (typeof it === "string" ? { text: it } : null); }).filter(Boolean);
    var wrap = el("div", "controls-doc");
    addNote(wrap, blockTitle(b, "block-title"));
    var ol = el("ol", "list");
    items.forEach(function (it) {
      var li = el("li");
      li.appendChild(richText(it.text, ctx));
      if (it.note) { li.appendChild(document.createTextNode(" (")); li.appendChild(richText(it.note, ctx)); li.appendChild(document.createTextNode(")")); }
      var said = [];
      var tf = it.threshold_ref ? useFig(ctx, str(it.threshold_ref)) : null;
      if (it.threshold_ref) said.push(tf ? formatValue(tf) : t("missingFigure", { id: str(it.threshold_ref) }));
      if (ctlMonths(it)) said.push(t("monthsInRow", { n: ctlMonths(it) }));
      if (said.length) li.appendChild(document.createTextNode(": " + said.join("; ")));
      ol.appendChild(li);
    });
    wrap.appendChild(ol);
    return wrap;
  });
