  // vibebiz part: flow-funnel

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
  register("flow/funnel", function (b, ctx) {
    return ctx.role === "doc" ? flowFunnelDoc(b, ctx) : withPhoneList(flowFunnelBoard(b, ctx), b, ctx, flowFunnelDoc, false);
  });
