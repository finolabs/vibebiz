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
          if (scale.childNodes.length) scale.appendChild(document.createTextNode("; "));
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

  // Board v4 (part 1 mock matrix-scatter): an L-shaped plot (no frame fill) with a 1-2-5 grid numbered at every
  // line inside the author's bounds, the dividers dashed in ink with their values bold on the axes, quadrant
  // names quiet in the corners, bubbles by area (largest radius 30), the marked item in the accent with a
  // surface ring and the rest --mark-2 at low fill. Unit and period once in the head, so the axis titles drop a
  // trailing "(unit)". A wide block with at most three items puts each item's values beside the plot (columns
  // 9-12), estimates hatched; the bubble key uses the real sizes.
  function scatterAxisName(label, unit) {
    var s = str(label).trim();
    return unit ? s.replace(/\s*\([^()]*\)\s*$/, "") || s : s;
  }
  function matrixScatterBoard(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var figs = [], missing = [];
    var xAxis = isObj(b.x_axis) ? b.x_axis : {};
    var yAxis = isObj(b.y_axis) ? b.y_axis : {};
    var bound = function (ax, k) { var f = ax[k] ? useFig(ctx, str(ax[k])) : null; if (f) figs.push(f); return f; };
    var xMinF = bound(xAxis, "min_ref"), xMaxF = bound(xAxis, "max_ref"), yMinF = bound(yAxis, "min_ref"), yMaxF = bound(yAxis, "max_ref");
    var split = isObj(b.split) ? b.split : null;
    var splitXF = split && split.x_ref ? useFig(ctx, str(split.x_ref)) : null;
    var splitYF = split && split.y_ref ? useFig(ctx, str(split.y_ref)) : null;
    if (splitXF) figs.push(splitXF);
    if (splitYF) figs.push(splitYF);
    var pts = [], xVals = [], yVals = [], sVals = [], axisFigs = figs.slice(), sizeFigs = [];
    if (isNum(splitXF)) xVals.push(splitXF.value);
    if (isNum(splitYF)) yVals.push(splitYF.value);
    var rows = items.map(function (it) {
      var xf = useFig(ctx, str(it.x_ref)), yf = useFig(ctx, str(it.y_ref));
      var sf = it.size_ref ? useFig(ctx, str(it.size_ref)) : null;
      if (xf) { figs.push(xf); axisFigs.push(xf); }
      if (yf) { figs.push(yf); axisFigs.push(yf); }
      if (sf) { figs.push(sf); sizeFigs.push(sf); }
      if (!xf) missing.push(str(it.x_ref));
      if (!yf) missing.push(str(it.y_ref));
      if (it.size_ref && !sf) missing.push(str(it.size_ref));
      var row = { item: it, xf: xf, yf: yf, sf: sf };
      if (isNum(xf) && isNum(yf)) {
        xVals.push(xf.value); yVals.push(yf.value);
        if (isNum(sf)) sVals.push(sf.value);
        pts.push(row);
      }
      return row;
    });
    var unit = vcUnit(axisFigs);
    var sUnit = vcUnit(sizeFigs);
    var xDom = w1NiceDomain(xVals, false), yDom = w1NiceDomain(yVals, false);
    var xLo = isNum(xMinF) ? xMinF.value : xDom[0], xHi = isNum(xMaxF) ? xMaxF.value : xDom[1];
    var yLo = isNum(yMinF) ? yMinF.value : yDom[0], yHi = isNum(yMaxF) ? yMaxF.value : yDom[1];
    if (xHi <= xLo) xHi = xLo + 1;
    if (yHi <= yLo) yHi = yLo + 1;
    var sMax = sVals.length ? maxOf(sVals) : 0;
    var anyHl = items.some(function (it) { return it.highlight === true; });
    var side = !!ctx.wide && rows.length <= 3;

    var fig = el("figure", "vc-fig vb-scatter-wrap" + (side ? " has-side" : ""));
    var main = el("div", "vb-scatter-main");
    vcHead(main, b, unit, axisFigs);
    var W = side ? 704 : vcWidth(ctx), H = vcRoom(ctx);
    var LEFT = 64, RIGHT = W - 16, TOP = 40, BOTTOM = H - 56;
    var plotW = RIGHT - LEFT, plotH = BOTTOM - TOP;
    var px = function (v) { return LEFT + clamp((v - xLo) / (xHi - xLo), 0, 1) * plotW; };
    var py = function (v) { return BOTTOM - clamp((v - yLo) / (yHi - yLo), 0, 1) * plotH; };
    var RMAX = 30;
    var pr = function (sf) {
      if (isNum(sf)) return sMax > 0 ? Math.max(2, RMAX * Math.sqrt(Math.max(0, sf.value) / sMax)) : 14;
      return 8;
    };
    var xName = scatterAxisName(xAxis.label, unit), yName = scatterAxisName(yAxis.label, unit);
    var svg = vcSvg(W, H, [str(b.title), xName, yName].filter(Boolean).join(", ") + ": " + pts.map(function (p) {
      return str(p.item.label) + " " + figText(p.xf, true) + ", " + figText(p.yf, true) + (p.sf ? ", " + figText(p.sf, true) : "");
    }).join("; "));
    svg.setAttribute("class", "vc vb-scatter-svg");
    // Grid: every 1-2-5 line inside the bounds, numbered; the bounds themselves always.
    var ticks = function (lo, hi) {
      var out = vcTicks(lo, hi, 4).filter(function (v) { return v >= lo - 1e-9 && v <= hi + 1e-9; });
      if (out[0] !== lo) out.unshift(lo);
      if (out[out.length - 1] !== hi) out.push(hi);
      return out;
    };
    var sxv = isNum(splitXF) ? splitXF.value : null, syv = isNum(splitYF) ? splitYF.value : null;
    ticks(xLo, xHi).forEach(function (v) {
      var x = px(v);
      if (v !== xLo) vcLine(svg, x, TOP, x, BOTTOM, "vc-grid");
      if (sxv === null || Math.abs(px(sxv) - x) > 28) vcT(svg, x, BOTTOM + 20, "vc-tk", vcFmt(v), "middle");
    });
    ticks(yLo, yHi).forEach(function (v) {
      var y = py(v);
      if (v !== yLo) vcLine(svg, LEFT, y, RIGHT, y, "vc-grid");
      if (syv === null || Math.abs(py(syv) - y) > 14) vcT(svg, LEFT - 12, y + 4, "vc-tk", vcFmt(v), "end");
    });
    if (split) {
      var sx = sxv !== null ? px(sxv) : LEFT + plotW / 2, sy = syv !== null ? py(syv) : TOP + plotH / 2;
      vcLine(svg, sx, TOP, sx, BOTTOM, "vb-scatter-split");
      vcLine(svg, LEFT, sy, RIGHT, sy, "vb-scatter-split");
      if (sxv !== null) vcT(svg, sx, BOTTOM + 20, "vc-tk vb-scatter-th", vcFmt(sxv), "middle");
      if (syv !== null) vcT(svg, LEFT - 12, sy + 4, "vc-tk vb-scatter-th", vcFmt(syv), "end");
      var qLabs = arr(split.quadrant_labels);
      [[LEFT + 8, TOP + 20, "start"], [RIGHT - 8, TOP + 20, "end"], [LEFT + 8, BOTTOM - 8, "start"], [RIGHT - 8, BOTTOM - 8, "end"]]
        .forEach(function (pos, qi) { if (qLabs[qi]) vcT(svg, pos[0], pos[1], "vc-nt vb-scatter-qlabel", str(qLabs[qi]), pos[2]); });
    }
    vcLine(svg, LEFT, BOTTOM, RIGHT, BOTTOM, "vc-base");
    vcLine(svg, LEFT, TOP, LEFT, BOTTOM, "vc-base");
    if (yName) vcT(svg, 0, 16, "vc-l", yName);
    if (xName) vcT(svg, RIGHT, BOTTOM + 48, "vc-l", xName, "end");

    // Bubbles: the marked ones last, so they sit on top.
    var ordered = pts.filter(function (p) { return p.item.highlight !== true; }).concat(pts.filter(function (p) { return p.item.highlight === true; }));
    var discs = ordered.map(function (p) { return { x: px(p.xf.value), y: py(p.yf.value), r: pr(p.sf) }; });
    ordered.forEach(function (p, i) {
      var hl = anyHl && p.item.highlight === true, d = discs[i];
      var g = svgEl("g", { "class": "vb-scatter-point" + (hl ? " is-hl" : "") });
      var tn = svgEl("title", {});
      tn.textContent = str(p.item.label) + ": " + figText(p.xf, true) + ", " + figText(p.yf, true) +
        (p.sf ? " (" + figText(p.sf, true) + ")" : "") + (p.item.note ? "; " + str(p.item.note) : "");
      g.appendChild(tn);
      g.appendChild(svgEl("circle", { cx: d.x.toFixed(1), cy: d.y.toFixed(1), r: d.r.toFixed(1), "class": "vb-scatter-dot" + (hl ? " is-hl" : "") }));
      svg.appendChild(g);
    });
    // Names beside their bubble: left, then below, right, above; never over another bubble, a divider or a name.
    var boxes = [];
    var clash = function (bx) {
      if (bx.x0 < LEFT + 2 || bx.x1 > RIGHT - 2 || bx.y0 < TOP + 2 || bx.y1 > BOTTOM - 2) return true;
      if (split && ((bx.x0 < sx && bx.x1 > sx) || (bx.y0 < sy && bx.y1 > sy))) return true;
      if (discs.some(function (d) { return d.x + d.r > bx.x0 && d.x - d.r < bx.x1 && d.y + d.r > bx.y0 && d.y - d.r < bx.y1; })) return true;
      return boxes.some(function (o) { return o.x0 < bx.x1 && o.x1 > bx.x0 && o.y0 < bx.y1 && o.y1 > bx.y0; });
    };
    ordered.forEach(function (p, i) {
      var hl = anyHl && p.item.highlight === true, d = discs[i], name = str(p.item.label);
      var w = vcTW(name, 16, hl), gap = 10, est = !side && (isEstimate(p.xf) || isEstimate(p.yf));
      var tries = [[d.x - d.r - gap, d.y + 5, "end"], [d.x, d.y + d.r + 22, "middle"], [d.x + d.r + gap, d.y + 5, "start"], [d.x, d.y - d.r - 10, "middle"]];
      var pick = null;
      for (var k = 0; k < tries.length * 3 && !pick; k++) {
        var tr = tries[k % tries.length], dy = Math.floor(k / tries.length) * 24 * (tr[1] < d.y ? -1 : 1);
        var x0 = tr[2] === "end" ? tr[0] - w : (tr[2] === "middle" ? tr[0] - w / 2 : tr[0]);
        var bx = { x0: x0 - 2, x1: x0 + w + 2, y0: tr[1] + dy - 17, y1: tr[1] + dy + 6 };
        if (!clash(bx)) pick = [tr[0], tr[1] + dy, tr[2], bx];
      }
      if (!pick) { var t0 = tries[1]; pick = [t0[0], t0[1] + boxes.length * 24, t0[2], { x0: t0[0] - w / 2, x1: t0[0] + w / 2, y0: t0[1] - 17 + boxes.length * 24, y1: t0[1] + 6 + boxes.length * 24 }]; }
      boxes.push(pick[3]);
      vcT(svg, pick[0], pick[1], "vb-scatter-label" + (hl ? " is-hl" : ""), name, pick[2]);
      if (est) vcHz(svg, svg, pick[0], pick[1], w, pick[2]);
    });
    main.appendChild(svg);
    fig.appendChild(main);

    // The bubble key: one ring per distinct real size (at most three), with its value.
    var keyNode = null;
    if (sVals.length) {
      var seen = [], keyFigs = [];
      sizeFigs.forEach(function (f) { if (isNum(f) && seen.indexOf(f.value) < 0) { seen.push(f.value); keyFigs.push(f); } });
      keyFigs.sort(function (a, c) { return a.value - c.value; });
      if (keyFigs.length > 3) keyFigs = [keyFigs[0], keyFigs[Math.floor(keyFigs.length / 2)], keyFigs[keyFigs.length - 1]];
      keyNode = el("div", "vb-scatter-key");
      keyNode.appendChild(el("span", "vb-scatter-kl", w1t("Cỡ bóng", "Bubble size")));
      keyFigs.forEach(function (f) {
        var r = pr(f), d = Math.ceil(r * 2 + 4);
        var item = el("span", "vb-scatter-ki");
        var ks = svgEl("svg", { viewBox: "0 0 " + d + " " + d, "class": "vb-scatter-ring", "aria-hidden": "true", style: "--d: " + d });
        ks.appendChild(svgEl("circle", { cx: d / 2, cy: d / 2, r: r.toFixed(1), "class": "vb-scatter-kc" }));
        item.appendChild(ks);
        item.appendChild(document.createTextNode(figText(f, true)));
        keyNode.appendChild(item);
      });
    }
    if (side) {
      var aside = el("div", "vb-scatter-side");
      rows.forEach(function (row) {
        var hl = anyHl && row.item.highlight === true;
        var box = el("div", "vb-scatter-o" + (hl ? " is-hl" : ""));
        box.appendChild(el("p", "vb-scatter-nm", str(row.item.label)));
        if (row.item.note) box.appendChild(el("p", "vb-scatter-no", str(row.item.note)));
        var dl = el("dl", "vb-scatter-dl");
        [[xName || "X", row.xf, row.item.x_ref, unit], [yName || "Y", row.yf, row.item.y_ref, unit], [w1t("Cỡ bóng", "Bubble size"), row.sf, row.item.size_ref, null]].forEach(function (c) {
          if (!c[2]) return;
          var cell = el("div");
          cell.appendChild(el("dt", null, c[0]));
          var dd = el("dd");
          if (c[1]) {
            var v = el("span", "fig-inline", c[3] ? vcNum(c[1], c[3]) : figText(c[1], true));
            v.setAttribute("data-figure", str(c[2]));
            dd.appendChild(v);
            if (isEstimate(c[1])) dd.appendChild(estimateBadge());
          } else dd.appendChild(el("span", "missing", t("missingFigure", { id: str(c[2]) })));
          cell.appendChild(dd);
          dl.appendChild(cell);
        });
        box.appendChild(dl);
        aside.appendChild(box);
      });
      if (keyNode) aside.appendChild(keyNode);
      fig.appendChild(aside);
    } else if (keyNode) main.appendChild(keyNode);
    if (figs.some(isEstimate)) vcEstFlag(fig);
    missing.forEach(function (id) { if (!side) fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("matrix/scatter", function (b, ctx) {
    return ctx.role === "doc" ? matrixScatterDoc(b, ctx) : withPhoneList(matrixScatterBoard(b, ctx), b, ctx, matrixScatterDoc, false);
  });
