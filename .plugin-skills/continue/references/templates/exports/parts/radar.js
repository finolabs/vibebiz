  // vibebiz part: radar

  function w2ChartNote(b, figs, ctx) {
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

  function w2CollectSources(figList, fallbackSource) {
    var seen = [];
    figList.forEach(function (f) {
      if (f && f.source && seen.indexOf(str(f.source)) < 0) seen.push(str(f.source));
    });
    if (!seen.length && fallbackSource) seen.push(str(fallbackSource));
    return seen.join("; ");
  }

  // ---- 1. Radar block ----

  function radarParse(b, ctx) {
    var axes = arr(b.axes).map(function (ax) {
      return isObj(ax) ? ax : (typeof ax === "string" ? { label: ax } : null);
    }).filter(function (ax) { return ax && str(ax.label); });
    var rawSeries = arr(b.series).filter(isObj).slice(0, 3);
    if (axes.length < 3 || !rawSeries.length) return null;

    var figs = [];
    var missing = [];
    var maxF = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
    if (b.max_ref) {
      figs.push(maxF);
      if (!maxF) missing.push(str(b.max_ref));
    }

    var dataMax = 0;
    var hasPct = false;
    var seriesData = rawSeries.map(function (s, si) {
      var refs = arr(s.refs);
      var pts = axes.map(function (_, ai) {
        var id = str(refs[ai]);
        var f = id ? useFig(ctx, id) : null;
        figs.push(f);
        if (id && !f) missing.push(id);
        if (isNum(f)) {
          if (f.value > dataMax) dataMax = f.value;
          if (str(f.unit) === "%") hasPct = true;
        }
        // A missing value stays unknown (null): its vertex is not plotted.
        return { id: id, f: f, v: isNum(f) ? Math.max(0, f.value) : null };
      });
      return { s: s, si: si, pts: pts };
    });

    var maxVal;
    if (isNum(maxF) && maxF.value > 0) {
      maxVal = maxF.value;
    } else if (hasPct) {
      maxVal = Math.max(100, dataMax);
    } else if (dataMax <= 5) {
      maxVal = 5;
    } else if (dataMax <= 10) {
      maxVal = 10;
    } else if (dataMax <= 100) {
      maxVal = 100;
    } else {
      maxVal = dataMax > 0 ? dataMax * 1.15 : 5;
    }

    // The configured maximum counts only when it is a positive number; otherwise
    // both views show the effective scale with a gap marker.
    var maxOk = isNum(maxF) && maxF.value > 0;
    return { axes: axes, seriesData: seriesData, maxF: maxF, maxOk: maxOk, maxVal: maxVal, figs: figs, missing: missing };
  }

  function radarDoc(b, ctx, parsed) {
    var fig = el("figure", "chart vb-radar-doc");
    addNote(fig, blockTitle(b));
    if (b.max_ref) {
      // The slide's legend chip already gives this maximum, so only this note is hidden on a phone (N19-2).
      var scaleNote = el("p", "muted vb-radar-scale is-chip-dup");
      scaleNote.appendChild(document.createTextNode(w2t("Thang tối đa: ", "Max scale: ")));
      if (parsed.maxOk) {
        scaleNote.appendChild(w2ValSpan(ctx, str(b.max_ref), false).node);
      } else {
        scaleNote.appendChild(document.createTextNode(formatPlain({ value: parsed.maxVal, inferred: !parsed.maxOk }) + " "));
        scaleNote.appendChild(gapBadge());
      }
      fig.appendChild(scaleNote);
    } else if (ctx.phone) {
      // Without max_ref the phone hides the plot's ticks, so the cards say the effective maximum once (N16-3).
      fig.appendChild(el("p", "muted vb-radar-scale",
        w2t("Thang tối đa: ", "Max scale: ") + formatPlain({ value: Math.round(parsed.maxVal * 100) / 100 })));
    }

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, w2t("Trục đánh giá", "Dimension")));
    parsed.seriesData.forEach(function (sd) {
      var th = el("th", sd.s.highlight === true ? "is-hl" : null, str(sd.s.label));
      // The series' own period, beneath its heading, when every score in it shares one (UI round 9).
      var ps = sd.pts.map(function (p) { var f = p && p.id ? figOf(p.id) : null; return f ? str(f.period) : ""; });
      if (ctx.seriesPeriod && ps.length && ps[0] && ps.every(function (p) { return p === ps[0]; })) {
        th.appendChild(el("span", "vb-th-sep", "; "));
        th.appendChild(el("span", "vb-th-period", ps[0]));
      }
      hr.appendChild(th);
    });
    hr.appendChild(el("th", null, t("source")));
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    parsed.axes.forEach(function (ax, ai) {
      var tr = el("tr");
      var axTd = el("td");
      // On a phone the plot numbers its vertices instead of naming them, so each card leads with the same
      // number (UI round 10).
      if (ctx.phone) axTd.appendChild(el("span", "vb-axis-num", String(ai + 1)));
      axTd.appendChild(document.createTextNode(str(ax.label)));
      tr.appendChild(axTd);
      var rowFigs = [];
      parsed.seriesData.forEach(function (sd) {
        var entry = sd.pts[ai];
        var td = el("td", "num-cell" + (sd.s.highlight === true ? " is-hl" : ""));
        if (entry && entry.id) {
          var res = w2ValSpan(ctx, entry.id, false);
          rowFigs.push(res.f);
          td.appendChild(res.node);
        } else {
          td.appendChild(gapBadge());
        }
        tr.appendChild(td);
      });
      tr.appendChild(el("td", null, w2CollectSources(rowFigs, b.source) || "—"));
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    fig.appendChild(tblWrap);
    addNote(fig, w2ChartNote(b, parsed.figs, ctx));
    fig.vbNoteProv = { source: str(b.source) || w2CollectSources(parsed.figs, "") };
    return fig;
  }

  // A series' line style and marker (is-s) and its tone of the one colour (vb-t).
  function radarCls(sd, all) { return "is-s" + sd.si + " vb-t" + seriesTone(sd.si, all.length); }
  // Markers by series: circle, square, triangle; the angular ones a little larger, as the surface edge takes their corners.
  function radarMark(si, x, y, r, cls) {
    var p = function (v) { return v.toFixed(1); };
    if (si === 1) return svgEl("rect", { x: p(x - r), y: p(y - r), width: p(r * 2), height: p(r * 2), rx: 1.5, "class": cls });
    if (si === 2) return svgEl("path", { d: "M" + p(x) + " " + p(y - r * 1.7) + "l" + p(r * 1.6) + " " + p(r * 2.7) + "h" + p(-r * 3.2) + "z", "class": cls });
    return svgEl("circle", { cx: p(x), cy: p(y), r: r, "class": cls });
  }

  // Board v4 (part 1 mock radar): one radar of radius 120 (columns 1-8), the rings numbered on the 12 o'clock
  // spoke; at each axis end its name and the series' values in series order ("2,0 → 4,6" for two), one decimal
  // throughout when any value has one, the marked series' value bold and hatched when estimated. The marked
  // series is a 2.5 px accent line over a 6% fill; the others are --mark-2, unfilled, with hollow marks and a dash
  // of their own (long, short, dotted by series), so any two unmarked series still differ.
  // The block's name, scale and series key sit in columns 9-12 on a wide slide, else above and below the plot.
  function radarBoard(b, ctx, parsed) {
    var axes = parsed.axes, seriesData = parsed.seriesData, maxVal = parsed.maxVal, n = axes.length;
    var side = !!ctx.wide;
    var anyHl = seriesData.some(function (sd) { return sd.s.highlight === true; });
    var isHl = function (sd) { return anyHl ? sd.s.highlight === true : seriesData.length === 1; };
    var vals = [];
    seriesData.forEach(function (sd) { sd.pts.forEach(function (p) { if (p.v !== null) vals.push(p.f.value); }); });
    var dec = vals.some(function (v) { return Math.round(v) !== v; }) ? 1 : 0;
    var fmt = function (v) {
      try { return Number(v).toLocaleString(isVi ? "vi-VN" : lang, { minimumFractionDigits: dec, maximumFractionDigits: dec }); } catch (e) { return String(v); }
    };
    var fig = el("figure", "vc-fig vb-radar-wrap" + (side ? " has-side" : ""));
    var info = el("div", "vb-radar-info");
    var scale = b.max_ref ? (parsed.maxOk ? w2t("Thang ", "Scale ") + figText(parsed.maxF, true) : null) : null;
    var title = str(b.title);
    if (scale && /\s*\([^()]*\)\s*$/.test(title)) title = title.replace(/\s*\([^()]*\)\s*$/, "");
    if (title) info.appendChild(el("p", "vc-h", title));
    if (b.max_ref) {
      var u = el("p", "vc-u", scale || w2t("Thang ", "Scale ") + formatPlain({ value: maxVal, inferred: true }));
      if (!parsed.maxOk) { u.appendChild(document.createTextNode(" ")); u.appendChild(gapBadge()); }
      info.appendChild(u);
    }
    var keyOrder = seriesData.filter(isHl).concat(seriesData.filter(function (sd) { return !isHl(sd); }));
    var key = el("ul", "vb-radar-key");
    keyOrder.forEach(function (sd) {
      var li = el("li", isHl(sd) ? "is-hl" : null);
      var sw = svgEl("svg", { viewBox: "0 0 32 12", "class": "vb-radar-sw", "aria-hidden": "true" });
      var g = svgEl("g", { "class": radarCls(sd, seriesData) + (isHl(sd) ? " is-hl" : "") });
      g.appendChild(svgEl("line", { x1: 1, y1: 6, x2: 31, y2: 6, "class": "vb-radar-line " + radarCls(sd, seriesData) + (isHl(sd) ? " is-hl" : "") }));
      g.appendChild(radarMark(sd.si, 16, 6, 3.5, "vb-radar-dot"));
      sw.appendChild(g);
      li.appendChild(sw);
      var nm = el("span");
      nm.appendChild(el("b", null, str(sd.s.label)));
      var per = vcPeriods(sd.pts.map(function (p) { return p.f; }).filter(Boolean));
      if (per.length) nm.appendChild(document.createTextNode(", " + per.join(", ")));
      li.appendChild(nm);
      key.appendChild(li);
    });
    if (seriesData.length > 1) {
      var labs = seriesData.map(function (sd) { return str(sd.s.label); });
      var how = el("p", "vb-radar-how", seriesData.length === 2 ? w2t("Dưới tên mỗi trục: ", "Under each axis: ") + labs.join(" → ")
        : w2t("Dưới tên mỗi trục, theo thứ tự: ", "Under each axis, in order: ") + labs.join(", "));
      key.appendChild(how);
    }

    var W = side ? 704 : vcWidth(ctx), H = 336, cx = W / 2, cy = 184, R = 120;
    var svg = vcSvg(W, H, (b.title ? str(b.title) + ": " : "") + seriesData.map(function (sd) {
      return str(sd.s.label) + " " + axes.map(function (ax, ai) { var p = sd.pts[ai]; return str(ax.label) + " " + (p && p.f ? formatValue(p.f) : "?"); }).join(", ");
    }).join("; "));
    svg.setAttribute("class", "vc vb-radar-svg");
    var angles = axes.map(function (_, i) { return -Math.PI / 2 + (2 * Math.PI * i) / n; });
    var at = function (ang, r) { return [cx + r * Math.cos(ang), cy + r * Math.sin(ang)]; };
    var ringCount = maxVal === 5 ? 5 : 4;
    for (var ri = 1; ri <= ringCount; ri++) {
      svg.appendChild(svgEl("polygon", { points: angles.map(function (a) { var p = at(a, R * ri / ringCount); return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" "),
        "class": "vb-radar-ring" + (ri === ringCount ? " is-outer" : "") }));
    }
    angles.forEach(function (a) { var p = at(a, R); vcLine(svg, cx, cy, p[0], p[1], "vb-radar-spoke"); });
    var est = false;
    var ordered = seriesData.filter(function (sd) { return !isHl(sd); }).concat(seriesData.filter(isHl));
    ordered.forEach(function (sd) {
      var hl = isHl(sd), cls = radarCls(sd, seriesData) + (hl ? " is-hl" : "");
      var coords = sd.pts.map(function (pt, ai) {
        if (pt.v === null) return null;
        var p = at(angles[ai], (maxVal > 0 ? clamp(pt.v / maxVal, 0, 1) : 0) * R);
        return { x: p[0], y: p[1], pt: pt, ax: axes[ai] };
      });
      var known = coords.filter(Boolean), ptStr = function (c) { return c.x.toFixed(1) + "," + c.y.toFixed(1); };
      if (known.length === coords.length && known.length >= 2) {
        svg.appendChild(svgEl("polygon", { points: known.map(ptStr).join(" "), "class": "vb-radar-poly vb-radar-line " + cls }));
      } else if (known.length >= 2) {
        // A missing vertex breaks the line: only adjacent known vertices join, never a chord across the gap.
        var start = coords.indexOf(null), run = [];
        for (var k = 1; k <= coords.length; k++) {
          var c = coords[(start + k) % coords.length];
          if (c) run.push(c);
          if (!c || k === coords.length) {
            if (run.length >= 2) svg.appendChild(svgEl("polyline", { points: run.map(ptStr).join(" "), "class": "vb-radar-poly vb-radar-line " + cls + " is-open" }));
            run = [];
          }
        }
      }
      known.forEach(function (c) {
        var g = svgEl("g", { "class": "vb-radar-pt-group " + cls });
        var tn = svgEl("title", {});
        tn.textContent = str(sd.s.label) + ", " + str(c.ax.label) + ": " + formatValue(c.pt.f);
        g.appendChild(tn);
        g.appendChild(radarMark(sd.si, c.x, c.y, hl ? 4 : 3.5, "vb-radar-dot"));
        svg.appendChild(g);
      });
    });
    // Ring values on the 12 o'clock spoke, left of it, over the series.
    for (var ti = 1; ti <= ringCount; ti++) {
      var tv = Math.round(maxVal * ti / ringCount * 100) / 100, ty = cy - R * ti / ringCount;
      vcBack(svg, cx - 6 - vcTW(vcFmt(tv), 12), ty - 9, vcTW(vcFmt(tv), 12) + 2, 12);
      vcT(svg, cx - 5, ty + 4, "vc-tk vb-radar-tick", vcFmt(tv), "end");
    }
    // Axis ends: the name, then the series' values in series order.
    axes.forEach(function (ax, ai) {
      var a = angles[ai], cos = Math.cos(a), sin = Math.sin(a);
      var anchor = Math.abs(cos) < 0.22 ? "middle" : (cos > 0 ? "start" : "end");
      var p = at(a, R + 20);
      var ny = sin < -0.55 ? p[1] - 34 : (sin > 0.55 ? p[1] + 10 : p[1] - 6);
      vcT(svg, p[0], ny, "vc-lb vb-radar-axis-label", str(ax.label), anchor);
      var parts = seriesData.map(function (sd) { return { sd: sd, pt: sd.pts[ai] }; });
      var txt = svgEl("text", { x: p[0].toFixed(1), y: (ny + 24).toFixed(1), "class": "vc-l vb-radar-vals" });
      if (anchor !== "start") txt.setAttribute("text-anchor", anchor);
      var widths = [], sep = seriesData.length === 2 ? " → " : ", ", gapIn = false;
      parts.forEach(function (q, i) {
        if (i) { var s = svgEl("tspan", {}); s.textContent = sep; txt.appendChild(s); widths.push([vcTW(sep, 16), null]); }
        var hl = isHl(q.sd), v = q.pt && q.pt.v !== null ? fmt(q.pt.f.value) : "?";
        if (v === "?") gapIn = true;
        var ts = svgEl("tspan", hl ? { "class": "vb-radar-vk" } : {});
        ts.textContent = v;
        txt.appendChild(ts);
        widths.push([vcTW(v, 16, hl), hl && q.pt && q.pt.f && isEstimate(q.pt.f)]);
      });
      svg.appendChild(txt);
      var total = widths.reduce(function (s, w) { return s + w[0]; }, 0);
      var x0 = anchor === "middle" ? p[0] - total / 2 : (anchor === "end" ? p[0] - total : p[0]);
      widths.forEach(function (w) { if (w[1]) { vcHz(svg, svg, x0, ny + 24, w[0]); est = true; } x0 += w[0]; });
      if (gapIn) vcGap(svg, anchor === "end" ? p[0] - 120 : (anchor === "middle" ? p[0] - 56 : p[0]), ny + 48, null, ctx);
      // The vertex's number, shown only on a phone, where the card below leads with it (UI round 10).
      var vn = at(a, R + 17);
      var vt = svgEl("text", { x: vn[0].toFixed(1), y: (vn[1] + 7.5).toFixed(1), "text-anchor": "middle", "font-size": 26, "class": "vb-radar-vnum", "aria-hidden": "true" });
      vt.textContent = String(ai + 1);
      svg.appendChild(vt);
    });
    var main = el("div", "vb-radar-main");
    main.appendChild(svg);
    if (side) { fig.appendChild(main); info.appendChild(key); fig.appendChild(info); }
    else { fig.appendChild(info); fig.appendChild(main); fig.appendChild(key); }
    if (est || parsed.figs.some(isEstimate)) vcEstFlag(fig);
    parsed.missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    addNote(fig, sourceNote(b.source, parsed.figs, ctx));
    return fig;
  }

  register("radar", function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var parsed = radarParse(b, ctx);
    if (!parsed) return fallbackBlock(b, ctx);
    if (ctx.role === "doc") return radarDoc(b, ctx, parsed);
    return withPhoneList(radarBoard(b, ctx, parsed), b, ctx, function (bb, dc) { return radarDoc(bb, dc, radarParse(bb, dc)); }, false);
  });
