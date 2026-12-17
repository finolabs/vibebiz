  // vibebiz part: controls
  // A stop item's `threshold_ref` (a % figure) as 100 dots with that many lit, and its `months` one sheet each.
  function ctlMonths(it) { var n = it.months; return typeof n == "number" && n % 1 === 0 && n >= 1 && n <= 12 ? n : 0; }
  function ctlStopMarks(it, ctx) {
    var box = el("div", "vb-ctl-marks"), f = it.threshold_ref ? useFig(ctx, str(it.threshold_ref)) : null, m = ctlMonths(it), row;
    if (isNum(f) && str(f.unit) === "%") {
      var n = clamp(Math.round(f.value), 0, 100), said = t("perHundred", { n: n }), d = ["", ""], k;
      for (k = 0; k < 100; k++) d[k < n ? 0 : 1] += "M" + (4 + k % 10 * 8) + " " + (4 + (k - k % 10) * 0.8) + "h0";
      var svg = svgEl("svg", { viewBox: "0 0 80 80", role: "img", "aria-label": said, "class": "vb-ctl-dots" });
      d.forEach(function (path, i) { if (path) svg.appendChild(svgEl("path", { d: path, "class": i ? "is-off" : "is-on" })); });
      row = el("div", "vb-ctl-row");
      row.appendChild(svg);
      row.appendChild(el("span", null, said));
      box.appendChild(row);
    }
    if (m) {
      row = el("div", "vb-ctl-row");
      for (k = 1; k <= m; k++) row.appendChild(el("span", "vb-ctl-month", t("monthN", { n: k })));
      row.appendChild(el("span", null, t("monthsInRow", { n: m })));
      box.appendChild(row);
    }
    return box.firstChild ? box : null;
  }

  register("controls", function (b, ctx) {
    var items = arr(b.items).map(function (it) { return isObj(it) ? it : (typeof it === "string" ? { text: it } : null); }).filter(Boolean);
    if (ctx.role === "doc") {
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
    }
    // Spec 009 controls v5: the layers left to right on one band, fill deepening layer by layer, white
    // chevron separators; the stop layer on the deep accent. The numbers are the real order of the layers.
    var box = el("div", "controls vb-ctl");
    if (b.title) box.appendChild(el("div", "block-label", str(b.title)));
    var band = el("ol", "vb-ctl-band");
    var plain = 0;
    items.forEach(function (it, i) {
      var stop = it.stop === true;
      var li = el("li", "vb-ctl-layer " + (stop ? "is-stop" : (plain++ ? "is-2" : "is-1")));
      li.appendChild(el("span", "vb-ctl-n", String(i + 1)));
      var tx = el("div", "vb-ctl-text");
      if (it.text) tx.appendChild(richText(it.text, ctx)); else tx.appendChild(gapBadge());
      li.appendChild(tx);
      if (it.note) { var nt = el("div", "vb-ctl-note"); nt.appendChild(richText(it.note, ctx)); li.appendChild(nt); }
      if (stop) addNote(li, ctlStopMarks(it, ctx));
      band.appendChild(li);
    });
    if (!items.length) box.appendChild(gapBadge()); else box.appendChild(band);
    return box;
  });
