  // vibebiz part: meter

  // Gauge: a half dial split at a threshold (continue / stop).
  // Board v4 (part 1 mock meter): with no scale maximum the slide states the rule instead of a dial: the
  // threshold as a 48 px number in ink (not a result), then the two outcomes in neutral columns, worded from
  // the data. No traffic-light colours and no invented scale.
  function meterRule(b, ctx, th, cur) {
    var fig = el("figure", "vc-fig mt-rule");
    if (b.label) fig.appendChild(el("p", "vc-h", str(b.label)));
    var u = [str(b.source), cur ? w1t("Hiện tại ", "Now ") + figText(cur, true) : w1t("chưa có số đo", "not measured yet")].filter(Boolean).join("; ");
    fig.appendChild(el("p", "vc-u", u));
    if (isNum(th)) {
      fig.appendChild(el("p", "mt-lb", t("threshold") + (b.above ? " " + str(b.above).toLowerCase() : "")));
      var fp = figParts(th, true), n = el("p", "mt-n");
      n.appendChild(el("b", "", fp.num));
      if (isEstimate(th)) n.appendChild(estimateBadge());
      var rest = [fp.rest, str(th.period)].filter(Boolean).join(" ");
      if (rest) n.appendChild(el("span", "", rest));
      fig.appendChild(n);
      var thT = figText(th, true);
      var zs = el("div", "mt-zs");
      [[b.below, w1t("Chưa vượt ", "Not above ") + thT], [b.above, w1t("Vượt ", "Above ") + thT + (b.note ? ": " + str(b.note) : "")]].forEach(function (z) {
        if (!z[0]) return;
        var d = el("div", "mt-z");
        d.appendChild(el("p", "zn", str(z[0])));
        d.appendChild(el("p", "zc", z[1]));
        zs.appendChild(d);
      });
      if (zs.childNodes.length) fig.appendChild(zs);
    } else fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.threshold_ref) })));
    if (b.ref && !cur) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.ref) })));
    addNote(fig, sourceNote(b.source, [th, cur], ctx));
    return fig;
  }
  function meterGauge(b, ctx) {
    var fig = el("figure", "gauge");
    var th = useFig(ctx, str(b.threshold_ref));
    var mx = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
    var cur = b.ref ? useFig(ctx, str(b.ref)) : null;
    if (!isNum(mx) || !(mx.value > 0)) {
      var rule = meterRule(b, ctx, th, cur);
      if (b.max_ref && !mx) rule.appendChild(el("p", "missing", t("missingFigure", { id: str(b.max_ref) })));
      return rule;
    }
    var tv = isNum(th) ? th.value : null;
    var max = mx.value;
    var cx = 230, cy = 250, r = 180;
    var svg = svgEl("svg", { viewBox: "0 0 460 300", "class": "gauge-svg", role: "img" });
    svg.setAttribute("aria-label", [str(b.label), th ? t("threshold") + " " + figText(th, true) : "", str(b.note)].filter(Boolean).join(": "));
    var pt = function (p, rad) { var a = Math.PI * (1 - p); return [(cx + rad * Math.cos(a)).toFixed(1), (cy - rad * Math.sin(a)).toFixed(1)]; };
    var txt = function (p, rad, text, cls, size, anchor) {
      var q = pt(p, rad);
      var node = svgEl("text", { x: q[0], y: q[1], "text-anchor": anchor || "middle", "font-size": size, "class": cls });
      node.textContent = text;
      svg.appendChild(node);
    };
    if (tv !== null && max > 0) {
      var p = clamp(tv / max, 0, 1);
      var s = pt(0, r), m = pt(p, r), e = pt(1, r);
      svg.appendChild(svgEl("path", { d: "M" + s[0] + " " + s[1] + " A" + r + " " + r + " 0 0 1 " + m[0] + " " + m[1], "class": "gauge-ok" }));
      ["gauge-stop-edge", "gauge-stop"].forEach(function (cls) {
        svg.appendChild(svgEl("path", { d: "M" + m[0] + " " + m[1] + " A" + r + " " + r + " 0 0 1 " + e[0] + " " + e[1], "class": cls }));
      });
      var t1 = pt(p, r - 34), t2 = pt(p, r + 30);
      svg.appendChild(svgEl("line", { x1: t1[0], y1: t1[1], x2: t2[0], y2: t2[1], "class": "gauge-tick" }));
      var thText = figText(th, true);
      txt(p, r + 44, thText, "gauge-th", 16);
      // Zone names are a fixed two-item legend row below the dial and its end labels, mirrored about the
      // centre (left zone first: "name ■ | ■ name"), so no threshold position or label length can put them
      // on the arc or on each other (code review round 10 N1, N2). Each name keeps to its half: at most two
      // lines of 14 characters (the 22 px phone size), then "…"; the viewBox grows to hold the row.
      var rowY = cy + 64, rowH = 0;
      var zone = function (text, cls, side) {
        svg.appendChild(svgEl("rect", { x: side < 0 ? cx - 28 : cx + 14, y: rowY - 13, width: 14, height: 14, rx: 3, "class": cls.replace("zone", "key") }));
        var node = svgWrapText(svg, text, side < 0 ? cx - 34 : cx + 34, rowY, 14, 26, { "text-anchor": side < 0 ? "end" : "start", "font-size": 15, "class": cls });
        var lines = Array.prototype.filter.call(node.childNodes, function (c) { return c.nodeType === 1; }).length;
        if (lines > 1) rowH = Math.max(rowH, 26 * (lines - 1));
      };
      if (b.below) zone(str(b.below), "gauge-zone-ok", -1);
      if (b.above) zone(str(b.above), "gauge-zone-stop", 1);
      if (b.below || b.above) svg.setAttribute("viewBox", "0 0 460 " + (rowY + 12 + rowH));
      var zero = svgEl("text", { x: s[0], y: cy + 28, "text-anchor": "middle", "font-size": 14, "class": "gauge-end" });
      zero.textContent = "0";
      svg.appendChild(zero);
      if (mx) {
        var end = svgEl("text", { x: e[0], y: cy + 28, "text-anchor": "middle", "font-size": 14, "class": "gauge-end" });
        end.textContent = figText(mx, true);
        svg.appendChild(end);
      }
      if (isNum(cur)) {
        // A pointer at the dial's inner edge, so it never crosses the big number or the note.
        var now = clamp(cur.value / max, 0, 1), n1 = pt(now, r - 42), n2 = pt(now, r - 20);
        svg.appendChild(svgEl("line", { x1: n1[0], y1: n1[1], x2: n2[0], y2: n2[1], "class": "gauge-needle" }));
      }
      var bigText = figText(th, true);
      var big = svgEl("text", { x: cx, y: cy - 50, "text-anchor": "middle", "font-size": Math.min(56, Math.floor(380 / bigText.length)), "class": "gauge-big" });
      big.textContent = bigText;
      svg.appendChild(big);
      if (b.note) {
        var note = svgEl("text", { x: cx, y: cy - 16, "text-anchor": "middle", "font-size": 16, "class": "gauge-note" });
        note.textContent = str(b.note);
        svg.appendChild(note);
      }
      fig.appendChild(svg);
    } else {
      fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.threshold_ref) })));
    }
    if (b.max_ref && !mx) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.max_ref) })));
    if (b.ref && !cur) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.ref) })));
    if (b.label) fig.appendChild(el("figcaption", "gauge-label", str(b.label)));
    if (isEstimate(th) || isEstimate(mx) || isEstimate(cur)) fig.appendChild(estimateBadge());
    addNote(fig, sourceNote(b.source, [th, mx, cur], ctx));
    return fig;
  }

  // Gauge in the tech document: the threshold and the zones as a table.
  function meterGaugeDoc(b, ctx) {
    var id = "{{" + str(b.threshold_ref) + "}}";
    var rows = [[t("threshold"), id]];
    if (b.below) rows.push([str(b.below), "≤ " + id]);
    if (b.above) rows.push([str(b.above), "> " + id + (b.note ? " (" + str(b.note) + ")" : "")]);
    if (b.ref) rows.push([str(b.label) || t("colValue"), "{{" + str(b.ref) + "}}"]);
    var wrap = el("div", "gauge-doc");
    if (b.label) wrap.appendChild(el("div", "block-title", str(b.label)));
    wrap.appendChild(table([], rows, ctx));
    addNote(wrap, sourceNote(b.source, [figOf(str(b.threshold_ref))], ctx));
    return wrap;
  }

  // The ring's filled part, from 12 o'clock: straight at zero, its free end round and as long as the share.
  function donutArc(pct) {
    var end = 2 * Math.PI * pct, ro = 97, ri = 71, r = Math.min(8, end * ri / 2), big = function (a) { return a > Math.PI ? 1 : 0; };
    var at = function (a, rad) { return (110 + rad * Math.sin(a)).toFixed(1) + " " + (110 - rad * Math.cos(a)).toFixed(1); };
    return "M" + at(0, ro) + "A" + ro + " " + ro + " 0 " + big(end - r / ro) + " 1 " + at(end - r / ro, ro) + "Q" + at(end, ro) + " " + at(end, ro - r) +
      "L" + at(end, ri + r) + "Q" + at(end, ri) + " " + at(end - r / ri, ri) + "A" + ri + " " + ri + " 0 " + big(end - r / ri) + " 0 " + at(0, ri) + "Z";
  }

  // Donut: the share of ref in max_ref (or in 100 for a % figure).
  function meterDonut(b, ctx) {
    var fig = el("figure", "donut");
    var f = useFig(ctx, str(b.ref));
    var m = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
    var max = isNum(m) ? m.value : (f && str(f.unit) === "%" ? 100 : 0);
    var svg = svgEl("svg", { viewBox: "0 0 220 220", "class": "donut-svg", role: "img" });
    svg.appendChild(svgEl("circle", { cx: 110, cy: 110, r: 84, "class": "donut-track" }));
    var text = f ? (m && str(f.unit) === str(m.unit) ? formatPlain(f) + "/" + formatPlain(m) : figText(f, true)) : t("missingFigure", { id: str(b.ref) });
    if (isNum(f) && max > 0) {
      var pct = clamp(f.value / max, 0, 1);
      if (pct >= 1) svg.appendChild(svgEl("circle", { cx: 110, cy: 110, r: 84, "class": "donut-arc" }));
      else if (pct > 0) svg.appendChild(svgEl("path", { d: donutArc(pct), "class": "donut-arc is-part" }));
    }
    var v = svgEl("text", { x: 110, y: 118, "text-anchor": "middle", "font-size": text.length > 6 ? 34 : 44, "class": "donut-value" });
    v.textContent = text;
    if (f) svg.appendChild(v);
    var short = str(b.label).length <= 18;
    if (b.label && short) {
      var lab = svgEl("text", { x: 110, y: 146, "text-anchor": "middle", "font-size": 14, "class": "donut-label" });
      lab.textContent = str(b.label);
      svg.appendChild(lab);
    }
    svg.setAttribute("aria-label", text + (b.label ? " " + str(b.label) : ""));
    fig.appendChild(svg);
    if (b.label && !short) fig.appendChild(el("figcaption", "gauge-label", str(b.label)));
    if (!f) fig.appendChild(el("p", "missing", text));
    if (b.max_ref && !m) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.max_ref) })));
    if (isEstimate(f) || isEstimate(m)) fig.appendChild(estimateBadge());
    addNote(fig, sourceNote(b.source, [f, m], ctx));
    return fig;
  }
  register("meter", function (b, ctx) {
    if (b.form === "gauge" && b.threshold_ref) return ctx.role === "doc" ? meterGaugeDoc(b, ctx) : meterGauge(b, ctx);
    if (b.form === "donut" && ctx.role !== "doc") return meterDonut(b, ctx);
    var fig = el("figure", "meter");
    var f = useFig(ctx, str(b.ref));
    var m = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
    var head = el("div", "meter-head");
    if (f) {
      var text = formatValue(f);
      if (m) text = (str(f.unit) === str(m.unit) ? formatPlain(f) : formatValue(f)) + " / " + formatValue(m);
      head.appendChild(el("span", "meter-value", text));
    } else {
      head.appendChild(el("span", "missing", t("missingFigure", { id: str(b.ref) })));
    }
    if (b.max_ref && !m) head.appendChild(el("span", "missing", t("missingFigure", { id: str(b.max_ref) })));
    if (b.label) head.appendChild(el("span", "meter-label", str(b.label)));
    fig.appendChild(head);
    var max = isNum(m) ? m.value : (f && str(f.unit) === "%" ? 100 : 0);
    if (isNum(f) && max > 0) {
      var pct = clamp((f.value / max) * 100, 0, 100);
      var svg = svgEl("svg", { "aria-hidden": "true", focusable: "false", "class": "meter-svg" });
      svg.appendChild(svgEl("rect", { x: -8, y: 0, width: "100%", height: "100%", rx: 6, "class": "meter-track", style: "width:calc(100% + 8px)" }));
      svg.appendChild(svgEl("rect", { x: -8, y: 0, width: pct.toFixed(2) + "%", height: "100%", rx: 6, "class": "meter-fill", style: "width:calc(" + pct.toFixed(2) + "% + 8px)" }));
      fig.appendChild(svg);
    }
    if (isEstimate(f) || isEstimate(m)) fig.appendChild(estimateBadge());
    addNote(fig, sourceNote(b.source, [f, m], ctx));
    return fig;
  });
