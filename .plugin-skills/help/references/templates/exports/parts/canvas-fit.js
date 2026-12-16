  // vibebiz part: canvas-fit

  // ---- 1. Canvas block (fit, buckets, scorecard) ----

  function w3CanvasItemNode(it, ctx, figs, short) {
    var o = isObj(it) ? it : { text: it };
    var frag = document.createDocumentFragment();
    if (o.group) {
      frag.appendChild(el("span", "vb-fit-group", str(o.group)));
    }
    if (o.ref) {
      var res = w3ValSpan(ctx, str(o.ref), short);
      figs.push(res.f);
      frag.appendChild(res.node);
      if (o.text) frag.appendChild(document.createTextNode("; "));
    }
    if (o.text) frag.appendChild(richText(o.text, ctx));
    if (o.gap) {
      frag.appendChild(document.createTextNode(" "));
      frag.appendChild(w3GapMark(o.gap, ctx));
    }
    if (!o.ref && !o.text && !o.gap) frag.appendChild(gapBadge());
    return frag;
  }

  function canvasFitDoc(b, ctx) {
    var valSide = isObj(b.value_side) ? b.value_side : {};
    var custSide = isObj(b.customer_side) ? b.customer_side : {};
    var valItems = arr(valSide.items);
    var custItems = arr(custSide.items);
    var matches = arr(b.matches).filter(isObj);
    if (!valItems.length && !custItems.length) return fallbackBlock(b, ctx);

    var box = el("div", "vb-canvas-doc vb-fit-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, str(valSide.label) || w3t("Giá trị đề xuất", "Value side")));
    hr.appendChild(el("th", null, str(custSide.label) || w3t("Phía khách hàng", "Customer side")));
    hr.appendChild(el("th", null, w3t("Điểm khớp", "Alignment / Note")));
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    var matchedVal = {};
    var matchedCust = {};

    matches.forEach(function (m, idx) {
      var vi = typeof m.value_index === "number" ? m.value_index : -1;
      var ci = typeof m.customer_index === "number" ? m.customer_index : -1;
      if (vi >= 0 && vi < valItems.length) matchedVal[vi] = true;
      if (ci >= 0 && ci < custItems.length) matchedCust[ci] = true;

      var tr = el("tr", "is-hl");
      var tdV = el("td");
      if (vi >= 0 && vi < valItems.length) tdV.appendChild(w3CanvasItemNode(valItems[vi], ctx, figs, false));
      else tdV.textContent = "—";
      tr.appendChild(tdV);

      var tdC = el("td");
      if (ci >= 0 && ci < custItems.length) tdC.appendChild(w3CanvasItemNode(custItems[ci], ctx, figs, false));
      else tdC.textContent = "—";
      tr.appendChild(tdC);

      var tdN = el("td");
      if (m.note) tdN.appendChild(richText(m.note, ctx));
      tr.appendChild(tdN);
      tbody.appendChild(tr);
    });

    var unV = [];
    valItems.forEach(function (it, i) { if (!matchedVal[i]) unV.push(it); });
    var unC = [];
    custItems.forEach(function (it, i) { if (!matchedCust[i]) unC.push(it); });
    var maxUn = Math.max(unV.length, unC.length);
    for (var u = 0; u < maxUn; u++) {
      var trU = el("tr");
      var tdUV = el("td");
      if (u < unV.length) tdUV.appendChild(w3CanvasItemNode(unV[u], ctx, figs, false));
      else tdUV.textContent = "—";
      trU.appendChild(tdUV);
      var tdUC = el("td");
      if (u < unC.length) tdUC.appendChild(w3CanvasItemNode(unC[u], ctx, figs, false));
      else tdUC.textContent = "—";
      trU.appendChild(tdUC);
      trU.appendChild(el("td", "muted", "—"));
      tbody.appendChild(trU);
    }

    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  // Value Proposition Canvas zones in vibebiz's own words (spec 009 v2). An item's `zone` places it; without one
  // its free-text group is read into a zone by its words, and an item whose group names no zone sits in the
  // first zone of its side.
  var W3_FIT_ZONES = {
    value: [
      { id: "products", vi: "Sản phẩm, dịch vụ", en: "Products and services", re: null },
      { id: "gains", vi: "Tạo lợi ích", en: "Gain creators", re: /lợi ích|gain|benefit/i },
      { id: "pains", vi: "Giảm phiền", en: "Pain relievers", re: /phiền|rào cản|nỗi đau|giảm|bớt|pain|reliev/i }
    ],
    customer: [
      { id: "jobs", vi: "Việc cần làm", en: "Customer jobs", re: /việc|nhiệm vụ|job/i },
      { id: "gains", vi: "Lợi ích mong đợi", en: "Gains", re: /lợi ích|kỳ vọng|mong|gain|expect/i },
      { id: "pains", vi: "Phiền toái", en: "Pains", re: /phiền|nỗi đau|rào cản|pain/i }
    ]
  };

  function w3FitZoneOf(zones, it) {
    // A recorded zone (spec 009 optional field) wins over reading the group's words.
    var zone = isObj(it) ? str(it.zone) : "";
    for (var k = 0; k < zones.length; k++) if (zones[k].id === zone) return zone;
    var g = isObj(it) ? str(it.group) : "";
    // Pains are tested first, so "Bớt phiền" or "Giảm phiền" never reads as a gain.
    var order = [2, 1, 0];
    for (var i = 0; i < order.length; i++) {
      var z = zones[order[i]];
      if (g && z.re && z.re.test(g)) return z.id;
    }
    return zones[0].id;
  }

  function w3FitItem(it, ctx, figs) {
    var o = isObj(it) ? it : { text: it };
    var li = el("li", "vb-fit-item");
    if (o.text) li.appendChild(richText(o.text, ctx));
    if (o.ref) {
      var res = w3ValSpan(ctx, str(o.ref), true);
      figs.push(res.f);
      if (o.text) li.appendChild(document.createTextNode(" "));
      li.appendChild(el("span", "vb-fit-fig")).appendChild(res.node);
    }
    if (o.gap) li.appendChild(w3GapMark(o.gap, ctx));
    if (!o.ref && !o.text && !o.gap) li.appendChild(gapBadge());
    return li;
  }

  // One shape: its zones in data order of the zone list, each with its items or the gap mark.
  function w3FitShape(kind, items, ctx, figs) {
    var zones = W3_FIT_ZONES[kind];
    var shape = el("div", "vb-fit-shape is-" + kind);
    var lines = svgEl("svg", { viewBox: "0 0 100 100", preserveAspectRatio: "none", "aria-hidden": "true", focusable: "false", "class": "vb-fit-lines" });
    // The square's two slants start on its rounded corners (24 of 512 x 272), not outside them.
    var segs = kind === "value" ?
      [[1.9, 1.73, 55, 50], [1.9, 98.27, 55, 50], [55, 50, 100, 50]] :
      [[0, 50, 50, 50], [50, 50, 85.36, 14.64], [50, 50, 85.36, 85.36]];
    segs.forEach(function (sg) {
      lines.appendChild(svgEl("line", { x1: sg[0], y1: sg[1], x2: sg[2], y2: sg[3], "vector-effect": "non-scaling-stroke" }));
    });
    shape.appendChild(lines);
    zones.forEach(function (z) {
      var zone = el("div", "vb-fit-zone is-" + z.id);
      zone.appendChild(el("div", "vb-fit-zone-name", w3t(z.vi, z.en)));
      var mine = items.filter(function (it) { return w3FitZoneOf(zones, it) === z.id; });
      if (mine.length) {
        var ul = el("ul", "vb-fit-items");
        mine.forEach(function (it) { ul.appendChild(w3FitItem(it, ctx, figs)); });
        zone.appendChild(ul);
      } else {
        zone.appendChild(gapBadge());
      }
      shape.appendChild(zone);
    });
    return shape;
  }

  function canvasFitBoard(b, ctx) {
    var valSide = isObj(b.value_side) ? b.value_side : {};
    var custSide = isObj(b.customer_side) ? b.customer_side : {};
    var valItems = arr(valSide.items);
    var custItems = arr(custSide.items);
    var matches = arr(b.matches).filter(isObj);
    if (!valItems.length && !custItems.length) return fallbackBlock(b, ctx);

    var fig = el("figure", "vb-canvas-wrap vb-canvas-fit-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];

    var canvas = el("div", "vb-fit-canvas");
    var left = el("div", "vb-fit-side is-value");
    left.appendChild(el("div", "vb-fit-name", w3t("Giải pháp", "Solution")));
    left.appendChild(w3FitShape("value", valItems, ctx, figs));
    canvas.appendChild(left);

    // The two opposite arrows say the sides fit; they are drawn only when the data records a match.
    var link = el("div", "vb-fit-link");
    if (matches.length) {
      link.appendChild(el("div", "vb-fit-link-label", w3t("Khớp", "Fit")));
      var arrows = svgEl("svg", { viewBox: "0 0 160 24", "aria-hidden": "true", focusable: "false", "class": "vb-fit-arrows" });
      arrows.appendChild(svgEl("path", { d: "M4 6H154M148 1L154 6L148 11" }));
      arrows.appendChild(svgEl("path", { d: "M156 18H6M12 13L6 18L12 23" }));
      link.appendChild(arrows);
    }
    canvas.appendChild(link);

    var right = el("div", "vb-fit-side is-customer");
    right.appendChild(el("div", "vb-fit-name", w3t("Khách hàng", "Customer")));
    right.appendChild(w3FitShape("customer", custItems, ctx, figs));
    canvas.appendChild(right);
    fig.appendChild(canvas);

    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("canvas/fit", function (b, ctx) {
    return ctx.role === "doc" ? canvasFitDoc(b, ctx) : withPhoneList(canvasFitBoard(b, ctx), b, ctx, canvasFitDoc, true);
  });
