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
        scaleNote.appendChild(document.createTextNode(formatPlain({ value: parsed.maxOk ? parsed.maxVal : Math.round(parsed.maxVal * 1000) / 1000 }) + " "));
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
        th.appendChild(el("span", "vb-th-sep", " · "));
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
    if (si === 1) return svgEl("rect", { x: p(x - r), y: p(y - r), width: p(r * 2), height: p(r * 2), "class": cls });
    if (si === 2) return svgEl("path", { d: "M" + p(x) + " " + p(y - r * 1.7) + "l" + p(r * 1.6) + " " + p(r * 2.7) + "h" + p(-r * 3.2) + "z", "class": cls });
    return svgEl("circle", { cx: p(x), cy: p(y), r: r, "class": cls });
  }

  function radarBoard(b, ctx, parsed) {
    var axes = parsed.axes;
    var seriesData = parsed.seriesData;
    var maxVal = parsed.maxVal;
    var n = axes.length;

    var fig = el("figure", "chart vb-radar-wrap");
    addNote(fig, blockTitle(b));

    var legend = el("div", "vb-chart-legend vb-radar-legend");
    seriesData.forEach(function (sd) {
      var item = el("span", "vb-legend-item" + (sd.s.highlight === true ? " is-hl" : ""));
      var key = svgEl("svg", { viewBox: "0 0 34 13", "class": "vb-radar-key " + radarCls(sd, seriesData), "aria-hidden": "true", focusable: "false" });
      key.appendChild(svgEl("line", { x1: 1, x2: 33, y1: 6.5, y2: 6.5, "class": "vb-radar-line is-s" + sd.si }));
      key.appendChild(radarMark(sd.si, 17, 6.5, 4, "vb-radar-dot is-s" + sd.si));
      item.appendChild(key);
      item.appendChild(document.createTextNode(str(sd.s.label)));
      legend.appendChild(item);
    });
    if (b.max_ref) {
      var scaleChip = el("span", "vb-radar-max-chip", w2t("Tối đa ", "Max ") + (parsed.maxOk ? figText(parsed.maxF, true) : formatPlain({ value: parsed.maxOk ? parsed.maxVal : Math.round(parsed.maxVal * 1000) / 1000 })));
      if (!parsed.maxOk) scaleChip.appendChild(gapBadge());
      legend.appendChild(scaleChip);
    }
    fig.appendChild(legend);

    // A larger plot in a tighter frame: the axis labels still fit, and the radar reads at the 16:9 cap.
    var W = 560, H = 324, cx = 280, cy = 172, R = 128;
    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-radar-svg", role: "img" });
    var ariaParts = seriesData.map(function (sd) {
      return str(sd.s.label) + ": " + axes.map(function (ax, ai) {
        var pt = sd.pts[ai];
        return str(ax.label) + " " + (pt && pt.f ? formatValue(pt.f) : "?");
      }).join(", ");
    });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + " — " : "") + ariaParts.join("; "));

    var angles = axes.map(function (_, i) {
      return -Math.PI / 2 + (2 * Math.PI * i) / n;
    });

    var ringCount = maxVal === 5 ? 5 : 4;
    for (var ri = 1; ri <= ringCount; ri++) {
      var frac = ri / ringCount;
      var ringPts = angles.map(function (ang) {
        return (cx + R * frac * Math.cos(ang)).toFixed(1) + "," + (cy + R * frac * Math.sin(ang)).toFixed(1);
      }).join(" ");
      svg.appendChild(svgEl("polygon", {
        points: ringPts,
        "class": "vb-radar-ring" + (ri === ringCount ? " is-outer" : "")
      }));
    }

    angles.forEach(function (ang) {
      svg.appendChild(svgEl("line", {
        x1: cx, y1: cy,
        x2: (cx + R * Math.cos(ang)).toFixed(1),
        y2: (cy + R * Math.sin(ang)).toFixed(1),
        "class": "vb-radar-spoke"
      }));
    });

    var tickRings = ringCount === 5 ? [2, 4, 5] : [2, 4];
    // Ticks sit in a lane outside the outer ring, level with their ring's vertex on the first axis, each joined
    // to that vertex by a faint guide drawn under the series (UI round 8; before, tick 2 touched the outer ring).
    // At the 16:9 cap the ticks read at the footer's size (UI round 4).
    var outer = angles.map(function (ang) { return { x: cx + R * Math.cos(ang), y: cy + R * Math.sin(ang) }; });
    var laneX = cx - 12;
    tickRings.forEach(function (trIdx) {
      var ry = cy - R * trIdx / ringCount;
      [ry - 6, ry, ry + 5].forEach(function (yy) {  // the glyph box at 13.5 px, centred on the ring's level
        outer.forEach(function (a, i) {
          var c = outer[(i + 1) % outer.length];
          if (a.y === c.y || (a.y - yy) * (c.y - yy) > 0) return;
          var x = a.x + (c.x - a.x) * (yy - a.y) / (c.y - a.y);
          if (x <= cx + 1) laneX = Math.min(laneX, x - 10);
        });
      });
    });
    var tickNodes = tickRings.map(function (trIdx) {
      var frac = trIdx / ringCount;
      var tickVal = Math.round(maxVal * frac * 100) / 100;
      var ry = cy - R * frac;
      svg.appendChild(svgEl("line", { x1: (laneX + 4).toFixed(1), y1: ry.toFixed(1), x2: cx, y2: ry.toFixed(1), "class": "vb-radar-tick-guide" }));
      var tn = svgEl("text", { x: laneX.toFixed(1), y: (ry + 4.5).toFixed(1), "text-anchor": "end", "font-size": 13.5, "class": "vb-radar-tick" });
      tn.textContent = formatPlain({ value: tickVal });
      return tn;
    });
    // The lane names itself above its top tick, so a tick beside an axis label reads as the scale, not as that
    // axis's score (round-16 leftover).
    var topTickY = cy - R * tickRings[tickRings.length - 1] / ringCount;
    var laneHead = svgEl("text", { x: laneX.toFixed(1), y: (topTickY - 13).toFixed(1), "text-anchor": "end", "font-size": 12, "class": "vb-radar-tick-head" });
    laneHead.textContent = w2t("Thang điểm", "Scale");
    tickNodes.push(laneHead);

    var ordered = seriesData.filter(function (sd) { return sd.s.highlight !== true; })
      .concat(seriesData.filter(function (sd) { return sd.s.highlight === true; }));
    var singleSeries = seriesData.length === 1;

    ordered.forEach(function (sd) {
      var hl = sd.s.highlight === true;
      var clsS = radarCls(sd, seriesData) + (hl ? " is-hl" : "");
      var coords = sd.pts.map(function (pt, ai) {
        if (pt.v === null) return null;
        var norm = maxVal > 0 ? clamp(pt.v / maxVal, 0, 1) : 0;
        var rad = norm * R;
        var ang = angles[ai];
        return {
          x: cx + rad * Math.cos(ang),
          y: cy + rad * Math.sin(ang),
          rad: rad,
          ang: ang,
          pt: pt,
          ax: axes[ai]
        };
      });

      var known = coords.filter(Boolean);
      var ptStr = function (c) { return c.x.toFixed(1) + "," + c.y.toFixed(1); };
      if (known.length === coords.length && known.length >= 2) {
        svg.appendChild(svgEl("polygon", { points: known.map(ptStr).join(" "), "class": "vb-radar-poly " + clsS + " vb-radar-line" }));
      } else if (known.length >= 2) {
        // A missing vertex breaks the line: segments join only adjacent known
        // vertices (wrapping last to first), never a chord across the gap.
        var start = coords.indexOf(null);
        var run = [];
        for (var k = 1; k <= coords.length; k++) {
          var c = coords[(start + k) % coords.length];
          if (c) run.push(c);
          if (!c || k === coords.length) {
            if (run.length >= 2) svg.appendChild(svgEl("polyline", { points: run.map(ptStr).join(" "), "class": "vb-radar-poly " + clsS + " vb-radar-line is-open" }));
            run = [];
          }
        }
      }

      coords.forEach(function (c, ai) {
        if (!c) {
          // The axis has no value for this series: a gap label sits on the axis instead of a vertex.
          var gx = cx + R * 0.35 * Math.cos(angles[ai]);
          var gy = cy + R * 0.35 * Math.sin(angles[ai]) + 4;
          var gt = svgEl("text", { x: gx.toFixed(1), y: gy.toFixed(1), "text-anchor": "middle", "font-size": 10, "class": "vb-chart-val is-gap" });
          gt.textContent = t("gap");
          svg.appendChild(gt);
          return;
        }
        var g = svgEl("g", { "class": "vb-radar-pt-group" });
        var titleNode = svgEl("title", {});
        titleNode.textContent = str(sd.s.label) + " · " + str(c.ax.label) + ": " + (c.pt.f ? formatValue(c.pt.f) : "?");
        g.appendChild(titleNode);
        g.appendChild(radarMark(sd.si, c.x, c.y, hl ? 4.5 : 3.5, "vb-radar-dot " + clsS));
        if (singleSeries && c.pt.f) {
          var vRad = c.rad > R * 0.72 ? c.rad - 15 : c.rad + 14;
          var vx = cx + vRad * Math.cos(c.ang);
          var vy = cy + vRad * Math.sin(c.ang) + 4;
          var vt = svgEl("text", {
            x: vx.toFixed(1), y: vy.toFixed(1),
            "text-anchor": "middle", "font-size": 13.5,
            "class": "vb-radar-val " + clsS
          });
          vt.textContent = figText(c.pt.f, true);
          g.appendChild(vt);
        }
        svg.appendChild(g);
      });
    });

    axes.forEach(function (ax, ai) {
      var ang = angles[ai];
      var cos = Math.cos(ang);
      var sin = Math.sin(ang);
      var labelR = R + 18;
      var lx = cx + labelR * cos;
      var ly = cy + labelR * sin;
      var anchor = Math.abs(cos) < 0.22 ? "middle" : (cos > 0 ? "start" : "end");
      if (sin < -0.55) ly -= 6;
      else if (sin > 0.55) ly += 10;
      else ly += 3;
      svgWrapText(svg, str(ax.label), lx.toFixed(1), ly.toFixed(1), 16, 15, {
        "text-anchor": anchor, "font-size": 14, "class": "vb-radar-axis-label"
      });
      // The vertex's number, shown only on a phone, where the names would fall under 12 px: at 22 units it
      // stays at 12 px or more on a 390 px screen, and the card below leads with it (UI round 10).
      var nR = R + 17;
      var vn = svgEl("text", {
        x: (cx + nR * cos).toFixed(1), y: (cy + nR * sin + 7.5).toFixed(1),
        "text-anchor": "middle", "font-size": 22, "class": "vb-radar-vnum", "aria-hidden": "true"
      });
      vn.textContent = String(ai + 1);
      svg.appendChild(vn);
    });
    // The ticks draw last, over the series, in their lane outside the outer ring.
    tickNodes.forEach(function (tn) { svg.appendChild(tn); });

    fig.appendChild(svg);
    if (parsed.figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    parsed.missing.forEach(function (id) {
      fig.appendChild(el("p", "missing", t("missingFigure", { id: id })));
    });
    addNote(fig, w2ChartNote(b, parsed.figs, ctx));
    return fig;
  }

  register("radar", function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var parsed = radarParse(b, ctx);
    if (!parsed) return fallbackBlock(b, ctx);
    if (ctx.role === "doc") return radarDoc(b, ctx, parsed);
    return withPhoneList(radarBoard(b, ctx, parsed), b, ctx, function (bb, dc) { return radarDoc(bb, dc, radarParse(bb, dc)); }, false);
  });
