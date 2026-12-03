  // ---- Wave 1 rich layout blocks: matrix, chart (waterfall/hbar/stacked/range), flow (chevron/stage-gate/funnel) ----

  function w1t(vi, en) {
    return isVi ? vi : en;
  }

  function w1GapMark(gapVal, ctx) {
    var field = typeof gapVal === "string" ? gapVal : "";
    if (field && ctx.shownGaps && ctx.shownGaps.indexOf(field) < 0) ctx.shownGaps.push(field);
    return gapBadge(field);
  }

  function w1ChartNote(b, figs, ctx) {
    if (ctx.role !== "doc" && ctx.sources && str(b.source) && ctx.sources.indexOf(str(b.source)) < 0) {
      ctx.sources.push(str(b.source));
    }
    var cap = chartCaption(b.source, figs);
    var hasPeriod = figs.some(function (f) { return f && f.period; });
    if (!hasPeriod && b.period) {
      cap.appendChild(document.createTextNode("; " + t("periodLower") + ": " + str(b.period)));
    }
    return cap;
  }

  function w1CollectSources(figList, fallbackSource) {
    var seen = [];
    figList.forEach(function (f) {
      if (f && f.source && seen.indexOf(str(f.source)) < 0) seen.push(str(f.source));
    });
    if (!seen.length && fallbackSource) seen.push(str(fallbackSource));
    return seen.join("; ");
  }

  function w1CollectPeriods(figList, fallbackPeriod) {
    var seen = [];
    figList.forEach(function (f) {
      if (f && f.period && seen.indexOf(str(f.period)) < 0) seen.push(str(f.period));
    });
    if (!seen.length && fallbackPeriod) seen.push(str(fallbackPeriod));
    return seen.join(", ");
  }

  function w1ValSpan(ctx, id, short) {
    var f = useFig(ctx, str(id));
    if (!f) return { f: null, node: el("span", "missing", t("missingFigure", { id: str(id) })) };
    var wrap = document.createDocumentFragment();
    var val = el("span", "fig-inline", short ? figText(f, true) : formatValue(f));
    val.setAttribute("data-figure", str(id));
    wrap.appendChild(val);
    if (isEstimate(f)) wrap.appendChild(estimateBadge());
    return { f: f, node: wrap };
  }

  function w1NiceDomain(vals, includeZero) {
    var arrVals = vals.filter(function (v) { return typeof v === "number" && isFinite(v); });
    if (includeZero) arrVals.push(0);
    if (!arrVals.length) return [0, 1];
    var lo = minOf(arrVals);
    var hi = maxOf(arrVals);
    if (lo === hi) {
      var pad = Math.max(1, Math.abs(lo) * 0.2);
      return [lo - pad, hi + pad];
    }
    var span = hi - lo;
    return [lo - span * 0.08, hi + span * 0.14];
  }

  function w1ToneClass(tone, allowed, defTone) {
    var s = str(tone);
    return allowed.indexOf(s) >= 0 ? s : defTone;
  }

  // ---- 1. Matrix block (quadrant, scatter, heatmap) ----

  function matrixQuadrantDoc(b, ctx) {
    var box = el("div", "vb-matrix-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];
    if (isObj(b.x_axis) || isObj(b.y_axis)) {
      var parts = [];
      if (isObj(b.x_axis) && (b.x_axis.low || b.x_axis.high)) {
        parts.push("X: " + str(b.x_axis.low) + " → " + str(b.x_axis.high));
      }
      if (isObj(b.y_axis) && (b.y_axis.low || b.y_axis.high)) {
        parts.push("Y: " + str(b.y_axis.low) + " → " + str(b.y_axis.high));
      }
      if (parts.length) box.appendChild(el("p", "muted", parts.join(" · ")));
    }
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table", "vb-matrix-doc-table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, w1t("Góc phần tư", "Quadrant")));
    hr.appendChild(el("th", null, w1t("Nội dung", "Items")));
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    arr(b.quadrants).forEach(function (q) {
      if (!isObj(q)) return;
      var tr = el("tr");
      var tdLab = el("td");
      var labStrong = el("strong", null, str(q.label));
      tdLab.appendChild(labStrong);
      if (q.gap) {
        tdLab.appendChild(document.createTextNode(" "));
        tdLab.appendChild(w1GapMark(q.gap, ctx));
      }
      tr.appendChild(tdLab);
      var tdItems = el("td");
      var items = arr(q.items);
      if (!items.length) {
        tdItems.appendChild(q.gap ? w1GapMark(q.gap, ctx) : el("span", "muted", "—"));
      } else {
        var ul = el("ul", "list");
        items.forEach(function (it) {
          var o = isObj(it) ? it : { text: it };
          var li = el("li");
          if (o.ref) {
            var res = w1ValSpan(ctx, str(o.ref), false);
            figs.push(res.f);
            li.appendChild(res.node);
            if (o.text) li.appendChild(document.createTextNode(" · "));
          }
          if (o.text) li.appendChild(richText(o.text, ctx));
          if (o.gap) {
            li.appendChild(document.createTextNode(" "));
            li.appendChild(w1GapMark(o.gap, ctx));
          }
          if (!o.ref && !o.text && !o.gap) li.appendChild(gapBadge());
          ul.appendChild(li);
        });
        tdItems.appendChild(ul);
      }
      tr.appendChild(tdItems);
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function matrixQuadrantBoard(b, ctx) {
    var quads = arr(b.quadrants).filter(isObj);
    if (!quads.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-matrix-quad-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var hasY = isObj(b.y_axis) && (b.y_axis.low || b.y_axis.high);
    var hasX = isObj(b.x_axis) && (b.x_axis.low || b.x_axis.high);
    var frame = el("div", "vb-matrix-quad-frame" + (hasY ? " has-yaxis" : ""));
    if (hasY) {
      var ya = el("div", "vb-quad-yaxis");
      ya.appendChild(el("span", "vb-axis-end is-high", str(b.y_axis.high)));
      ya.appendChild(el("span", "vb-axis-end is-low", str(b.y_axis.low)));
      frame.appendChild(ya);
    }
    var main = el("div", "vb-quad-main");
    var grid = el("div", "vb-matrix-quad");
    var posClasses = ["is-tl", "is-tr", "is-bl", "is-br"];
    quads.slice(0, 4).forEach(function (q, idx) {
      var tone = w1ToneClass(q.tone, ["positive", "warning", "risk", "neutral"], "neutral");
      var card = el("div", "vb-quad-card is-tone-" + tone + " " + (posClasses[idx] || "") + (q.highlight === true ? " is-hl" : ""));
      var head = el("div", "vb-quad-head");
      head.appendChild(el("div", "vb-quad-label", str(q.label)));
      if (q.gap) head.appendChild(w1GapMark(q.gap, ctx));
      card.appendChild(head);
      // The quadrant's two axis ends; shown only when the cards stack on a phone.
      var coords = [hasY && idx < 4 ? str(idx < 2 ? b.y_axis.high : b.y_axis.low) : "",
        hasX && idx < 4 ? str(idx % 2 === 0 ? b.x_axis.low : b.x_axis.high) : ""].filter(Boolean);
      if (coords.length) card.appendChild(el("div", "vb-quad-coords", coords.join(" · ")));
      var items = arr(q.items);
      if (items.length) {
        var ul = el("ul", "vb-quad-items");
        items.forEach(function (it) {
          var o = isObj(it) ? it : { text: it };
          var li = el("li", "vb-quad-item" + (o.highlight === true ? " is-hl" : ""));
          if (o.icon) li.appendChild(icon(str(o.icon), "vb-quad-ico"));
          var body = el("span", "vb-quad-item-body");
          if (o.ref) {
            var res = w1ValSpan(ctx, str(o.ref), true);
            figs.push(res.f);
            body.appendChild(res.node);
            if (o.text) body.appendChild(document.createTextNode(" · "));
          }
          if (o.text) body.appendChild(richText(o.text, ctx));
          if (o.gap) {
            body.appendChild(document.createTextNode(" "));
            body.appendChild(w1GapMark(o.gap, ctx));
          }
          if (!o.ref && !o.text && !o.gap) body.appendChild(gapBadge());
          li.appendChild(body);
          ul.appendChild(li);
        });
        card.appendChild(ul);
      } else if (!q.gap) {
        card.appendChild(gapBadge());
      }
      grid.appendChild(card);
    });
    main.appendChild(grid);
    if (hasX) {
      var xa = el("div", "vb-quad-xaxis");
      xa.appendChild(el("span", "vb-axis-end is-low", str(b.x_axis.low)));
      xa.appendChild(el("span", "vb-axis-end is-high", str(b.x_axis.high)));
      main.appendChild(xa);
    }
    frame.appendChild(main);
    fig.appendChild(frame);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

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

  function matrixHeatmap(b, ctx) {
    var cols = arr(b.columns);
    var rows = arr(b.rows).filter(isObj);
    if (!cols.length || !rows.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-heatmap-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table", "vb-heatmap");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", "vb-hm-corner", str(b.corner)));
    cols.forEach(function (c) { hr.appendChild(el("th", null, str(c))); });
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    rows.forEach(function (row) {
      var tr = el("tr");
      var rth = el("th", "vb-hm-rowhead");
      rth.setAttribute("scope", "row");
      rth.appendChild(richText(row.label, ctx));
      tr.appendChild(rth);
      var cells = arr(row.cells);
      cols.forEach(function (_, ci) {
        var rawCell = cells[ci];
        var cell = isObj(rawCell) ? rawCell : (typeof rawCell === "string" || typeof rawCell === "number" ? { text: str(rawCell) } : null);
        var tone = cell ? w1ToneClass(cell.tone, ["strong", "medium", "low", "risk", "neutral"], "neutral") : "neutral";
        var td = el("td", "vb-hm-cell is-tone-" + tone);
        if (!cell || cell.gap === true) {
          td.appendChild(w1GapMark(cell && cell.gap, ctx));
        } else {
          var inner = el("div", "vb-hm-cell-inner");
          // The grade is also written as text, so colour never carries it alone.
          var gradeKey = { strong: "hmStrong", medium: "hmMedium", low: "hmLow", risk: "hmRisk" }[tone];
          if (cell.code) inner.appendChild(el("span", "vb-pill vb-pill-" + tone, str(cell.code)));
          else if (gradeKey) inner.appendChild(el("span", "vb-pill vb-pill-" + tone, t(gradeKey)));
          if (cell.ref) {
            var res = w1ValSpan(ctx, str(cell.ref), ctx.role !== "doc");
            figs.push(res.f);
            inner.appendChild(res.node);
          }
          if (cell.text) {
            var tx = el("span", "vb-hm-text");
            tx.appendChild(richText(cell.text, ctx));
            inner.appendChild(tx);
          }
          if (cell.gap) inner.appendChild(w1GapMark(cell.gap, ctx));
          if (!cell.code && !cell.ref && !cell.text && !cell.gap) inner.appendChild(gapBadge());
          td.appendChild(inner);
        }
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    fig.appendChild(tblWrap);
    // A RACI grid gets a short key for the letters it uses.
    var RACI = { R: w1t("người thực hiện", "responsible"), A: w1t("người chịu trách nhiệm cuối", "accountable"),
      C: w1t("người góp ý", "consulted"), I: w1t("người được báo", "informed") };
    var used = {};
    var raci = true;
    arr(b.rows).forEach(function (r) {
      if (!isObj(r)) return;
      arr(r.cells).forEach(function (cell) {
        if (!isObj(cell) || !str(cell.code)) return;
        str(cell.code).split(/[\/,\s]+/).filter(Boolean).forEach(function (k) {
          if (hasOwn.call(RACI, k)) used[k] = true; else raci = false;
        });
      });
    });
    var keys = ["R", "A", "C", "I"].filter(function (k) { return used[k]; });
    if (raci && keys.length) {
      fig.appendChild(el("p", "muted vb-hm-key", keys.map(function (k) { return k + ": " + RACI[k]; }).join(" · ")));
    }
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("matrix/quadrant", function (b, ctx) {
    return ctx.role === "doc" ? matrixQuadrantDoc(b, ctx) : matrixQuadrantBoard(b, ctx);
  });
  register("matrix/scatter", function (b, ctx) {
    return ctx.role === "doc" ? matrixScatterDoc(b, ctx) : withPhoneList(matrixScatterBoard(b, ctx), b, ctx, matrixScatterDoc, false);
  });
  register("matrix/heatmap", matrixHeatmap);

  // ---- 2. Chart extensions (waterfall, hbar, stacked, range) ----

  function chartDocTable(b, columns, rows, figs, ctx, cls) {
    var fig = el("figure", "chart vb-chart-doc" + (cls ? " " + cls : ""));
    addNote(fig, blockTitle(b));
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    columns.forEach(function (c) { hr.appendChild(isObj(c) ? el("th", c.cls, c.text) : el("th", null, c)); });
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    rows.forEach(function (row) {
      var tr = el("tr");
      if (row._hl) tr.className = "is-hl";
      row.cells.forEach(function (cell) {
        var td = el("td");
        if (cell && cell.cls) td.className = cell.cls;
        if (cell && cell.span > 1) td.setAttribute("colspan", String(cell.span));
        if (cell && cell.label) td.setAttribute("data-label", cell.label);
        if (cell && cell.node) td.appendChild(cell.node);
        else td.appendChild(richText(cell, ctx));
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    fig.appendChild(tblWrap);
    addNote(fig, w1ChartNote(b, figs, ctx));
    return fig;
  }

  function chartWaterfall(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var figs = [];
    if (tg) figs.push(tg.f);

    // The signed contribution is computed once and used by the bar, its label,
    // the accessible label and the tech table: a delta steps down when
    // sign is -1 or its figure is negative. An unknown figure makes the
    // running balance unknown until a known start or total resets it.
    // is-pos and is-neg mean good and bad, not up and down: with better "lower"
    // a decrease (or no change) is good and an increase is bad.
    var lowerIsBetter = b.better === "lower";
    var running = 0;
    var bars = [];
    var missing = [];
    items.forEach(function (it, idx) {
      var f = useFig(ctx, str(it.ref));
      figs.push(f);
      if (!f) missing.push(str(it.ref));
      var role = str(it.role) || (idx === 0 ? "start" : "delta");
      var known = isNum(f);
      var raw = known ? f.value : null;
      var y0 = null, y1 = null, tone = "total", signed = raw;
      if (role === "start") {
        y0 = 0; y1 = raw; running = raw; tone = "start";
      } else if (role === "total") {
        y0 = 0; y1 = known ? raw : running; running = y1; tone = "total";
      } else {
        signed = known ? (it.sign === -1 ? -Math.abs(raw) : raw) : null;
        y0 = running;
        y1 = running !== null && signed !== null ? running + signed : null;
        running = y1;
        tone = signed === null ? "gap" : ((lowerIsBetter ? signed <= 0 : signed >= 0) ? "pos" : "neg");
      }
      if (y1 === null) y0 = null;
      bars.push({ item: it, f: f, role: role, y0: y0, y1: y1, signed: signed, tone: tone });
    });
    // The shown value of a bar: a signed change for a delta, the figure otherwise.
    var barText = function (br, short) {
      if (!br.f || br.signed === null) return br.f ? figText(br.f, short) : t("gap");
      return br.role === "delta" ? deltaText(br.signed, br.f.unit, short) : figText(br.f, short);
    };
    // When a start or total is an estimate or assumption, every endpoint names its kind,
    // so a modelled end value never reads as an achieved one.
    var projEnd = function (f) { return !!f && (f.estimate === true || f.label === "assumed" || f.label === "estimate"); };
    var isEnd = function (br) { return br.role === "start" || br.role === "total"; };
    var labelEnds = bars.some(function (br) { return isEnd(br) && projEnd(br.f); });
    var endKind = function (br) {
      if (!labelEnds || !isEnd(br) || !br.f) return "";
      return projEnd(br.f) ? w1t("Dự kiến", "Projected") : w1t("Thực tế", "Actual");
    };

    if (ctx.role === "doc") {
      var roleText = function (r) {
        if (r === "start") return w1t("Điểm đầu", "Start");
        if (r === "total") return w1t("Tổng", "Total");
        return w1t("Biến động", "Delta");
      };
      var rows = bars.map(function (br) {
        var valNode = document.createDocumentFragment();
        if (br.f) {
          var vs = el("span", "fig-inline", barText(br, false));
          vs.setAttribute("data-figure", str(br.item.ref));
          valNode.appendChild(vs);
          if (endKind(br)) valNode.appendChild(el("span", "vb-wf-kind", endKind(br)));
          if (isEstimate(br.f)) valNode.appendChild(estimateBadge());
        } else {
          valNode.appendChild(el("span", "missing", t("missingFigure", { id: str(br.item.ref) })));
        }
        var unit = br.f && br.f.unit ? (br.f.unit === "%" ? "%" : " " + str(br.f.unit)) : "";
        var cumNode = br.y1 === null ? gapBadge() : document.createTextNode(formatPlain({ value: br.y1 }) + unit);
        return {
          _hl: br.item.highlight === true,
          cells: [
            str(br.item.label),
            roleText(br.role),
            { cls: "num-cell", node: valNode },
            { cls: "num-cell", node: cumNode },
            w1CollectSources([br.f], b.source),
            w1CollectPeriods([br.f], b.period)
          ]
        };
      });
      if (tg) {
        var tgNode = document.createDocumentFragment();
        tgNode.appendChild(document.createTextNode(tg.f ? formatValue(tg.f) : t("missingFigure", { id: tg.id })));
        if (isEstimate(tg.f)) tgNode.appendChild(estimateBadge());
        rows.push({
          _hl: false,
          cells: [tg.label || t("target"), t("target"), { cls: "num-cell", node: tgNode }, "—", w1CollectSources([tg.f], b.source), w1CollectPeriods([tg.f], b.period)]
        });
      }
      return chartDocTable(b, [
        w1t("Khoản mục", "Item"), w1t("Vai trò", "Role"), t("colValue"),
        w1t("Lũy kế", "Cumulative"), t("source"), t("period")
      ], rows, figs, ctx, "vb-wf-doc");
    }

    var fig = el("figure", "chart vb-wf-wrap");
    addNote(fig, blockTitle(b));
    var domVals = [0];
    bars.forEach(function (br) { if (br.y1 !== null) domVals.push(br.y0, br.y1); });
    if (tv !== null) domVals.push(tv);
    var dom = w1NiceDomain(domVals, true);
    var lo = dom[0], hi = dom[1];

    var n = bars.length;
    var rightPad = tv !== null ? 138 : 28;
    var W = Math.max(ctx.wide ? 1000 : 540, n * 86 + 36 + rightPad);  // a hero-full bridge spans the body (UI round 9)
    var H = 300, LEFT = 28, RIGHT = W - rightPad, TOP = 34, BOTTOM = 236;
    var plotW = RIGHT - LEFT, plotH = BOTTOM - TOP;
    var py = function (v) { return TOP + (1 - (v - lo) / (hi - lo)) * plotH; };
    var slotW = plotW / Math.max(1, n);
    var barW = Math.min(ctx.wide ? 96 : 54, slotW * 0.58);

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-wf-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + bars.map(function (br) {
      return str(br.item.label) + " " + barText(br, false);
    }).join(", "));

    var zeroY = py(0);
    svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: zeroY.toFixed(1), y2: zeroY.toFixed(1), "class": "vb-chart-axis" }));

    if (tv !== null) {
      var ty = py(tv);
      svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: ty.toFixed(1), y2: ty.toFixed(1), "class": "vb-chart-target" }));
      svgWrapText(svg, targetText(tg), RIGHT + 8, ty - 2, 17, 13, {
        "text-anchor": "start", "font-size": 11.5, "class": "vb-chart-target-label"
      });
    }

    bars.forEach(function (br, i) {
      var cx = LEFT + (i + 0.5) * slotW;
      var bx = cx - barW / 2;
      var known = br.y1 !== null;
      var topY = known ? py(Math.max(br.y0, br.y1)) : zeroY;
      var botY = known ? py(Math.min(br.y0, br.y1)) : zeroY;
      var bh = Math.max(3, botY - topY);

      if (i > 0 && known && bars[i - 1].y1 !== null && (br.role === "delta" || br.role === "total")) {
        var prevEndY = py(bars[i - 1].y1);
        var prevRightX = LEFT + (i - 0.5) * slotW + barW / 2;
        svg.appendChild(svgEl("line", {
          x1: prevRightX.toFixed(1), x2: bx.toFixed(1),
          y1: prevEndY.toFixed(1), y2: prevEndY.toFixed(1),
          "class": "vb-wf-conn"
        }));
      }

      // A step whose position is unknown draws no bar, only its label.
      if (known) {
        svg.appendChild(svgEl("rect", {
          x: bx.toFixed(1), y: topY.toFixed(1), width: barW.toFixed(1), height: bh.toFixed(1), rx: 4,
          "class": "vb-wf-bar is-" + br.tone + (br.item.highlight === true ? " is-hl" : "")
        }));
      }

      var goDown = known && br.y1 < br.y0;
      var valY = goDown ? botY + 15 : topY - 7;
      // Keep the label off the dashed target line.
      if (tv !== null && ty >= valY - 11 && ty <= valY + 3) valY = goDown ? ty + 14 : ty - 5;
      var valNode = svgEl("text", {
        x: cx.toFixed(1), y: valY.toFixed(1),
        "text-anchor": "middle", "font-size": 12,
        "class": "vb-chart-val is-" + (known ? br.tone : "gap")
      });
      valNode.textContent = barText(br, true);
      svg.appendChild(valNode);
      var kindText = known ? endKind(br) : "";
      if (kindText) {
        // Inside the bar's foot when it has room, else just above the value.
        var inBar = bh >= 34;
        var kind = svgEl("text", {
          x: cx.toFixed(1), y: (inBar ? botY - 9 : valY - 15).toFixed(1),
          "text-anchor": "middle", "font-size": 11.5,
          "class": "vb-wf-kind" + (inBar ? " is-in" : "")
        });
        kind.textContent = kindText;
        svg.appendChild(kind);
      }

      svgWrapText(svg, str(br.item.label), cx.toFixed(1), BOTTOM + 22, 14, 14, {
        "text-anchor": "middle", "font-size": 12, "class": "vb-chart-xlab"
      });
    });

    fig.appendChild(svg);
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    addNote(fig, w1ChartNote(b, figs, ctx));
    return fig;
  }

  function chartHbar(b, ctx) {
    var rawItems = figItems(b);
    if (!rawItems.length) return fallbackBlock(b, ctx);
    var sortMode = str(b.sort) || "none";
    var items = rawItems.slice();
    if (sortMode === "desc" || sortMode === "asc") {
      items.sort(function (a, c) {
        var fa = figOf(str(a.ref)), fc = figOf(str(c.ref));
        var va = isNum(fa) ? fa.value : -Infinity;
        var vc = isNum(fc) ? fc.value : -Infinity;
        if (va === -Infinity && vc === -Infinity) return 0;
        if (va === -Infinity) return 1;
        if (vc === -Infinity) return -1;
        return sortMode === "desc" ? vc - va : va - vc;
      });
    }

    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var figs = [];
    if (tg) figs.push(tg.f);
    var missing = [];
    var rowsData = items.map(function (it) {
      var f = useFig(ctx, str(it.ref));
      figs.push(f);
      if (!f) missing.push(str(it.ref));
      return { item: it, f: f, label: str(it.label || it.caption || it.ref) };
    });

    if (ctx.role === "doc") {
      var rows = rowsData.map(function (rd) {
        var res = w1ValSpan(ctx, str(rd.item.ref), false);
        return {
          _hl: rd.item.highlight === true,
          cells: [
            rd.label,
            { cls: "num-cell", node: res.node },
            w1CollectSources([rd.f], b.source),
            w1CollectPeriods([rd.f], b.period)
          ]
        };
      });
      if (tg) {
        var tgNode = document.createDocumentFragment();
        tgNode.appendChild(document.createTextNode(tg.f ? formatValue(tg.f) : t("missingFigure", { id: tg.id })));
        if (isEstimate(tg.f)) tgNode.appendChild(estimateBadge());
        rows.push({
          _hl: false,
          cells: [tg.label || t("target"), { cls: "num-cell", node: tgNode }, w1CollectSources([tg.f], b.source), w1CollectPeriods([tg.f], b.period)]
        });
      }
      return chartDocTable(b, [w1t("Hạng mục", "Item"), t("colValue"), t("source"), t("period")], rows, figs, ctx);
    }

    var fig = el("figure", "chart vb-hbar-wrap");
    addNote(fig, blockTitle(b));
    var vals = [0];
    rowsData.forEach(function (rd) { if (isNum(rd.f)) vals.push(rd.f.value); });
    if (tv !== null) vals.push(tv);
    var lo = minOf(vals);
    var hi = maxOf(vals);
    if (hi === lo) hi = lo + 1;
    if (hi > 0) hi = hi * 1.18;

    // Values sit in their own lane right of the plot, so a target guide never crosses one (UI round 6).
    var W = 560, LEFT = 196, RIGHT = 448, TOP = tg ? 30 : 12, ROW_H = 42, BOT = 16;
    var H = TOP + rowsData.length * ROW_H + BOT;
    var plotW = RIGHT - LEFT;
    var px = function (v) { return LEFT + ((v - lo) / (hi - lo)) * plotW; };
    var zeroX = px(0);

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-hbar-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + rowsData.map(function (rd) {
      return rd.label + " " + (rd.f ? formatValue(rd.f) : "");
    }).join(", "));

    svg.appendChild(svgEl("line", { x1: zeroX.toFixed(1), x2: zeroX.toFixed(1), y1: TOP, y2: H - BOT, "class": "vb-chart-axis" }));

    if (tv !== null) {
      var tx = px(tv);
      svg.appendChild(svgEl("line", { x1: tx.toFixed(1), x2: tx.toFixed(1), y1: TOP - 8, y2: H - BOT, "class": "vb-chart-target" }));
      var tLab = svgEl("text", { x: tx.toFixed(1), y: 16, "text-anchor": tx > RIGHT - 70 ? "end" : "middle", "font-size": 12, "class": "vb-chart-target-label" });
      tLab.textContent = targetText(tg);
      svg.appendChild(tLab);
    }

    var anyHl = rowsData.some(function (rd) { return rd.item.highlight === true; });
    rowsData.forEach(function (rd, i) {
      var cy = TOP + i * ROW_H + ROW_H / 2;
      var hl = !anyHl || rd.item.highlight === true;
      svgWrapText(svg, rd.label, LEFT - 12, cy + 4, 24, 14, {
        "text-anchor": "end", "font-size": 12,
        "class": "vb-hbar-label" + (hl ? " is-hl" : "")
      });
      if (isNum(rd.f)) {
        var vx = px(rd.f.value);
        var bx = Math.min(zeroX, vx);
        var bw = Math.max(3, Math.abs(vx - zeroX));
        svg.appendChild(svgEl("rect", {
          x: bx.toFixed(1), y: (cy - 11).toFixed(1), width: bw.toFixed(1), height: 22, rx: 4,
          "class": "vb-hbar-fill" + (hl ? " is-hl" : "") + (rd.f.value < 0 ? " is-neg" : "")
        }));
        var valNode = svgEl("text", {
          x: (RIGHT + 10).toFixed(1), y: (cy + 4).toFixed(1),
          "text-anchor": "start", "font-size": 13,
          "class": "vb-chart-val vb-val-lane" + (hl ? " is-hl" : "")
        });
        valNode.textContent = figText(rd.f, true);
        svg.appendChild(valNode);
      }
    });

    fig.appendChild(svg);
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    addNote(fig, w1ChartNote(b, figs, ctx));
    return fig;
  }

  // The one-colour ramp has five tones; a stack with more series is drawn as its table in both views.
  var W1_STACK_SERIES = 5;
  function stackedAsTable(b) { return str(b.kind) === "stacked" && arr(b.series).filter(isObj).length > W1_STACK_SERIES; }

  // An upper bound of a bold label's width, in ems, over the system faces the exports use. Only the
  // characters of Vietnamese and English labels are measured; any other (CJK, fullwidth) has no bound.
  function w1BoldEms(text) {
    if (/[^\u0000-\u007f\u00a0-\u024f\u0300-\u036f\u1e00-\u1eff\u2009\u2010-\u2015\u202f\u2212\u20ab\u20ac]/.test(text)) return Infinity;
    var w = 0;
    for (var i = 0; i < text.length; i++) {
      var c = text.charAt(i);
      w += /[\s.,:;'|]/.test(c) ? 0.34 : /[iljtrfI()\-]/.test(c) ? 0.47 : /[mwMW%@]/.test(c) ? 1.1 : /[0-9a-z\u00df-\u00ff\u0111]/.test(c) || c !== c.toUpperCase() ? 0.67 : 0.8;
    }
    return w;
  }

  function chartStacked(b, ctx) {
    var series = arr(b.series).filter(isObj);
    var cats = arr(b.categories).filter(isObj);
    if (!series.length || !cats.length) return fallbackBlock(b, ctx);
    var isPct = b.mode === "percent";
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var figs = [];
    if (tg) figs.push(tg.f);
    var missing = [];

    // Absolute mode stacks positive amounts up and negative ones down from zero
    // and labels the signed net; percent mode shares only non-negative amounts
    // (the package check rejects a negative one there).
    var catRows = cats.map(function (c) {
      var refs = arr(c.refs);
      var vals = [];
      var sum = 0, pos = 0, neg = 0, whole = true;
      series.forEach(function (_, si) {
        var id = str(refs[si]);
        var f = id ? useFig(ctx, id) : null;
        figs.push(f);
        if (id && !f) { missing.push(id); whole = false; }
        var v = isNum(f) ? (isPct ? Math.max(0, f.value) : f.value) : 0;
        vals.push({ id: id, f: f, v: v });
        sum += v;
        if (v > 0) pos += v; else neg += v;
      });
      return { label: str(c.label), vals: vals, sum: sum, pos: pos, neg: neg, base: whole ? sum : 0 };  // base: what a share is of; a missing part leaves it unknown
    });

    if (ctx.role === "doc" || stackedAsTable(b)) {
      var cellText = function (f) { return ctx.role === "doc" ? formatValue(f) : figText(f, true); };
      // The board's table and its phone cards keep a warning or risk series' status, as its colour and a word.
      var marked = stackedAsTable(b) && (ctx.role !== "doc" || ctx.phone);
      var statusOf = function (s) {
        if (!marked || (s.tone !== "warning" && s.tone !== "risk")) return "";
        return s.tone;
      };
      var cols = [w1t("Nhóm", "Category")].concat(series.map(function (s) {
        var st = statusOf(s);
        if (!st) return str(s.label);
        return { cls: "vb-status-" + st, text: str(s.label) + " · " + (st === "risk" ? w1t("Rủi ro", "Risk") : w1t("Cảnh báo", "Warning")) };
      }));
      if (!isPct) cols.push(w1t("Tổng", "Total"));
      var rows = catRows.map(function (cr) {
        var cells = [cr.label];
        cr.vals.forEach(function (entry, si) {
          var frag = document.createDocumentFragment();
          if (entry.f) {
            var txt = cellText(entry.f);
            if (isPct && cr.base > 0) txt += " (" + w1ShareText((entry.v / cr.base) * 100) + ")";
            frag.appendChild(document.createTextNode(txt));
            if (isEstimate(entry.f)) frag.appendChild(estimateBadge());
          } else {
            frag.appendChild(el("span", "missing", t("missingFigure", { id: entry.id })));
          }
          var st = statusOf(series[si]);
          cells.push({ cls: "num-cell" + (st ? " vb-status-" + st : ""), node: frag });
        });
        if (!isPct) {
          var firstF = cr.vals.find(function (e) { return !!e.f; });
          var unit = firstF && firstF.f.unit ? (firstF.f.unit === "%" ? "%" : " " + str(firstF.f.unit)) : "";
          cells.push({ cls: "num-cell", node: document.createTextNode(formatPlain({ value: cr.sum }) + unit) });
        }
        return { _hl: false, cells: cells };
      });
      if (tg) {
        var tgNode = document.createDocumentFragment();
        tgNode.appendChild(document.createTextNode(tg.f ? cellText(tg.f) : t("missingFigure", { id: tg.id })));
        if (isEstimate(tg.f)) tgNode.appendChild(estimateBadge());
        var tgCell = { cls: "num-cell", node: tgNode };
        // On the slide the target is the whole chart's: one value across the series, named for itself on a phone card.
        if (marked) { tgCell.cls += " vb-span-all"; tgCell.span = cols.length - 1; tgCell.label = w1t("Giá trị", "Value"); }
        var tgCells = [tg.label || t("target"), tgCell];
        while (!marked && tgCells.length < cols.length) tgCells.push("—");
        rows.push({ _hl: false, cells: tgCells });
      }
      return chartDocTable(b, cols, rows, figs, ctx);
    }

    // Each series' classes: its place, then a tone of the one colour, or the status its author gave it.
    var isStatus = function (s) { return s.tone === "warning" || s.tone === "risk"; };
    var plain = series.filter(function (s) { return !isStatus(s); });
    var serCls = series.map(function (s, si) {
      return "is-s" + (si % 5) + " vb-tone " + (isStatus(s) ? "is-tone-" + s.tone : "vb-t" + seriesTone(plain.indexOf(s), plain.length));
    });

    var fig = el("figure", "chart vb-stacked-wrap");
    addNote(fig, blockTitle(b));

    var legend = el("div", "vb-chart-legend");
    series.forEach(function (s, si) {
      var item = el("span", "vb-legend-item");
      var sw = el("span", "vb-legend-swatch " + serCls[si]);
      item.appendChild(sw);
      item.appendChild(document.createTextNode(str(s.label)));
      legend.appendChild(item);
    });
    fig.appendChild(legend);

    var tops = catRows.map(function (c) { return c.pos; }).concat(tv !== null ? [tv] : []);
    var bottoms = catRows.map(function (c) { return c.neg; }).concat(tv !== null ? [tv] : []);
    var maxTotal = isPct ? 100 : Math.max(0, maxOf(tops)) * 1.15;
    var minTotal = isPct ? 0 : Math.min(0, minOf(bottoms)) * 1.15;
    if (maxTotal - minTotal <= 0) maxTotal = minTotal + 1;

    var W = Math.max(520, catRows.length * 96 + 64);
    var H = 290, LEFT = 32, RIGHT = W - 28, TOP = 30, BOTTOM = 232;
    var plotW = RIGHT - LEFT, plotH = BOTTOM - TOP;
    var py = function (v) { return TOP + (1 - clamp((v - minTotal) / (maxTotal - minTotal), 0, 1)) * plotH; };
    var zeroY = py(0);
    var slotW = plotW / Math.max(1, catRows.length);
    var barW = Math.min(64, slotW * 0.56);

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-stacked-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + catRows.map(function (c) { return c.label; }).join(", "));

    svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: zeroY.toFixed(1), y2: zeroY.toFixed(1), "class": "vb-chart-axis" }));

    if (tv !== null && !isPct) {
      var ty = py(tv);
      svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: ty.toFixed(1), y2: ty.toFixed(1), "class": "vb-chart-target" }));
      var tLab = svgEl("text", { x: RIGHT, y: (ty - 6).toFixed(1), "text-anchor": "end", "font-size": 12, "class": "vb-chart-target-label" });
      tLab.textContent = targetText(tg);
      svg.appendChild(tLab);
    }

    var unfit = [];  // a category with a label wider than its bar: every value not written in the bar is listed below
    catRows.forEach(function (cr, ci) {
      var left = [], wide = false;
      var cx = LEFT + (ci + 0.5) * slotW;
      var bx = cx - barW / 2;
      var posAcc = 0, negAcc = 0;
      cr.vals.forEach(function (entry, si) {
        var segVal = isPct ? (cr.base > 0 ? (entry.v / cr.base) * 100 : 0) : entry.v;
        var from = segVal >= 0 ? posAcc : negAcc;
        var yA = py(from), yB = py(from + segVal);
        var yTop = Math.min(yA, yB);
        var sh = Math.abs(yA - yB);
        if (segVal >= 0) posAcc += segVal; else negAcc += segVal;
        if (sh <= 0) return;
        // A segment of half a unit or more gives up up to a quarter unit at each end (never more
        // than a quarter of its height), so a strip of the surface separates it from its
        // neighbours and at least half its fill stays; a thinner one keeps all of its fill.
        var gap = sh >= 0.5 ? Math.min(0.25, sh / 4) : 0;
        svg.appendChild(svgEl("rect", {
          x: bx.toFixed(1), y: (yTop + gap).toFixed(2), width: barW.toFixed(1), height: (sh - 2 * gap).toFixed(2),
          "class": "vb-stacked-seg " + serCls[si]
        }));
        var lbl = isPct ? w1ShareText(segVal) : (entry.f ? figText(entry.f, true) : "");
        if (!lbl) return;
        var fits = w1BoldEms(lbl) * 11 <= barW - 2;
        if (sh < 18 || !fits) {
          var parts = isPct ? { num: lbl, rest: "" } : figParts(entry.f, true);
          left.push({ name: str(series[si].label), num: parts.num, rest: parts.rest });
          if (!fits && sh >= 18) wide = true;
          return;
        }
        var txt = svgEl("text", {
          x: cx.toFixed(1), y: (yTop + sh / 2 + 4).toFixed(1),
          "text-anchor": "middle", "font-size": 11,
          "class": "vb-stacked-seglab " + serCls[si]
        });
        txt.textContent = lbl;
        svg.appendChild(txt);
      });
      if (wide) {
        // A unit every value shares is written once, after the last one.
        var same = left.every(function (v) { return v.rest === left[0].rest; });
        unfit.push(cr.label + ": " + left.map(function (v, vi) {
          return v.name + " " + v.num + (v.rest && (!same || vi === left.length - 1) ? " " + v.rest : "");
        }).join(" · "));
      }
      if (!isPct) {
        var firstF = cr.vals.find(function (e) { return !!e.f; });
        var totText = formatPlain({ value: cr.sum }) + (firstF && firstF.f.unit ? (firstF.f.unit === "%" ? "%" : " " + str(firstF.f.unit)) : "");
        var totNode = svgEl("text", { x: cx.toFixed(1), y: (py(posAcc) - 7).toFixed(1), "text-anchor": "middle", "font-size": 12, "class": "vb-chart-val" });
        totNode.textContent = totText;
        svg.appendChild(totNode);
      }
      // The name uses its column's width (about 7 units a character at 12px); the full name stays in a title.
      var xlab = svgWrapText(svg, cr.label, cx.toFixed(1), BOTTOM + 20, Math.max(10, Math.floor(slotW / 7)), 14, {
        "text-anchor": "middle", "font-size": 12, "class": "vb-chart-xlab"
      });
      var xtitle = svgEl("title", {});
      xtitle.textContent = str(cr.label);
      xlab.appendChild(xtitle);
    });

    fig.appendChild(svg);
    if (unfit.length) {
      var vals = el("div", "vb-chart-legend vb-stacked-vals");
      unfit.forEach(function (line) { vals.appendChild(el("span", null, line)); });
      fig.appendChild(vals);
    }
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    addNote(fig, w1ChartNote(b, figs, ctx));
    return fig;
  }

  // A share as a whole percent, keeping one decimal when rounding would show 0% or 100% for a part
  // that is neither (99.5 reads "99,5%", not "100%").
  function w1ShareText(v) {
    var r = Math.round(v);
    var keep = (r === 0 && v > 0) || (r === 100 && v < 100);
    return formatPlain({ value: keep ? Math.round(v * 10) / 10 : r }) + "%";
  }

  function chartRange(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var figs = [];
    if (tg) figs.push(tg.f);
    var missing = [];
    var hasBase = items.some(function (it) { return !!it.base_ref; });

    var rowsData = items.map(function (it) {
      var lf = useFig(ctx, str(it.low_ref));
      var bf = it.base_ref ? useFig(ctx, str(it.base_ref)) : null;
      var hf = useFig(ctx, str(it.high_ref));
      figs.push(lf, hf);
      if (bf) figs.push(bf);
      if (!lf) missing.push(str(it.low_ref));
      if (it.base_ref && !bf) missing.push(str(it.base_ref));
      if (!hf) missing.push(str(it.high_ref));
      return { item: it, lf: lf, bf: bf, hf: hf, bad: isNum(lf) && isNum(hf) && lf.value > hf.value };
    });
    // A range whose low figure is above its high one is not drawn; both views say so.
    var badNotes = function (parent) {
      rowsData.forEach(function (rd) {
        if (rd.bad) parent.appendChild(el("p", "missing", str(rd.item.label) + ": " + t("invalidRange")));
      });
    };

    if (ctx.role === "doc") {
      var cols = [w1t("Biến số", "Item"), w1t("Thấp", "Low")];
      if (hasBase) cols.push(w1t("Cơ sở", "Base"));
      cols.push(w1t("Cao", "High"), t("source"), t("period"));
      var rows = rowsData.map(function (rd) {
        var rLow = w1ValSpan(ctx, str(rd.item.low_ref), false);
        var rHigh = w1ValSpan(ctx, str(rd.item.high_ref), false);
        var cells = [str(rd.item.label), { cls: "num-cell", node: rLow.node }];
        if (hasBase) {
          if (rd.item.base_ref) {
            var rBase = w1ValSpan(ctx, str(rd.item.base_ref), false);
            cells.push({ cls: "num-cell", node: rBase.node });
          } else {
            cells.push("—");
          }
        }
        var rowFigs = rd.bf ? [rd.lf, rd.bf, rd.hf] : [rd.lf, rd.hf];
        cells.push({ cls: "num-cell", node: rHigh.node }, w1CollectSources(rowFigs, b.source), w1CollectPeriods(rowFigs, b.period));
        return { _hl: rd.item.highlight === true, cells: cells };
      });
      if (tg) {
        var tgNode = document.createDocumentFragment();
        tgNode.appendChild(document.createTextNode(tg.f ? formatValue(tg.f) : t("missingFigure", { id: tg.id })));
        if (isEstimate(tg.f)) tgNode.appendChild(estimateBadge());
        // The limit is one value, not a low end: it spans the value columns under its own label.
        var tgCells = [tg.label || t("target"),
          { cls: "num-cell", node: tgNode, span: hasBase ? 3 : 2, label: w1t("Giá trị", "Value") }];
        tgCells.push(w1CollectSources([tg.f], b.source), w1CollectPeriods([tg.f], b.period));
        rows.push({ _hl: false, cells: tgCells });
      }
      var docFig = chartDocTable(b, cols, rows, figs, ctx);
      badNotes(docFig);
      return docFig;
    }

    var fig = el("figure", "chart vb-range-wrap");
    addNote(fig, blockTitle(b));
    var vals = [];
    rowsData.forEach(function (rd) {
      if (isNum(rd.lf)) vals.push(rd.lf.value);
      if (isNum(rd.bf)) vals.push(rd.bf.value);
      if (isNum(rd.hf)) vals.push(rd.hf.value);
    });
    if (tv !== null) vals.push(tv);
    var dom = w1NiceDomain(vals, false);
    var lo = dom[0], hi = dom[1];

    var W = 560, LEFT = 200, RIGHT = 504, TOP = tg ? 30 : 14, ROW_H = 46, BOT = 18;
    var H = TOP + rowsData.length * ROW_H + BOT;
    var plotW = RIGHT - LEFT;
    var px = function (v) { return LEFT + clamp((v - lo) / (hi - lo), 0, 1) * plotW; };

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-range-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + rowsData.map(function (rd) {
      return str(rd.item.label) + " " + (rd.lf ? formatValue(rd.lf) : "?") + "–" + (rd.hf ? formatValue(rd.hf) : "?");
    }).join(", "));

    if (lo <= 0 && hi >= 0) {
      var zx = px(0);
      svg.appendChild(svgEl("line", { x1: zx.toFixed(1), x2: zx.toFixed(1), y1: TOP, y2: H - BOT, "class": "vb-chart-axis" }));
    }
    if (tv !== null) {
      var tx = px(tv);
      svg.appendChild(svgEl("line", { x1: tx.toFixed(1), x2: tx.toFixed(1), y1: TOP - 8, y2: H - BOT, "class": "vb-chart-target" }));
      var tLab = svgEl("text", { x: tx.toFixed(1), y: 16, "text-anchor": tx > RIGHT - 70 ? "end" : "middle", "font-size": 12, "class": "vb-chart-target-label" });
      tLab.textContent = targetText(tg);
      svg.appendChild(tLab);
    }

    var anyHl = rowsData.some(function (rd) { return rd.item.highlight === true; });
    rowsData.forEach(function (rd, i) {
      var cy = TOP + i * ROW_H + ROW_H / 2;
      var hl = !anyHl || rd.item.highlight === true;
      svgWrapText(svg, str(rd.item.label), LEFT - 12, cy + 4, 24, 14, {
        "text-anchor": "end", "font-size": 12, "class": "vb-hbar-label" + (hl ? " is-hl" : "")
      });
      svg.appendChild(svgEl("line", { x1: LEFT, x2: RIGHT, y1: cy.toFixed(1), y2: cy.toFixed(1), "class": "vb-range-track" }));
      if (isNum(rd.lf) && isNum(rd.hf) && !rd.bad) {
        var x1 = px(rd.lf.value);
        var x2 = px(rd.hf.value);
        svg.appendChild(svgEl("rect", {
          x: x1.toFixed(1), y: (cy - 7).toFixed(1), width: Math.max(4, x2 - x1).toFixed(1), height: 14, rx: 7,
          "class": "vb-range-bar" + (hl ? " is-hl" : "")
        }));
        svg.appendChild(svgEl("circle", { cx: x1.toFixed(1), cy: cy.toFixed(1), r: 4.5, "class": "vb-range-end" + (hl ? " is-hl" : "") }));
        svg.appendChild(svgEl("circle", { cx: x2.toFixed(1), cy: cy.toFixed(1), r: 4.5, "class": "vb-range-end" + (hl ? " is-hl" : "") }));
        var loTxt = svgEl("text", { x: (x1 - 6).toFixed(1), y: (cy - 10).toFixed(1), "text-anchor": x1 < LEFT + 44 ? "start" : "end", "font-size": 11, "class": "vb-range-num" });
        loTxt.textContent = figText(rd.lf, true);
        svg.appendChild(loTxt);
        // An end label that would run across the limit guide moves to the bar's side of it (UI round 4).
        var hiLabel = figText(rd.hf, true);
        var hiW = hiLabel.length * 11 * 0.62;
        var crossesGuide = tx !== undefined && tx >= x2 && tx <= x2 + 6 + hiW + 4;
        var hiEnd = x2 > RIGHT - 44 || crossesGuide;
        var hiX = crossesGuide ? Math.min(x2 + 4, tx - 5) : (x2 + 6);
        // On a bar narrower than the label, that would reach the low label: take a line below the bar (review round 9 F4).
        var hiY = crossesGuide && x2 - x1 < hiW ? cy + 20 : cy - 10;
        var hiTxt = svgEl("text", { x: hiX.toFixed(1), y: hiY.toFixed(1), "text-anchor": hiEnd ? "end" : "start", "font-size": 11, "class": "vb-range-num" });
        hiTxt.textContent = hiLabel;
        svg.appendChild(hiTxt);
      }
      if (isNum(rd.bf)) {
        var bx = px(rd.bf.value);
        var dPath = "M" + bx.toFixed(1) + " " + (cy - 7).toFixed(1) + " L" + (bx + 6).toFixed(1) + " " + cy.toFixed(1) + " L" + bx.toFixed(1) + " " + (cy + 7).toFixed(1) + " L" + (bx - 6).toFixed(1) + " " + cy.toFixed(1) + " Z";
        svg.appendChild(svgEl("path", { d: dPath, "class": "vb-range-base" }));
        var bTxt = svgEl("text", { x: bx.toFixed(1), y: (cy + 19).toFixed(1), "text-anchor": "middle", "font-size": 11, "class": "vb-range-base-num" });
        bTxt.textContent = figText(rd.bf, true);
        svg.appendChild(bTxt);
      }
    });

    fig.appendChild(svg);
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    badNotes(fig);
    addNote(fig, w1ChartNote(b, figs, ctx));
    return fig;
  }

  // On a phone the chart keeps its shape and its values follow as readable rows.
  register("chart/waterfall", function (b, ctx) {
    return ctx.role === "doc" ? chartWaterfall(b, ctx) : withPhoneList(chartWaterfall(b, ctx), b, ctx, chartWaterfall, false);
  });
  register("chart/hbar", function (b, ctx) {
    return ctx.role === "doc" ? chartHbar(b, ctx) : withPhoneList(chartHbar(b, ctx), b, ctx, chartHbar, false);
  });
  register("chart/stacked", function (b, ctx) {
    return ctx.role === "doc" ? chartStacked(b, ctx) : withPhoneList(chartStacked(b, ctx), b, ctx, chartStacked, stackedAsTable(b));
  });
  register("chart/range", function (b, ctx) {
    return ctx.role === "doc" ? chartRange(b, ctx) : withPhoneList(chartRange(b, ctx), b, ctx, chartRange, false);
  });

  // ---- 3. Flow block (chevron, stage-gate, funnel) ----

  function flowStatusLabel(st) {
    if (st === "done") return w1t("Hoàn tất", "Done");
    if (st === "active") return w1t("Đang làm", "Active");
    if (st === "next") return w1t("Tiếp theo", "Next");
    return "";
  }

  function flowChevronDoc(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-flow-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    [w1t("Giai đoạn", "Stage"), w1t("Trạng thái", "Status"), w1t("Chỉ số", "Metric"), w1t("Tóm tắt", "Summary")].forEach(function (c) {
      hr.appendChild(el("th", null, c));
    });
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    stages.forEach(function (st, idx) {
      var tr = el("tr");
      if (st.highlight === true) tr.className = "is-hl";
      var tdLab = el("td");
      tdLab.appendChild(el("span", "item-id", String(idx + 1) + "."));
      tdLab.appendChild(richText(st.label, ctx));
      if (st.gap) { tdLab.appendChild(document.createTextNode(" ")); tdLab.appendChild(w1GapMark(st.gap, ctx)); }
      tr.appendChild(tdLab);
      tr.appendChild(el("td", null, flowStatusLabel(str(st.status)) || "—"));
      var tdVal = el("td", "num-cell");
      if (st.ref) {
        var res = w1ValSpan(ctx, str(st.ref), false);
        figs.push(res.f);
        tdVal.appendChild(res.node);
      } else {
        tdVal.textContent = "—";
      }
      tr.appendChild(tdVal);
      var tdSum = el("td");
      if (st.summary) tdSum.appendChild(richText(st.summary, ctx)); else tdSum.textContent = "—";
      tr.appendChild(tdSum);
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function flowChevronBoard(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-flow-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var row = el("ol", "vb-flow-chevron");
    stages.forEach(function (st, idx) {
      if (idx) {
        var sep = el("li", "vb-chevron-sep");
        sep.setAttribute("aria-hidden", "true");
        sep.appendChild(icon("arrow"));
        row.appendChild(sep);
      }
      var statusCls = w1ToneClass(st.status, ["done", "active", "next"], "next");
      var card = el("li", "vb-chevron-step is-" + statusCls + (st.highlight === true ? " is-hl" : ""));
      var head = el("div", "vb-chevron-head");
      head.appendChild(el("span", "vb-chevron-num", String(idx + 1)));
      if (st.status) head.appendChild(el("span", "vb-chevron-status is-" + statusCls, flowStatusLabel(statusCls)));
      card.appendChild(head);
      var lab = el("div", "vb-chevron-label");
      lab.appendChild(richText(st.label, ctx));
      card.appendChild(lab);
      if (st.ref) {
        var valWrap = el("div", "vb-chevron-val");
        var res = w1ValSpan(ctx, str(st.ref), true);
        figs.push(res.f);
        valWrap.appendChild(res.node);
        card.appendChild(valWrap);
      }
      if (st.summary) {
        var sum = el("div", "vb-chevron-sum");
        sum.appendChild(richText(st.summary, ctx));
        card.appendChild(sum);
      }
      if (st.gap) card.appendChild(w1GapMark(st.gap, ctx));
      row.appendChild(card);
    });
    fig.appendChild(row);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  function flowStageGateDoc(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-flow-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    [
      w1t("Giai đoạn", "Stage"),
      w1t("Thời lượng / Chỉ số", "Span / Metric"),
      w1t("Cổng duyệt", "Gate"),
      w1t("Điều kiện qua cổng", "Pass condition"),
      w1t("Điều kiện dừng", "Kill rule")
    ].forEach(function (c) { hr.appendChild(el("th", null, c)); });
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    stages.forEach(function (st, idx) {
      var tr = el("tr");
      var tdStage = el("td");
      tdStage.appendChild(el("strong", null, String(idx + 1) + ". " + str(st.label)));
      if (st.gap) { tdStage.appendChild(document.createTextNode(" ")); tdStage.appendChild(w1GapMark(st.gap, ctx)); }
      if (st.summary) {
        var sm = el("div", "muted");
        sm.appendChild(richText(st.summary, ctx));
        tdStage.appendChild(sm);
      }
      tr.appendChild(tdStage);

      var tdMetric = el("td", "num-cell");
      if (st.span) tdMetric.appendChild(el("div", null, str(st.span)));
      if (st.ref) {
        var res = w1ValSpan(ctx, str(st.ref), false);
        figs.push(res.f);
        tdMetric.appendChild(res.node);
      }
      if (!st.span && !st.ref) tdMetric.textContent = "—";
      tr.appendChild(tdMetric);

      var g = isObj(st.gate) ? st.gate : null;
      if (!g) {
        // No gate after this stage (as on the board): one plain note, not three dashes.
        var tdNone = el("td", "muted", w1t("Không có cổng sau giai đoạn này", "No gate after this stage"));
        tdNone.setAttribute("colspan", "3");
        tr.appendChild(tdNone);
        tbody.appendChild(tr);
        return;
      }
      tr.appendChild(el("td", null, str(g.label) || w1t("Cổng", "Gate")));
      var tdCond = el("td");
      if (g.condition) tdCond.appendChild(richText(g.condition, ctx));
      if (g.threshold_ref) {
        var thRes = w1ValSpan(ctx, str(g.threshold_ref), false);
        figs.push(thRes.f);
        if (g.condition) tdCond.appendChild(document.createTextNode(" ("));
        tdCond.appendChild(thRes.node);
        if (g.condition) tdCond.appendChild(document.createTextNode(")"));
      }
      if (!g.condition && !g.threshold_ref) tdCond.appendChild(gapBadge());
      tr.appendChild(tdCond);

      var tdKill = el("td");
      if (g.kill_rule) tdKill.appendChild(richText(g.kill_rule, ctx)); else tdKill.appendChild(gapBadge());
      tr.appendChild(tdKill);
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function flowStageGateBoard(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-flow-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var row = el("div", "vb-flow-stagegate");
    stages.forEach(function (st, idx) {
      var card = el("div", "vb-sg-stage");
      var top = el("div", "vb-sg-top");
      top.appendChild(el("span", "vb-chevron-num", String(idx + 1)));
      if (st.span) top.appendChild(el("span", "vb-sg-span", str(st.span)));
      card.appendChild(top);
      card.appendChild(el("div", "vb-sg-label", str(st.label)));
      if (st.gap) card.appendChild(w1GapMark(st.gap, ctx));
      if (st.ref) {
        var valWrap = el("div", "vb-sg-val");
        var res = w1ValSpan(ctx, str(st.ref), true);
        figs.push(res.f);
        valWrap.appendChild(res.node);
        card.appendChild(valWrap);
      }
      if (st.summary) {
        var sum = el("div", "vb-sg-sum");
        sum.appendChild(richText(st.summary, ctx));
        card.appendChild(sum);
      }
      row.appendChild(card);

      if (isObj(st.gate)) {
        var g = st.gate;
        var gateBox = el("div", "vb-sg-gate");
        var badge = el("div", "vb-gate-badge");
        badge.appendChild(el("span", "vb-gate-diamond", ""));
        badge.appendChild(el("span", "vb-gate-label", str(g.label || w1t("Cổng", "Gate"))));
        gateBox.appendChild(badge);
        if (g.condition) {
          var cond = el("div", "vb-gate-cond");
          cond.appendChild(el("strong", "vb-gate-go", w1t("Đi tiếp: ", "Go: ")));
          cond.appendChild(richText(g.condition, ctx));
          gateBox.appendChild(cond);
        }
        if (g.threshold_ref) {
          var thWrap = el("div", "vb-gate-th");
          var thRes = w1ValSpan(ctx, str(g.threshold_ref), true);
          figs.push(thRes.f);
          thWrap.appendChild(thRes.node);
          gateBox.appendChild(thWrap);
        }
        if (g.kill_rule) {
          var kill = el("div", "vb-gate-kill");
          kill.appendChild(icon("stop"));
          var ks = el("span");
          ks.appendChild(richText(g.kill_rule, ctx));
          kill.appendChild(ks);
          gateBox.appendChild(kill);
        }
        row.appendChild(gateBox);
      }
    });
    fig.appendChild(row);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  function flowFunnelDoc(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-flow-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    [w1t("Bước phễu", "Stage"), t("colValue"), w1t("Tỷ lệ chuyển đổi", "Rate"), w1t("Ghi chú", "Note")].forEach(function (c) {
      hr.appendChild(el("th", null, c));
    });
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    stages.forEach(function (st) {
      var tr = el("tr");
      if (st.bottleneck === true) tr.className = "is-bottleneck";
      var tdLab = el("td");
      tdLab.appendChild(richText(st.label, ctx));
      if (st.bottleneck === true) {
        tdLab.appendChild(document.createTextNode(" "));
        tdLab.appendChild(el("span", "vb-pill vb-pill-risk", w1t("Điểm nghẽn", "Bottleneck")));
      }
      tr.appendChild(tdLab);
      var tdVal = el("td", "num-cell");
      var vRes = w1ValSpan(ctx, str(st.ref), false);
      figs.push(vRes.f);
      tdVal.appendChild(vRes.node);
      tr.appendChild(tdVal);
      var tdRate = el("td", "num-cell");
      if (st.rate_ref) {
        var rRes = w1ValSpan(ctx, str(st.rate_ref), false);
        figs.push(rRes.f);
        tdRate.appendChild(rRes.node);
      } else {
        tdRate.textContent = "—";
      }
      tr.appendChild(tdRate);
      var tdNote = el("td");
      if (st.note) tdNote.appendChild(richText(st.note, ctx)); else tdNote.textContent = "—";
      tr.appendChild(tdNote);
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function flowFunnelBoard(b, ctx) {
    var stages = arr(b.stages).filter(isObj);
    if (!stages.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-funnel-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var missing = [];
    var rows = stages.map(function (st) {
      var f = useFig(ctx, str(st.ref));
      var rf = st.rate_ref ? useFig(ctx, str(st.rate_ref)) : null;
      figs.push(f);
      if (rf) figs.push(rf);
      if (!f) missing.push(str(st.ref));
      if (st.rate_ref && !rf) missing.push(str(st.rate_ref));
      return { st: st, f: f, rf: rf };
    });

    var numVals = rows.map(function (r) { return isNum(r.f) ? Math.max(0, r.f.value) : 0; });
    var posVals = numVals.filter(function (v) { return v > 0; });
    var maxVal = posVals.length ? maxOf(posVals) : 1;
    var MAX_W = 264, MIN_W = 58, CX = 148, ROW_H = 64, TOP = 12, BOT = 12, W = 560;
    var H = TOP + rows.length * ROW_H + BOT;
    var widths = rows.map(function (r, i) {
      if (isNum(r.f) && maxVal > 0) return MIN_W + (Math.max(0, r.f.value) / maxVal) * (MAX_W - MIN_W);
      return Math.max(MIN_W, MAX_W - i * ((MAX_W - MIN_W) / Math.max(1, rows.length)));
    });

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-funnel-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + rows.map(function (r) {
      return str(r.st.label) + " " + (r.f ? formatValue(r.f) : "");
    }).join(", "));

    rows.forEach(function (r, i) {
      var y1 = TOP + i * ROW_H + 2;
      var y2 = y1 + ROW_H - 6;
      var wTop = widths[i];
      var wBot = i + 1 < rows.length ? widths[i + 1] : Math.max(MIN_W * 0.85, wTop * 0.78);
      var x1L = CX - wTop / 2, x1R = CX + wTop / 2;
      var x2L = CX - wBot / 2, x2R = CX + wBot / 2;
      var bn = r.st.bottleneck === true;
      var pts = [
        x1L.toFixed(1) + "," + y1.toFixed(1),
        x1R.toFixed(1) + "," + y1.toFixed(1),
        x2R.toFixed(1) + "," + y2.toFixed(1),
        x2L.toFixed(1) + "," + y2.toFixed(1)
      ].join(" ");
      svg.appendChild(svgEl("polygon", {
        points: pts,
        "class": "vb-funnel-stage" + (bn ? " is-bottleneck" : " is-step-" + Math.min(i, 4))
      }));

      var midY = (y1 + y2) / 2;
      if (r.f) {
        var inTxt = svgEl("text", {
          x: CX, y: (midY + 5).toFixed(1),
          "text-anchor": "middle", "font-size": 14,
          "class": "vb-funnel-inval" + (bn ? " is-bottleneck" : (i >= 2 ? " is-light" : ""))
        });
        inTxt.textContent = figText(r.f, true);
        svg.appendChild(inTxt);
      }

      var edgeX = (x1R + x2R) / 2;
      svg.appendChild(svgEl("line", {
        x1: (edgeX + 4).toFixed(1), x2: 298,
        y1: midY.toFixed(1), y2: midY.toFixed(1),
        "class": "vb-funnel-leader" + (bn ? " is-bottleneck" : "")
      }));

      var labNode = svgWrapText(svg, str(r.st.label), 306, midY - 10, 26, 14, {
        "text-anchor": "start", "font-size": 13,
        "class": "vb-funnel-label" + (bn ? " is-bottleneck" : "")
      });
      var labLines = Math.max(1, labNode.querySelectorAll("tspan").length);
      if (labLines === 1) labNode.setAttribute("y", (midY - 4).toFixed(1));

      var metaParts = [];
      if (r.rf) metaParts.push(figText(r.rf, true));
      if (bn) metaParts.push(w1t("Điểm nghẽn", "Bottleneck"));
      if (r.st.note) metaParts.push(str(r.st.note));
      if (metaParts.length) {
        svgWrapText(svg, metaParts.join(" · "), 306, midY + (labLines > 1 ? 20 : 14), 30, 12, {
          "text-anchor": "start", "font-size": 11,
          "class": "vb-funnel-meta" + (bn ? " is-bottleneck" : "")
        });
      }
    });

    fig.appendChild(svg);
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("flow/chevron", function (b, ctx) {
    return ctx.role === "doc" ? flowChevronDoc(b, ctx) : flowChevronBoard(b, ctx);
  });
  register("flow/stage-gate", function (b, ctx) {
    return ctx.role === "doc" ? flowStageGateDoc(b, ctx) : flowStageGateBoard(b, ctx);
  });
  register("flow/funnel", function (b, ctx) {
    return ctx.role === "doc" ? flowFunnelDoc(b, ctx) : withPhoneList(flowFunnelBoard(b, ctx), b, ctx, flowFunnelDoc, false);
  });
