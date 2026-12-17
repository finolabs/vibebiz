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

    // Board v4 (part 1 mock flow-funnel): one row per step, names on the left, bars from a shared baseline
    // rounded at the free end with the value after them, then the rate "so với bước trước" and a note; the
    // bottleneck alone takes the accent and names itself in its note. The unit and period sit in the head.
    var unit = vcUnit(rows.map(function (r) { return r.f; }).filter(Boolean));
    var hasRate = rows.some(function (r) { return r.rf; });
    var W = vcWidth(ctx), LX = Math.round(Math.min(320, W * 0.28)), RX = Math.round(W * 0.78), NX = RX + 64;
    var BW = Math.round(Math.min(448, (hasRate ? RX - 120 : W - 120) - LX));
    var RH = 64, TOP = hasRate ? 32 : 0, H = TOP + rows.length * RH;
    var max = maxOf(rows.map(function (r) { return isNum(r.f) ? Math.max(0, r.f.value) : 0; }).concat(1e-9));
    fig.className = "vc-fig vb-funnel-wrap";
    while (fig.firstChild) fig.removeChild(fig.firstChild);
    vcHead(fig, b, unit, rows.map(function (r) { return r.f; }).filter(Boolean));
    var svg = vcSvg(W, H, (b.title ? str(b.title) + ": " : "") + rows.map(function (r) {
      return str(r.st.label) + " " + (r.f ? figText(r.f, false) : t("gap"));
    }).join(", "));
    svg.setAttribute("class", "vc vb-funnel-svg");
    if (hasRate) vcT(svg, RX, 16, "vc-tk vb-funnel-ratehead", w1t("So với bước trước", "Versus the prior stage"));
    var est = false;
    rows.forEach(function (r, i) {
      var cy = TOP + i * RH + RH / 2, bn = r.st.bottleneck === true;
      vcWrap(svg, str(r.st.label), 0, cy + 5, Math.max(12, Math.floor((LX - 24) / 9)), 22, bn ? "vc-lb vb-funnel-lab is-bn" : "vc-l vb-funnel-lab");
      if (isNum(r.f)) {
        var w = Math.max(8, Math.max(0, r.f.value) / max * BW);
        svg.appendChild(svgEl("path", { d: vcBar(LX, cy - 12, w, 24, "right"), "class": "vb-funnel-bar" + (bn ? " is-bn" : "") }));
        var vt = vcNum(r.f, unit);
        vcT(svg, LX + w + 12, cy + 6, "vc-v vb-funnel-v", vt);
        if (isEstimate(r.f)) { vcHz(svg, svg, LX + w + 12, cy + 6, Math.min(vcTW(vt, 16, true), 48)); est = true; }
      } else vcGap(svg, LX + 8, cy + 6, "", null);
      if (r.rf) {
        var rt = vcNum(r.rf, null);
        vcT(svg, RX, cy + 6, "vc-v vb-funnel-rate" + (bn ? " is-bn" : ""), rt);
        if (isEstimate(r.rf)) { vcHz(svg, svg, RX, cy + 6, Math.min(vcTW(rt, 16, true), 40)); est = true; }
      }
      var note = (bn ? w1t("Điểm nghẽn", "Bottleneck") + (r.st.note ? ": " : "") : "") + str(r.st.note);
      if (note) {
        var nx = hasRate ? NX : RX;
        vcWrap(svg, note.charAt(0).toUpperCase() + note.slice(1), nx, cy + (vcLines(note, Math.floor((W - nx) / 8)).length > 1 ? -4 : 5), Math.max(12, Math.floor((W - nx) / 8)), 22, "vc-nt vb-funnel-note" + (bn ? " is-bn" : ""));
      }
    });
    vcLine(svg, LX, TOP, LX, H, "vc-base");
    fig.appendChild(svg);
    if (est || figs.some(isEstimate)) vcEstFlag(fig);
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("flow/funnel", function (b, ctx) {
    return ctx.role === "doc" ? flowFunnelDoc(b, ctx) : withPhoneList(flowFunnelBoard(b, ctx), b, ctx, flowFunnelDoc, false);
  });
