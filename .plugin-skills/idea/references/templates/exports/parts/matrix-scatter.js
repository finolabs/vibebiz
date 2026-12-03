  // vibebiz part: matrix-scatter

  function matrixScatterDoc(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-scatter-doc");
    addNote(box, blockTitle(b, "block-title"));
    var hasSize = items.some(function (it) { return !!it.size_ref; });
    var hasNote = items.some(function (it) { return !!it.note; });
    var figs = [];
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, w1t("Mục", "Item")));
    // A phone card says the unit once (UI round 10): an axis name drops its "(unit)" when every value on that
    // axis carries a unit of its own, so "Chi phí (triệu đồng) 110 triệu đ" reads "Chi phí 110 triệu đ".
    // Only a parenthetical that names the unit the values already carry is dropped ("(triệu đồng)" beside
    // "triệu đ"); any other ("Chi phí (chưa gồm VAT)") stays. One bounded pass, no regex over the label.
    var unitKey = function (s) {
      return s.toLocaleLowerCase("vi").split(/\s+/).filter(Boolean).map(function (w) {
        return w === "đồng" || w === "vnđ" || w === "vnd" ? "đ" : w;
      }).join(" ");
    };
    var shortAxis = function (axis, key, fallback, extraId) {
      var name = str(axis && axis.label) || fallback;
      if (!ctx.phone) return name;
      var trimmed = name.trim();
      if (trimmed.charAt(trimmed.length - 1) !== ")") return name;
      var open = trimmed.lastIndexOf("(");
      if (open < 1) return name;
      var inner = trimmed.slice(open + 1, -1);
      if (inner.indexOf(")") >= 0) return name;
      var want = unitKey(inner);
      var ids = items.map(function (it) { return str(it[key]); });
      if (extraId) ids.push(str(extraId));  // the divider key checks its own figure's unit too
      var same = !!want && ids.every(function (id) {
        var f = figOf(id);
        return !!(f && str(f.unit)) && unitKey(str(f.unit)) === want;
      });
      var bare = trimmed.slice(0, open).trim();
      return same && bare ? bare : name;
    };
    hr.appendChild(el("th", null, shortAxis(b.x_axis, "x_ref", "X")));
    hr.appendChild(el("th", null, shortAxis(b.y_axis, "y_ref", "Y")));
    if (hasSize) hr.appendChild(el("th", null, w1t("Quy mô", "Size")));
    if (hasNote) hr.appendChild(el("th", null, w1t("Ghi chú", "Note")));
    hr.appendChild(el("th", null, t("source")));
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    items.forEach(function (it) {
      var tr = el("tr");
      if (it.highlight === true) tr.className = "is-hl";
      tr.appendChild(el("td", null, str(it.label)));
      var rx = w1ValSpan(ctx, str(it.x_ref), false);
      var ry = w1ValSpan(ctx, str(it.y_ref), false);
      var rs = it.size_ref ? w1ValSpan(ctx, str(it.size_ref), false) : null;
      figs.push(rx.f, ry.f);
      if (rs) figs.push(rs.f);
      var tdX = el("td", "num-cell"); tdX.appendChild(rx.node); tr.appendChild(tdX);
      var tdY = el("td", "num-cell"); tdY.appendChild(ry.node); tr.appendChild(tdY);
      if (hasSize) {
        var tdS = el("td", "num-cell");
        if (rs) tdS.appendChild(rs.node); else tdS.textContent = "—";
        tr.appendChild(tdS);
      }
      if (hasNote) {
        var tdN = el("td");
        if (it.note) tdN.appendChild(richText(it.note, ctx)); else tdN.textContent = "—";
        tr.appendChild(tdN);
      }
      var rowFigs = rs ? [rx.f, ry.f, rs.f] : [rx.f, ry.f];
      tr.appendChild(el("td", null, w1CollectSources(rowFigs, b.source) || "—"));
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    // Axis bounds and divider lines, with the same values and badges as the board.
    var scale = el("p", "muted vb-scatter-scale");
    var addScale = function (label, id) {
      if (!str(id)) return;
      if (scale.childNodes.length) scale.appendChild(document.createTextNode("; "));
      scale.appendChild(document.createTextNode(label + ": "));
      var r = w1ValSpan(ctx, str(id), false);
      figs.push(r.f);
      scale.appendChild(r.node);
    };
    var xName = str(b.x_axis && b.x_axis.label) || "X";
    var yName = str(b.y_axis && b.y_axis.label) || "Y";
    var qLabs = isObj(b.split) ? arr(b.split.quadrant_labels) : [];
    if (ctx.phone) {
      // A phone card list beside the plot (UI round 10): the axis bounds mean nothing to a board reader, so the
      // key says only the two dividers, briefly, and the quadrant names as a 2x2 key in the plot's places.
      scale.className = "muted vb-scatter-scale is-brief";
      // Mid-sentence the axis name starts in lower case, unless it opens with an acronym ("CAC").
      var lower = function (s) {
        var c1 = s.charAt(1);
        return s && c1 && c1 === c1.toLocaleLowerCase("vi") ? s.charAt(0).toLocaleLowerCase("vi") + s.slice(1) : s;
      };
      if (isObj(b.split)) {
        [[shortAxis(b.x_axis, "x_ref", "X", b.split.x_ref), b.split.x_ref], [shortAxis(b.y_axis, "y_ref", "Y", b.split.y_ref), b.split.y_ref]].forEach(function (pair) {
          if (!str(pair[1])) return;
          if (scale.childNodes.length) scale.appendChild(document.createTextNode(" · "));
          scale.appendChild(document.createTextNode(w1t("Ngưỡng ", "Threshold ") + lower(pair[0]) + " "));
          var r = w1ValSpan(ctx, str(pair[1]), false);
          figs.push(r.f);
          scale.appendChild(r.node);
        });
      }
      if (scale.childNodes.length) box.appendChild(scale);
      if (qLabs.some(function (q) { return str(q); })) {
        var key = el("div", "muted vb-scatter-quads is-key");
        key.appendChild(el("p", "vb-scatter-qhead", w1t("Góc phần tư", "Quadrants")));
        var grid = el("div", "vb-scatter-qgrid");
        var qPl = [w1t("trên trái", "top left"), w1t("trên phải", "top right"), w1t("dưới trái", "bottom left"), w1t("dưới phải", "bottom right")];
        [0, 1, 2, 3].forEach(function (qi) {
          var cell = el("span", "vb-scatter-qcell", str(qLabs[qi]) || "—");
          cell.setAttribute("title", qPl[qi]);
          grid.appendChild(cell);
        });
        key.appendChild(grid);
        box.appendChild(key);
      }
      addNote(box, sourceNote(b.source, figs, ctx));
      return box;
    }
    [[b.x_axis, xName], [b.y_axis, yName]].forEach(function (pair) {
      if (!isObj(pair[0])) return;
      addScale(pair[1] + " " + w1t("tối thiểu", "min"), pair[0].min_ref);
      addScale(pair[1] + " " + w1t("tối đa", "max"), pair[0].max_ref);
    });
    if (isObj(b.split)) {
      addScale(w1t("Đường chia ", "Divider ") + xName, b.split.x_ref);
      addScale(w1t("Đường chia ", "Divider ") + yName, b.split.y_ref);
    }
    if (scale.childNodes.length) box.appendChild(scale);
    // The board's four quadrant names, in its order: top-left, top-right, bottom-left, bottom-right.
    var qPlaces = [w1t("trên trái", "top left"), w1t("trên phải", "top right"), w1t("dưới trái", "bottom left"), w1t("dưới phải", "bottom right")];
    var qText = qPlaces.map(function (place, qi) { return str(qLabs[qi]) ? place + ": " + str(qLabs[qi]) : ""; }).filter(Boolean);
    if (qText.length) box.appendChild(el("p", "muted vb-scatter-quads", w1t("Góc phần tư — ", "Quadrants — ") + qText.join("; ")));
    addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function matrixScatterBoard(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-scatter-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var missing = [];
    var xAxis = isObj(b.x_axis) ? b.x_axis : {};
    var yAxis = isObj(b.y_axis) ? b.y_axis : {};
    var xMinF = xAxis.min_ref ? useFig(ctx, str(xAxis.min_ref)) : null;
    var xMaxF = xAxis.max_ref ? useFig(ctx, str(xAxis.max_ref)) : null;
    var yMinF = yAxis.min_ref ? useFig(ctx, str(yAxis.min_ref)) : null;
    var yMaxF = yAxis.max_ref ? useFig(ctx, str(yAxis.max_ref)) : null;
    [xMinF, xMaxF, yMinF, yMaxF].forEach(function (f) { if (f) figs.push(f); });

    var split = isObj(b.split) ? b.split : null;
    var splitXF = split && split.x_ref ? useFig(ctx, str(split.x_ref)) : null;
    var splitYF = split && split.y_ref ? useFig(ctx, str(split.y_ref)) : null;
    if (splitXF) figs.push(splitXF);
    if (splitYF) figs.push(splitYF);

    var pts = [];
    var xVals = [], yVals = [], sVals = [];
    if (isNum(splitXF)) xVals.push(splitXF.value);
    if (isNum(splitYF)) yVals.push(splitYF.value);
    items.forEach(function (it) {
      var xf = useFig(ctx, str(it.x_ref));
      var yf = useFig(ctx, str(it.y_ref));
      var sf = it.size_ref ? useFig(ctx, str(it.size_ref)) : null;
      figs.push(xf, yf);
      if (sf) figs.push(sf);
      if (!xf) missing.push(str(it.x_ref));
      if (!yf) missing.push(str(it.y_ref));
      if (it.size_ref && !sf) missing.push(str(it.size_ref));
      if (isNum(xf) && isNum(yf)) {
        xVals.push(xf.value);
        yVals.push(yf.value);
        if (isNum(sf)) sVals.push(sf.value);
        pts.push({ item: it, xf: xf, yf: yf, sf: sf });
      }
    });

    var xDom = w1NiceDomain(xVals, false);
    var yDom = w1NiceDomain(yVals, false);
    var xLo = isNum(xMinF) ? xMinF.value : xDom[0];
    var xHi = isNum(xMaxF) ? xMaxF.value : xDom[1];
    var yLo = isNum(yMinF) ? yMinF.value : yDom[0];
    var yHi = isNum(yMaxF) ? yMaxF.value : yDom[1];
    if (xHi <= xLo) xHi = xLo + 1;
    if (yHi <= yLo) yHi = yLo + 1;

    var sMax = sVals.length ? maxOf(sVals) : 0;

    // A hero-full plot spans the body (UI round 9): a wider, slightly lower frame, so it fills the width at the
    // slide's height budget and its labels render larger.
    var W = ctx.wide ? 1000 : 560, H = ctx.wide ? 320 : 340, LEFT = 74, RIGHT = W - 28, TOP = 26, BOTTOM = H - 58;
    var plotW = RIGHT - LEFT, plotH = BOTTOM - TOP;
    var px = function (v) { return LEFT + clamp((v - xLo) / (xHi - xLo), 0, 1) * plotW; };
    var py = function (v) { return BOTTOM - clamp((v - yLo) / (yHi - yLo), 0, 1) * plotH; };
    var pr = function (sf, hl) {
      // A bubble's area, not its radius, is proportional to its size (UI board round 11): 8 weeks reads twice
      // 4 weeks, so the radius goes with the square root. A 2-unit floor keeps tiny bubbles visible
      // without flattening sizes 1 and 3 when the largest size is 100.
      if (isNum(sf)) {
        if (!(sMax > 0)) return 14;
        return Math.max(2, 22 * Math.sqrt(Math.max(0, sf.value) / sMax));
      }
      return hl ? 9 : 7;
    };

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-scatter-svg", role: "img" });
    svg.setAttribute("aria-label", [str(b.title), str(xAxis.label), str(yAxis.label)].filter(Boolean).join(" — "));

    svg.appendChild(svgEl("rect", { x: LEFT, y: TOP, width: plotW, height: plotH, "class": "vb-scatter-frame" }));
    [0.25, 0.5, 0.75].forEach(function (frac) {
      var gx = LEFT + plotW * frac;
      var gy = TOP + plotH * frac;
      svg.appendChild(svgEl("line", { x1: gx.toFixed(1), x2: gx.toFixed(1), y1: TOP, y2: BOTTOM, "class": "vb-scatter-grid" }));
      svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: gy.toFixed(1), y2: gy.toFixed(1), "class": "vb-scatter-grid" }));
    });

    if (split) {
      var sx = isNum(splitXF) ? px(splitXF.value) : (LEFT + plotW / 2);
      var sy = isNum(splitYF) ? py(splitYF.value) : (TOP + plotH / 2);
      svg.appendChild(svgEl("line", { x1: sx.toFixed(1), x2: sx.toFixed(1), y1: TOP, y2: BOTTOM, "class": "vb-scatter-split" }));
      svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: sy.toFixed(1), y2: sy.toFixed(1), "class": "vb-scatter-split" }));
      // Each divider names its threshold on the axis it cuts, as a plain tick like the bounds (the unit is in the
      // axis title), so no paragraph of bounds has to follow on a phone (UI round 6).
      if (isNum(splitXF)) {
        var sxNear = sx - LEFT < 44 || RIGHT - sx < 44;  // clear of the bound ticks at the ends
        var sxText = svgEl("text", { x: sx.toFixed(1), y: BOTTOM + (sxNear ? 30 : 16), "text-anchor": "middle", "font-size": 11, "class": "vb-axis-tick vb-scatter-th" });
        sxText.textContent = formatPlain({ value: splitXF.value });
        svg.appendChild(sxText);
      }
      if (isNum(splitYF)) {
        var syNear = Math.abs(sy - TOP - 6) < 16 || Math.abs(BOTTOM - sy - 4) < 16;
        var syText = svgEl("text", { x: syNear ? LEFT + 6 : LEFT - 8, y: (syNear ? sy - 5 : sy + 4).toFixed(1), "text-anchor": syNear ? "start" : "end", "font-size": 11, "class": "vb-axis-tick vb-scatter-th" });
        syText.textContent = formatPlain({ value: splitYF.value });
        svg.appendChild(syText);
      }
      var qLabs = arr(split.quadrant_labels);
      var qPos = [
        [LEFT + 8, TOP + 16, "start"],
        [RIGHT - 8, TOP + 16, "end"],
        [LEFT + 8, BOTTOM - 8, "start"],
        [RIGHT - 8, BOTTOM - 8, "end"]
      ];
      qPos.forEach(function (pos, qi) {
        if (qLabs[qi]) {
          svgWrapText(svg, str(qLabs[qi]), pos[0], pos[1], 22, 13, { "text-anchor": pos[2], "font-size": 11, "class": "vb-scatter-qlabel" });
        }
      });
    }

    svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: BOTTOM, y2: BOTTOM, "class": "vb-scatter-axis" }));
    svg.appendChild(svgEl("line", { x1: LEFT, x2: LEFT, y1: TOP, y2: BOTTOM, "class": "vb-scatter-axis" }));

    var xTitle = svgEl("text", { x: ((LEFT + RIGHT) / 2).toFixed(1), y: H - 10, "text-anchor": "middle", "font-size": 13, "class": "vb-axis-title" });
    xTitle.textContent = str(xAxis.label);
    svg.appendChild(xTitle);

    var yTitle = svgEl("text", {
      x: 18, y: ((TOP + BOTTOM) / 2).toFixed(1),
      transform: "rotate(-90 18 " + ((TOP + BOTTOM) / 2).toFixed(1) + ")",
      "text-anchor": "middle", "font-size": 13, "class": "vb-axis-title"
    });
    yTitle.textContent = str(yAxis.label);
    svg.appendChild(yTitle);

    var xLoText = svgEl("text", { x: LEFT, y: BOTTOM + 16, "text-anchor": "start", "font-size": 11, "class": "vb-axis-tick" });
    xLoText.textContent = formatPlain({ value: Math.round(xLo * 100) / 100 });
    svg.appendChild(xLoText);
    var xHiText = svgEl("text", { x: RIGHT, y: BOTTOM + 16, "text-anchor": "end", "font-size": 11, "class": "vb-axis-tick" });
    xHiText.textContent = formatPlain({ value: Math.round(xHi * 100) / 100 });
    svg.appendChild(xHiText);

    var yHiText = svgEl("text", { x: LEFT - 8, y: TOP + 10, "text-anchor": "end", "font-size": 11, "class": "vb-axis-tick" });
    yHiText.textContent = formatPlain({ value: Math.round(yHi * 100) / 100 });
    svg.appendChild(yHiText);
    var yLoText = svgEl("text", { x: LEFT - 8, y: BOTTOM, "text-anchor": "end", "font-size": 11, "class": "vb-axis-tick" });
    yLoText.textContent = formatPlain({ value: Math.round(yLo * 100) / 100 });
    svg.appendChild(yLoText);

    var ordered = pts.filter(function (p) { return p.item.highlight !== true; })
      .concat(pts.filter(function (p) { return p.item.highlight === true; }));
    // Labels already placed; a label that would land on one moves below it.
    var placed = [];
    ordered.forEach(function (p) {
      var hl = p.item.highlight === true;
      var cx = px(p.xf.value);
      var cy = py(p.yf.value);
      var r = pr(p.sf, hl);
      var g = svgEl("g", { "class": "vb-scatter-point" + (hl ? " is-hl" : "") });
      var titleNode = svgEl("title", {});
      titleNode.textContent = str(p.item.label) + ": " + figText(p.xf, true) + ", " + figText(p.yf, true) +
        (p.sf ? " (" + figText(p.sf, true) + ")" : "") + (p.item.note ? " — " + str(p.item.note) : "");
      g.appendChild(titleNode);
      g.appendChild(svgEl("circle", { cx: cx.toFixed(1), cy: cy.toFixed(1), r: r.toFixed(1), "class": "vb-scatter-dot" + (hl ? " is-hl" : "") }));
      var anchor = cx < LEFT + 65 ? "start" : (cx > RIGHT - 65 ? "end" : "middle");
      var ly = cy - r - 8 < TOP + 14 ? cy + r + 14 : cy - r - 7;
      for (var guard = 0; guard < placed.length + 1; guard++) {
        var hit = placed.some(function (q) { return Math.abs(q.x - cx) < 90 && Math.abs(q.y - ly) < 28; });
        if (!hit) break;
        ly += 28;
      }
      placed.push({ x: cx, y: ly });
      svgWrapText(g, str(p.item.label), cx.toFixed(1), ly.toFixed(1), 18, 13, {
        "text-anchor": anchor,
        "font-size": 12,
        "class": "vb-scatter-label" + (hl ? " is-hl" : "")
      });
      svg.appendChild(g);
    });

    fig.appendChild(svg);
    // Key for bubble size, with the size figures' unit.
    var sizeFig = null;
    items.forEach(function (it) { if (!sizeFig && it.size_ref) sizeFig = figOf(str(it.size_ref)); });
    if (items.some(function (it) { return !!it.size_ref; })) {
      var unit = sizeFig ? str(sizeFig.unit) : "";
      var key = el("p", "muted vb-scatter-key", w1t("Kích thước bong bóng: quy mô", "Bubble size: scale") + (unit ? " (" + unit + ")" : ""));
      // The key shares the title's row, so the plot keeps the 16:9 height (UI round 4).
      var head = el("div", "vb-scatter-head");
      var titleNode = fig.firstChild && /\bchart-title\b/.test(str(fig.firstChild.className)) ? fig.firstChild : null;
      fig.insertBefore(head, fig.firstChild);
      if (titleNode) head.appendChild(titleNode);
      head.appendChild(key);
    }
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("matrix/scatter", function (b, ctx) {
    return ctx.role === "doc" ? matrixScatterDoc(b, ctx) : withPhoneList(matrixScatterBoard(b, ctx), b, ctx, matrixScatterDoc, false);
  });
