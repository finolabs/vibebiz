  // ---- Wave 2 rich layout blocks: radar, pillars, hub, cause (whys/fishbone/forces) ----

  function w2t(vi, en) {
    return isVi ? vi : en;
  }

  function w2GapMark(gapVal, ctx) {
    var field = typeof gapVal === "string" ? gapVal : "";
    if (field && ctx.shownGaps && ctx.shownGaps.indexOf(field) < 0) ctx.shownGaps.push(field);
    return gapBadge(field);
  }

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

  function w2ValSpan(ctx, id, short) {
    var f = useFig(ctx, str(id));
    if (!f) return { f: null, node: el("span", "missing", t("missingFigure", { id: str(id) })) };
    var wrap = document.createDocumentFragment();
    var val = el("span", "fig-inline", short ? figText(f, true) : formatValue(f));
    val.setAttribute("data-figure", str(id));
    wrap.appendChild(val);
    if (isEstimate(f)) wrap.appendChild(estimateBadge());
    return { f: f, node: wrap };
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
        scaleNote.appendChild(document.createTextNode(formatPlain({ value: parsed.maxVal }) + " "));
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
      var scaleChip = el("span", "vb-radar-max-chip", w2t("Tối đa ", "Max ") + (parsed.maxOk ? figText(parsed.maxF, true) : formatPlain({ value: parsed.maxVal })));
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

  BLOCKS.radar = function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var parsed = radarParse(b, ctx);
    if (!parsed) return fallbackBlock(b, ctx);
    if (ctx.role === "doc") return radarDoc(b, ctx, parsed);
    return withPhoneList(radarBoard(b, ctx, parsed), b, ctx, function (bb, dc) { return radarDoc(bb, dc, radarParse(bb, dc)); }, false);
  };

  // ---- 2. Pillars block ----

  function pillarsDoc(b, ctx, items) {
    var box = el("div", "vb-pillars-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];
    var hasRef = items.some(function (it) { return !!it.ref; });

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, w2t("Trụ cột", "Pillar")));
    if (hasRef) hr.appendChild(el("th", null, w2t("Chỉ số", "Metric")));
    hr.appendChild(el("th", null, w2t("Tóm tắt", "Summary")));
    hr.appendChild(el("th", null, w2t("Điểm chính", "Key points")));
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    items.forEach(function (it) {
      var tr = el("tr");
      if (it.highlight === true) tr.className = "is-hl";
      var tdLab = el("td");
      var strongLab = el("strong");
      strongLab.appendChild(richText(it.label, ctx));
      tdLab.appendChild(strongLab);
      if (it.gap) {
        tdLab.appendChild(document.createTextNode(" "));
        tdLab.appendChild(w2GapMark(it.gap, ctx));
      }
      tr.appendChild(tdLab);

      if (hasRef) {
        var tdRef = el("td", "num-cell");
        if (it.ref) {
          var res = w2ValSpan(ctx, str(it.ref), false);
          figs.push(res.f);
          tdRef.appendChild(res.node);
        } else {
          tdRef.textContent = "—";
        }
        tr.appendChild(tdRef);
      }

      var tdSum = el("td");
      if (it.summary) tdSum.appendChild(richText(it.summary, ctx));
      else tdSum.textContent = "—";
      tr.appendChild(tdSum);

      var tdPts = el("td");
      var pts = arr(it.points);
      if (pts.length) {
        var ul = el("ul", "list");
        pts.forEach(function (pt) {
          var o = isObj(pt) ? pt : { text: pt };
          var li = el("li");
          if (o.ref) {
            var pRes = w2ValSpan(ctx, str(o.ref), false);
            figs.push(pRes.f);
            li.appendChild(pRes.node);
            if (o.text) li.appendChild(document.createTextNode(" · "));
          }
          if (o.text) li.appendChild(richText(o.text, ctx));
          if (o.gap) {
            li.appendChild(document.createTextNode(" "));
            li.appendChild(w2GapMark(o.gap, ctx));
          }
          ul.appendChild(li);
        });
        tdPts.appendChild(ul);
      } else {
        tdPts.textContent = it.gap ? "" : "—";
        if (it.gap && !pts.length) tdPts.appendChild(gapBadge());
      }
      tr.appendChild(tdPts);
      tbody.appendChild(tr);
    });

    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function pillarsBoard(b, ctx, items) {
    var fig = el("figure", "vb-pillars-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var grid = el("div", "vb-pillars");
    grid.style.setProperty("--pillar-cols", String(Math.min(6, Math.max(1, items.length))));

    items.forEach(function (it) {
      var card = el("div", "vb-pillar" + (it.highlight === true ? " is-hl" : "") + (it.gap ? " is-gap" : ""));
      var head = el("div", "vb-pillar-head");
      if (it.icon) head.appendChild(icon(str(it.icon), "vb-pillar-ico"));
      var lab = el("div", "vb-pillar-label");
      lab.appendChild(richText(it.label, ctx));
      head.appendChild(lab);
      card.appendChild(head);

      if (it.ref) {
        var metric = el("div", "vb-pillar-metric");
        var res = w2ValSpan(ctx, str(it.ref), true);
        figs.push(res.f);
        metric.appendChild(res.node);
        card.appendChild(metric);
      }
      if (it.summary) {
        var sum = el("div", "vb-pillar-summary");
        sum.appendChild(richText(it.summary, ctx));
        card.appendChild(sum);
      }
      var pts = arr(it.points);
      if (pts.length) {
        var ul = el("ul", "vb-pillar-points");
        pts.forEach(function (pt) {
          var o = isObj(pt) ? pt : { text: pt };
          var li = el("li", o.highlight === true ? "is-hl" : null);
          if (o.ref) {
            var pRes = w2ValSpan(ctx, str(o.ref), true);
            figs.push(pRes.f);
            li.appendChild(pRes.node);
            if (o.text) li.appendChild(document.createTextNode(" · "));
          }
          if (o.text) li.appendChild(richText(o.text, ctx));
          if (o.gap) {
            li.appendChild(document.createTextNode(" "));
            li.appendChild(w2GapMark(o.gap, ctx));
          }
          ul.appendChild(li);
        });
        card.appendChild(ul);
      }
      if (it.gap) {
        var gw = el("div", "vb-pillar-gap");
        gw.appendChild(w2GapMark(it.gap, ctx));
        card.appendChild(gw);
      }
      grid.appendChild(card);
    });

    fig.appendChild(grid);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  BLOCKS.pillars = function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    return ctx.role === "doc" ? pillarsDoc(b, ctx, items) : pillarsBoard(b, ctx, items);
  };

  // ---- 3. Hub block ----

  function hubGroupKind(group) {
    var g = str(group).toLowerCase();
    if (g === "hard" || g === "primary") return "primary";
    if (g === "soft" || g === "secondary") return "secondary";
    return "neutral";
  }

  function hubGroupLabel(nodes, kind) {
    if (kind === "primary") {
      var hasHard = nodes.some(function (n) { return str(n.group).toLowerCase() === "hard"; });
      var hasPri = nodes.some(function (n) { return str(n.group).toLowerCase() === "primary"; });
      if (hasHard && !hasPri) return w2t("Yếu tố cứng (Hard)", "Hard");
      if (hasPri && !hasHard) return w2t("Nhóm chính (Primary)", "Primary");
      return w2t("Cứng / Chính", "Hard / Primary");
    }
    if (kind === "secondary") {
      var hasSoft = nodes.some(function (n) { return str(n.group).toLowerCase() === "soft"; });
      var hasSec = nodes.some(function (n) { return str(n.group).toLowerCase() === "secondary"; });
      if (hasSoft && !hasSec) return w2t("Yếu tố mềm (Soft)", "Soft");
      if (hasSec && !hasSoft) return w2t("Nhóm phụ (Secondary)", "Secondary");
      return w2t("Mềm / Phụ", "Soft / Secondary");
    }
    return w2t("Thành phần liên kết", "Connected nodes");
  }

  // True when the centre's summary names the centre's own figure as {{ref}}: the summary then says the value.
  function hubCoreInSummary(core) {
    return !!core.ref && str(core.summary).indexOf("{{" + str(core.ref) + "}}") >= 0;
  }

  function hubDoc(b, ctx, core, nodes) {
    var box = el("div", "vb-hub-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];

    var coreCard = el("div", "vb-hub-doc-core");
    coreCard.appendChild(el("span", "vb-pill vb-pill-strong", w2t("Trung tâm", "Core")));
    var coreLab = el("strong", "vb-hub-doc-core-label");
    coreLab.appendChild(richText(core.label, ctx));
    coreCard.appendChild(coreLab);
    var coreInSum = hubCoreInSummary(core) ? useFig(ctx, str(core.ref)) : null;
    if (coreInSum) {
      figs.push(coreInSum);
    } else if (core.ref) {
      var cRes = w2ValSpan(ctx, str(core.ref), false);
      figs.push(cRes.f);
      coreCard.appendChild(cRes.node);
    }
    if (core.summary) {
      var cSum = el("div", "muted");
      cSum.appendChild(richText(core.summary, ctx));
      coreCard.appendChild(cSum);
    }
    box.appendChild(coreCard);

    var buckets = [
      { kind: "primary", list: nodes.filter(function (n) { return hubGroupKind(n.group) === "primary"; }) },
      { kind: "secondary", list: nodes.filter(function (n) { return hubGroupKind(n.group) === "secondary"; }) },
      { kind: "neutral", list: nodes.filter(function (n) { return hubGroupKind(n.group) === "neutral"; }) }
    ];

    buckets.forEach(function (bk) {
      if (!bk.list.length) return;
      box.appendChild(el("h4", "vb-hub-doc-group is-" + bk.kind, hubGroupLabel(bk.list, bk.kind)));
      var ul = el("ul", "list vb-hub-doc-list");
      bk.list.forEach(function (nd) {
        var li = el("li", nd.highlight === true ? "is-hl" : null);
        var lab = el("strong");
        lab.appendChild(richText(nd.label, ctx));
        li.appendChild(lab);
        if (nd.ref) {
          li.appendChild(document.createTextNode(": "));
          var nRes = w2ValSpan(ctx, str(nd.ref), false);
          figs.push(nRes.f);
          li.appendChild(nRes.node);
        }
        if (nd.summary) {
          li.appendChild(document.createTextNode(" — "));
          li.appendChild(richText(nd.summary, ctx));
        }
        if (nd.gap) {
          li.appendChild(document.createTextNode(" "));
          li.appendChild(w2GapMark(nd.gap, ctx));
        }
        ul.appendChild(li);
      });
      box.appendChild(ul);
    });

    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function hubBoard(b, ctx, core, nodes) {
    var fig = el("figure", "vb-hub-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var missing = [];

    var coreF = core.ref ? useFig(ctx, str(core.ref)) : null;
    if (core.ref) {
      figs.push(coreF);
      if (!coreF) missing.push(str(core.ref));
    }

    var primaryNodes = nodes.filter(function (n) { return hubGroupKind(n.group) === "primary"; });
    var secondaryNodes = nodes.filter(function (n) { return hubGroupKind(n.group) === "secondary"; });
    if (primaryNodes.length || secondaryNodes.length) {
      var legend = el("div", "vb-chart-legend vb-hub-legend");
      if (primaryNodes.length) {
        var pItem = el("span", "vb-legend-item");
        pItem.appendChild(el("span", "vb-legend-swatch vb-hub-swatch is-primary"));
        pItem.appendChild(document.createTextNode(hubGroupLabel(primaryNodes, "primary")));
        legend.appendChild(pItem);
      }
      if (secondaryNodes.length) {
        var sItem = el("span", "vb-legend-item");
        sItem.appendChild(el("span", "vb-legend-swatch vb-hub-swatch is-secondary"));
        sItem.appendChild(document.createTextNode(hubGroupLabel(secondaryNodes, "secondary")));
        legend.appendChild(sItem);
      }
      fig.appendChild(legend);
    }

    // A wide frame (UI round 4): the nodes spread into the slide's side space, so labels and notes keep
    // at least the footer's size when the figure is held to the 16:9 height.
    var W = 1000, H = 320, cx = 500, cy = 160, rx = 360, ry = 112;
    // Wider nodes fit a value and a short description on one line each (UI round 5); a node with both is taller.
    var both = nodes.some(function (n) { return n.ref && n.summary && !n.gap; });
    var nw = 236, nh = both ? 94 : 78;
    var coreW = 230;
    var labelProbe = str(core.label).trim().length > 22 ? 2 : 1;
    // Hide the separate value only when the summary references it and all whole copies survive the wrap.
    // If an equal figure survives but another copy is cut, keep the centre value (N19-1).
    var coreSum = core.summary ? resolveTokens(core.summary, ctx, figs) : "";
    var coreSaid = false;
    if (coreF && hubCoreInSummary(core)) {
      var probe = svgWrapText(null, coreSum, 0, 0, 28, 15, {});
      var kept = probe.querySelectorAll("tspan");
      var keptLines = kept.length ? Array.prototype.map.call(kept, function (ts) { return ts.textContent; }) : [probe.textContent];
      var full = coreSum.trim().replace(/\s+/g, " ");
      var visible = keptLines.join(" ");
      if (visible !== full) visible = visible.replace(/…$/, "");
      var coreVal = figText(coreF, true).trim().replace(/\s+/g, " ");
      var valueChar = function (c) { return /[0-9+\-−%]/.test(c) || c.toLowerCase() !== c.toUpperCase(); };
      if (coreVal && full.indexOf(visible) === 0) {
        for (var at = full.indexOf(coreVal); at >= 0; at = full.indexOf(coreVal, at + 1)) {
          var end = at + coreVal.length;
          var before = full.charAt(at - 1), after = full.charAt(end);
          // A decimal or grouping separator between digits is part of the value.
          var joined = (/[.,]/.test(before) && /[0-9]/.test(full.charAt(at - 2))) ||
            (/[.,]/.test(after) && /[0-9]/.test(full.charAt(end + 1)));
          if (valueChar(before) || joined || valueChar(after)) continue;
          coreSaid = end <= visible.length;
          if (!coreSaid) break;
        }
      }
    }
    var coreH = 42 + labelProbe * 18 + (core.ref && !coreSaid ? 22 : 0) + (core.summary ? 34 : 0);
    if (coreH < 72) coreH = 72;

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-hub-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + str(core.label) + " — " + nodes.map(function (n) { return str(n.label); }).join(", "));

    var linesLayer = svgEl("g", { "class": "vb-hub-lines" });
    var nodesLayer = svgEl("g", { "class": "vb-hub-nodes" });

    var count = nodes.length;
    nodes.forEach(function (nd, i) {
      var ang = -Math.PI / 2 + (2 * Math.PI * i) / count;
      var nx = cx + rx * Math.cos(ang);
      var ny = cy + ry * Math.sin(ang);
      var kind = hubGroupKind(nd.group);
      var hl = nd.highlight === true;
      var isGap = !!nd.gap;
      var nf = nd.ref ? useFig(ctx, str(nd.ref)) : null;
      if (nd.ref) {
        figs.push(nf);
        if (!nf) missing.push(str(nd.ref));
      }
      if (typeof nd.gap === "string" && ctx.shownGaps && ctx.shownGaps.indexOf(nd.gap) < 0) {
        ctx.shownGaps.push(nd.gap);
      }

      var stateCls = " is-" + kind + (hl ? " is-hl" : "") + (isGap ? " is-gap" : "");
      linesLayer.appendChild(svgEl("line", {
        x1: cx, y1: cy, x2: nx.toFixed(1), y2: ny.toFixed(1),
        "class": "vb-hub-line" + stateCls
      }));

      var g = svgEl("g", { "class": "vb-hub-node" + stateCls });
      var titleNode = svgEl("title", {});
      titleNode.textContent = str(nd.label) +
        (nd.group ? " [" + str(nd.group) + "]" : "") +
        (nf ? ": " + formatValue(nf) : "") +
        (nd.summary ? " — " + str(nd.summary) : "") +
        (isGap ? " (" + w2t("chưa làm rõ", "not yet clarified") + ")" : "");
      g.appendChild(titleNode);

      g.appendChild(svgEl("rect", {
        x: (nx - nw / 2).toFixed(1), y: (ny - nh / 2).toFixed(1),
        width: nw, height: nh, rx: 8,
        "class": "vb-hub-node-box" + stateCls
      }));

      var hasSub = !!(nd.ref || nd.summary || isGap);
      var withSum = !!(nd.ref && nd.summary && !isGap);
      var labY = withSum ? (ny - 20) : (hasSub ? (ny - 12) : (ny + 5));
      svgWrapText(g, str(nd.label), nx.toFixed(1), labY.toFixed(1), 24, 17, {
        "text-anchor": "middle", "font-size": 15, "class": "vb-hub-node-label" + stateCls
      });

      if (nd.ref) {
        var valTxt = svgEl("text", {
          x: nx.toFixed(1), y: (ny + (isGap ? 12 : (withSum ? 8 : 24))).toFixed(1),
          "text-anchor": "middle", "font-size": 15,
          "class": "vb-hub-node-val" + (!nf ? " is-missing" : "")
        });
        valTxt.textContent = nf ? figText(nf, true) : "?";
        g.appendChild(valTxt);
        if (withSum) {
          svgWrapText(g, str(nd.summary), nx.toFixed(1), (ny + 28).toFixed(1), 30, 15, {
            "text-anchor": "middle", "font-size": 14, "class": "vb-hub-node-sub"
          });
        }
      } else if (nd.summary && !isGap) {
        svgWrapText(g, str(nd.summary), nx.toFixed(1), (ny + 20).toFixed(1), 30, 15, {
          "text-anchor": "middle", "font-size": 14, "class": "vb-hub-node-sub"
        });
      }

      if (isGap) {
        var gapLabel = w2t("chưa làm rõ", "not clarified");
        g.appendChild(svgEl("rect", {
          x: (nx - 52).toFixed(1), y: (ny + 14).toFixed(1),
          width: 104, height: 20, rx: 10,
          "class": "vb-hub-gap-pill"
        }));
        var gapTxt = svgEl("text", {
          x: nx.toFixed(1), y: (ny + 28.5).toFixed(1),
          "text-anchor": "middle", "font-size": 14,
          "class": "vb-hub-gap-text"
        });
        gapTxt.textContent = gapLabel;
        g.appendChild(gapTxt);
      }

      nodesLayer.appendChild(g);
    });

    svg.appendChild(linesLayer);
    svg.appendChild(nodesLayer);

    var coreG = svgEl("g", { "class": "vb-hub-core" });
    var coreTitle = svgEl("title", {});
    coreTitle.textContent = str(core.label) + (coreF ? ": " + formatValue(coreF) : "") + (coreSum ? " — " + coreSum : "");
    coreG.appendChild(coreTitle);
    coreG.appendChild(svgEl("rect", {
      x: (cx - coreW / 2).toFixed(1), y: (cy - coreH / 2).toFixed(1),
      width: coreW, height: coreH, rx: 14,
      "class": "vb-hub-core-box"
    }));
    var coreLabY = cy - coreH / 2 + 26;
    var coreLabNode = svgWrapText(coreG, str(core.label), cx, coreLabY, 24, 18, {
      "text-anchor": "middle", "font-size": 16, "class": "vb-hub-core-label"
    });
    var coreLines = Math.max(1, coreLabNode.querySelectorAll("tspan").length);
    var nextY = coreLabY + coreLines * 18 + 4;
    if (core.ref && !coreSaid) {
      var cVal = svgEl("text", {
        x: cx, y: nextY,
        "text-anchor": "middle", "font-size": 15,
        "class": "vb-hub-core-val"
      });
      cVal.textContent = coreF ? figText(coreF, true) : "?";
      coreG.appendChild(cVal);
      nextY += 20;
    }
    if (coreSum) {
      svgWrapText(coreG, coreSum, cx, nextY, 28, 15, {
        "text-anchor": "middle", "font-size": 14, "class": "vb-hub-core-sub"
      });
    }
    svg.appendChild(coreG);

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

  BLOCKS.hub = function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var core = isObj(b.core) ? b.core : null;
    var nodes = arr(b.nodes).filter(isObj);
    if (!core || !str(core.label) || !nodes.length) return fallbackBlock(b, ctx);
    if (ctx.role === "doc") return hubDoc(b, ctx, core, nodes);
    return withPhoneList(hubBoard(b, ctx, core, nodes), b, ctx, function (bb, dc) { return hubDoc(bb, dc, core, nodes); }, true);
  };

  // ---- 4. Cause block (whys, fishbone, forces) ----

  function causeWhysDoc(b, ctx) {
    var steps = arr(b.steps).filter(function (s) { return isObj(s) || typeof s === "string"; });
    if (!steps.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-cause-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];

    var sym = el("p", "vb-cause-symptom");
    sym.appendChild(el("strong", null, w2t("Triệu chứng: ", "Symptom: ")));
    if (str(b.symptom)) sym.appendChild(richText(b.symptom, ctx));
    else sym.appendChild(gapBadge());
    box.appendChild(sym);

    var ol = el("ol", "list vb-whys-doc-list");
    steps.forEach(function (st, idx) {
      var o = isObj(st) ? st : { text: st };
      var lvl = typeof o.level === "number" ? o.level : (idx + 1);
      var li = el("li", o.root === true ? "is-root" : null);
      li.appendChild(el("span", "item-id", w2t("Tại sao ", "Why ") + lvl + ":"));
      li.appendChild(richText(o.text, ctx));
      if (o.ref) {
        li.appendChild(document.createTextNode(" ("));
        var res = w2ValSpan(ctx, str(o.ref), false);
        figs.push(res.f);
        li.appendChild(res.node);
        li.appendChild(document.createTextNode(")"));
      }
      if (o.root === true) {
        li.appendChild(document.createTextNode(" "));
        li.appendChild(el("span", "vb-pill vb-pill-strong", w2t("Nguyên nhân gốc", "Root cause")));
      }
      ol.appendChild(li);
    });
    box.appendChild(ol);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function causeWhysBoard(b, ctx) {
    var steps = arr(b.steps).filter(function (s) { return isObj(s) || typeof s === "string"; });
    if (!steps.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-cause-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];

    var wrap = el("div", "vb-cause-whys");
    var symCard = el("div", "vb-whys-symptom");
    symCard.appendChild(el("span", "vb-whys-sym-tag", w2t("Triệu chứng", "Symptom")));
    var symTxt = el("div", "vb-whys-sym-text");
    if (str(b.symptom)) symTxt.appendChild(richText(b.symptom, ctx));
    else symTxt.appendChild(gapBadge());
    symCard.appendChild(symTxt);
    wrap.appendChild(symCard);

    var chain = el("ol", "vb-whys-chain");
    steps.forEach(function (st, idx) {
      var o = isObj(st) ? st : { text: st };
      var lvl = typeof o.level === "number" ? o.level : (idx + 1);
      var isRoot = o.root === true;
      var li = el("li", "vb-why-step" + (isRoot ? " is-root" : ""));
      li.style.setProperty("--why-step", String(idx));

      var badgeWrap = el("div", "vb-why-meta");
      badgeWrap.appendChild(el("span", "vb-why-lvl", (isVi ? "Tại sao " : "Why ") + lvl));
      if (isRoot) badgeWrap.appendChild(el("span", "vb-why-root-tag", w2t("Gốc rễ", "Root cause")));
      li.appendChild(badgeWrap);

      var body = el("div", "vb-why-body");
      var txt = el("span", "vb-why-text");
      txt.appendChild(richText(o.text, ctx));
      body.appendChild(txt);
      if (o.ref) {
        var valWrap = el("span", "vb-why-val");
        var res = w2ValSpan(ctx, str(o.ref), true);
        figs.push(res.f);
        valWrap.appendChild(res.node);
        body.appendChild(valWrap);
      }
      li.appendChild(body);
      chain.appendChild(li);
    });
    wrap.appendChild(chain);
    fig.appendChild(wrap);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  function causeFishboneDoc(b, ctx) {
    var branches = arr(b.branches).filter(isObj);
    if (!branches.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-cause-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];

    var prob = el("p", "vb-cause-problem");
    prob.appendChild(el("strong", null, w2t("Vấn đề: ", "Problem: ")));
    if (str(b.problem)) prob.appendChild(richText(b.problem, ctx));
    else prob.appendChild(gapBadge());
    box.appendChild(prob);

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, w2t("Nhóm nguyên nhân", "Category")));
    hr.appendChild(el("th", null, w2t("Nguyên nhân chi tiết", "Causes")));
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    branches.forEach(function (br) {
      var tr = el("tr");
      if (br.highlight === true) tr.className = "is-hl";
      var tdCat = el("td");
      var catStrong = el("strong");
      catStrong.appendChild(richText(br.category, ctx));
      tdCat.appendChild(catStrong);
      tr.appendChild(tdCat);

      var tdCauses = el("td");
      var causes = arr(br.causes);
      if (causes.length) {
        var ul = el("ul", "list");
        causes.forEach(function (c) {
          var o = isObj(c) ? c : { text: c };
          var li = el("li", o.highlight === true ? "is-hl" : null);
          li.appendChild(richText(o.text, ctx));
          if (o.ref) {
            li.appendChild(document.createTextNode(" ("));
            var res = w2ValSpan(ctx, str(o.ref), false);
            figs.push(res.f);
            li.appendChild(res.node);
            li.appendChild(document.createTextNode(")"));
          }
          ul.appendChild(li);
        });
        tdCauses.appendChild(ul);
      } else {
        tdCauses.textContent = "—";
      }
      tr.appendChild(tdCauses);
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function causeFishboneBoard(b, ctx) {
    var branches = arr(b.branches).filter(isObj);
    if (!branches.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-fishbone-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var missing = [];

    var topBranches = [];
    var botBranches = [];
    branches.forEach(function (br, idx) {
      if (idx % 2 === 0) topBranches.push(br);
      else botBranches.push(br);
    });

    var cols = Math.max(1, topBranches.length, botBranches.length);
    var maxTop = topBranches.reduce(function (m, br) { return Math.max(m, arr(br.causes).length); }, 1);
    var maxBot = botBranches.reduce(function (m, br) { return Math.max(m, arr(br.causes).length); }, 1);
    var topH = Math.max(106, 26 + maxTop * 32);
    var botH = Math.max(106, 26 + maxBot * 32);
    var topPad = 42, botPad = 42;
    var spineY = topPad + topH;
    var W = 680, H = spineY + botH + botPad;
    var spineX1 = 36, spineX2 = 516;
    var lean = cols >= 3 ? 28 : 34;

    var attachX = function (ci) {
      if (cols === 1) return 380;
      if (cols === 2) return ci === 0 ? 268 : 468;
      return 208 + ci * 148;
    };

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-fishbone-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + resolveTokens(b.problem, ctx) + " — " + branches.map(function (br) { return resolveTokens(br.category, ctx); }).join(", "));

    svg.appendChild(svgEl("line", {
      x1: spineX1, y1: spineY, x2: spineX2 - 8, y2: spineY,
      "class": "vb-fishbone-spine"
    }));
    svg.appendChild(svgEl("polygon", {
      points: spineX2 + "," + spineY + " " + (spineX2 - 12) + "," + (spineY - 6) + " " + (spineX2 - 12) + "," + (spineY + 6),
      "class": "vb-fishbone-arrow"
    }));

    var headW = 148, headH = 74;
    var headX = spineX2 + 6, headY = spineY - headH / 2;
    svg.appendChild(svgEl("rect", {
      x: headX, y: headY, width: headW, height: headH, rx: 10,
      "class": "vb-fishbone-head"
    }));
    svgWrapText(svg, resolveTokens(b.problem, ctx, figs), headX + headW / 2, spineY - 6, 17, 15, {
      "text-anchor": "middle", "font-size": 12.5, "class": "vb-fishbone-head-label"
    });

    function drawBranch(br, ci, isTop) {
      var hl = br.highlight === true;
      var ax = attachX(ci);
      var bx = ax - lean;
      var by = isTop ? (spineY - topH) : (spineY + botH);
      var ribY1 = isTop ? by + 8 : by - 8;

      var g = svgEl("g", { "class": "vb-fishbone-branch" + (hl ? " is-hl" : "") });
      g.appendChild(svgEl("line", {
        x1: bx.toFixed(1), y1: ribY1.toFixed(1),
        x2: ax.toFixed(1), y2: spineY,
        "class": "vb-fishbone-rib" + (hl ? " is-hl" : "")
      }));

      var catW = 134;
      var catTextProbe = svgWrapText(null, resolveTokens(br.category, ctx, figs), bx.toFixed(1), 0, 16, 13, {
        "text-anchor": "middle", "font-size": 11.5, "class": "vb-fishbone-cat-label" + (hl ? " is-hl" : "")
      });
      var catLines = Math.max(1, catTextProbe.querySelectorAll("tspan").length);
      var catH = catLines > 1 ? 38 : 28;
      var catY = isTop ? (by - catH + 6) : (by - 6);
      g.appendChild(svgEl("rect", {
        x: (bx - catW / 2).toFixed(1), y: catY.toFixed(1),
        width: catW, height: catH, rx: 6,
        "class": "vb-fishbone-cat" + (hl ? " is-hl" : "")
      }));
      var textY = catY + (catLines > 1 ? 16 : 18);
      if (catLines === 1) {
        catTextProbe.setAttribute("y", textY.toFixed(1));
      } else {
        catTextProbe.setAttribute("y", textY.toFixed(1));
      }
      g.appendChild(catTextProbe);

      var causes = arr(br.causes);
      causes.forEach(function (c, k) {
        var o = isObj(c) ? c : { text: c };
        var cHl = hl || o.highlight === true;
        var cf = o.ref ? useFig(ctx, str(o.ref)) : null;
        if (o.ref) {
          figs.push(cf);
          if (!cf) missing.push(str(o.ref));
        }
        var frac = (k + 0.75) / (causes.length + 0.55);
        var rx = bx + (ax - bx) * frac;
        var ry = ribY1 + (spineY - ribY1) * frac;

        g.appendChild(svgEl("line", {
          x1: (rx - 14).toFixed(1), y1: ry.toFixed(1),
          x2: rx.toFixed(1), y2: ry.toFixed(1),
          "class": "vb-fishbone-twig" + (cHl ? " is-hl" : "")
        }));

        // Figure tokens become their values in the SVG label and count for the estimate badge.
        var cText = resolveTokens(o.text, ctx, figs);
        if (cf) cText += " (" + figText(cf, true) + ")";
        else if (o.ref) cText += " (?)";

        var cg = svgEl("g", { "class": "vb-fishbone-cause" + (cHl ? " is-hl" : "") });
        var cTitle = svgEl("title", {});
        cTitle.textContent = resolveTokens(br.category, ctx) + ": " + resolveTokens(o.text, ctx) + (cf ? " (" + formatValue(cf) + ")" : "");
        cg.appendChild(cTitle);
        svgWrapText(cg, cText, (rx - 17).toFixed(1), (ry + 3).toFixed(1), cols >= 3 ? 19 : 24, 12, {
          "text-anchor": "end", "font-size": 11,
          "class": "vb-fishbone-cause-label" + (cHl ? " is-hl" : "")
        });
        g.appendChild(cg);
      });

      svg.appendChild(g);
    }

    topBranches.forEach(function (br, ci) { drawBranch(br, ci, true); });
    botBranches.forEach(function (br, ci) { drawBranch(br, ci, false); });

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

  function forcesItemNode(it, ctx, figs, iconName) {
    var o = isObj(it) ? it : { text: it };
    var li = el("li", "vb-force-item" + (o.highlight === true ? " is-hl" : ""));
    if (iconName) li.appendChild(icon(iconName, "vb-force-ico"));
    var span = el("span", "vb-force-text");
    if (o.ref) {
      var res = w2ValSpan(ctx, str(o.ref), ctx.role !== "doc");
      figs.push(res.f);
      span.appendChild(res.node);
      if (o.text || o.label) span.appendChild(document.createTextNode(" · "));
    }
    if (o.text || o.label) span.appendChild(richText(o.text || o.label, ctx));
    if (o.gap) {
      span.appendChild(document.createTextNode(" "));
      span.appendChild(w2GapMark(o.gap, ctx));
    }
    if (!o.ref && !o.text && !o.label && !o.gap) span.appendChild(gapBadge());
    li.appendChild(span);
    return li;
  }

  function causeForcesDoc(b, ctx) {
    var push = arr(b.push), pull = arr(b.pull), anxiety = arr(b.anxiety), habit = arr(b.habit);
    var box = el("div", "vb-forces-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];

    var ch = el("p", "vb-forces-change-doc");
    ch.appendChild(el("strong", null, w2t("Thay đổi mục tiêu: ", "Target change: ")));
    if (str(b.change)) ch.appendChild(richText(b.change, ctx));
    else ch.appendChild(gapBadge());
    if (b.gap) {
      ch.appendChild(document.createTextNode(" "));
      ch.appendChild(w2GapMark(b.gap, ctx));
    }
    box.appendChild(ch);

    function listCell(label, list) {
      var td = el("td");
      td.appendChild(el("div", "vb-forces-doc-sub", label));
      if (list.length) {
        var ul = el("ul", "list");
        list.forEach(function (it) { ul.appendChild(forcesItemNode(it, ctx, figs, null)); });
        td.appendChild(ul);
      } else {
        td.appendChild(b.gap ? gapBadge() : el("span", "muted", "—"));
      }
      return td;
    }

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, w2t("Lực đẩy (Thúc đẩy thay đổi)", "Driving forces (For change)")));
    hr.appendChild(el("th", null, w2t("Lực cản (Giữ nguyên hiện trạng)", "Restraining forces (Status quo)")));
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    var r1 = el("tr");
    r1.appendChild(listCell(w2t("Bất cập hiện tại (Push)", "Push of situation"), push));
    r1.appendChild(listCell(w2t("Lo ngại chuyển đổi (Anxiety)", "Anxiety of switching"), anxiety));
    tbody.appendChild(r1);

    var r2 = el("tr");
    r2.appendChild(listCell(w2t("Sức hút giải pháp mới (Pull)", "Pull of new solution"), pull));
    r2.appendChild(listCell(w2t("Thói quen hiện tại (Habit)", "Habit of present"), habit));
    tbody.appendChild(r2);

    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function causeForcesBoard(b, ctx) {
    var push = arr(b.push), pull = arr(b.pull), anxiety = arr(b.anxiety), habit = arr(b.habit);
    if (!push.length && !pull.length && !anxiety.length && !habit.length && !b.gap) {
      return fallbackBlock(b, ctx);
    }
    var fig = el("figure", "vb-forces-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];

    var changeBar = el("div", "vb-forces-change");
    changeBar.appendChild(el("span", "vb-forces-change-tag", w2t("Thay đổi", "Change")));
    var changeTxt = el("div", "vb-forces-change-text");
    if (str(b.change)) changeTxt.appendChild(richText(b.change, ctx));
    else changeTxt.appendChild(gapBadge());
    changeBar.appendChild(changeTxt);
    if (b.gap) changeBar.appendChild(w2GapMark(b.gap, ctx));
    fig.appendChild(changeBar);

    var grid = el("div", "vb-forces-grid");

    var drv = el("div", "vb-forces-col is-driving");
    drv.appendChild(el("div", "vb-forces-col-title", w2t("Lực đẩy thay đổi", "Driving forces")));
    if (push.length) {
      var pGrp = el("div", "vb-forces-sub");
      pGrp.appendChild(el("div", "vb-forces-sub-label", w2t("Bất cập hiện tại (Push)", "Push")));
      var pUl = el("ul", "vb-forces-list");
      push.forEach(function (it) { pUl.appendChild(forcesItemNode(it, ctx, figs, "plus")); });
      pGrp.appendChild(pUl);
      drv.appendChild(pGrp);
    }
    if (pull.length) {
      var lGrp = el("div", "vb-forces-sub");
      lGrp.appendChild(el("div", "vb-forces-sub-label", w2t("Sức hút mới (Pull)", "Pull")));
      var lUl = el("ul", "vb-forces-list");
      pull.forEach(function (it) { lUl.appendChild(forcesItemNode(it, ctx, figs, "arrow")); });
      lGrp.appendChild(lUl);
      drv.appendChild(lGrp);
    }
    if (!push.length && !pull.length) drv.appendChild(gapBadge());

    var vs = el("div", "vb-forces-vs");
    vs.setAttribute("aria-hidden", "true");
    vs.appendChild(el("span", "vb-forces-vs-badge", "⇄"));

    var res = el("div", "vb-forces-col is-restraining");
    res.appendChild(el("div", "vb-forces-col-title", w2t("Lực cản giữ hiện trạng", "Restraining forces")));
    if (anxiety.length) {
      var aGrp = el("div", "vb-forces-sub");
      aGrp.appendChild(el("div", "vb-forces-sub-label", w2t("Lo ngại (Anxiety)", "Anxiety")));
      var aUl = el("ul", "vb-forces-list");
      anxiety.forEach(function (it) { aUl.appendChild(forcesItemNode(it, ctx, figs, "alert")); });
      aGrp.appendChild(aUl);
      res.appendChild(aGrp);
    }
    if (habit.length) {
      var hGrp = el("div", "vb-forces-sub");
      hGrp.appendChild(el("div", "vb-forces-sub-label", w2t("Thói quen (Habit)", "Habit")));
      var hUl = el("ul", "vb-forces-list");
      habit.forEach(function (it) { hUl.appendChild(forcesItemNode(it, ctx, figs, "minus")); });
      hGrp.appendChild(hUl);
      res.appendChild(hGrp);
    }
    if (!anxiety.length && !habit.length) res.appendChild(gapBadge());

    grid.appendChild(drv);
    grid.appendChild(vs);
    grid.appendChild(res);
    fig.appendChild(grid);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  BLOCKS.cause = function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    if (b.form === "whys") return ctx.role === "doc" ? causeWhysDoc(b, ctx) : causeWhysBoard(b, ctx);
    if (b.form === "fishbone") return ctx.role === "doc" ? causeFishboneDoc(b, ctx) : withPhoneList(causeFishboneBoard(b, ctx), b, ctx, causeFishboneDoc, true);
    if (b.form === "forces") return ctx.role === "doc" ? causeForcesDoc(b, ctx) : causeForcesBoard(b, ctx);
    return fallbackBlock(b, ctx);
  };
