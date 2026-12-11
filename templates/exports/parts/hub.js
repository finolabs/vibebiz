  // vibebiz part: hub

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

  // The 7S element a node or the core stands for (optional `seven_s`), named in vibebiz's own words.
  var HUB_SEVEN_S = {
    strategy: ["Chiến lược", "Strategy"], structure: ["Cơ cấu", "Structure"], systems: ["Hệ thống", "Systems"],
    "shared-values": ["Giá trị chung", "Shared values"], style: ["Phong cách", "Style"], staff: ["Nhân sự", "Staff"],
    skills: ["Kỹ năng", "Skills"]
  };
  function hubSName(nd) {
    var s = isObj(nd) ? str(nd.seven_s) : "";
    return hasOwn.call(HUB_SEVEN_S, s) ? w2t(HUB_SEVEN_S[s][0], HUB_SEVEN_S[s][1]) : "";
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
    if (hubSName(core)) coreCard.appendChild(el("span", "muted", hubSName(core)));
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
        if (hubSName(nd)) li.appendChild(el("span", "muted", hubSName(nd) + ": "));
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

  // The 7S shape (spec 009, hub v2): one core and six elements draw McKinsey's 7S figure, the hard
  // elements on the upper half, the soft on the lower, every circle joined to every other by a thin line.
  // Any other count draws a plain hub: the same circles on a ring, each joined to the core only.
  // Angles in degrees, clockwise from the right; -90 is the top.
  var HUB_7S_HARD = [-90, 210, -30];
  var HUB_7S_SOFT = [150, 30, 90];

  function hubAngles(nodes, is7s) {
    var n = nodes.length;
    var plain = nodes.map(function (_, i) { return -90 + (360 * i) / n; });
    if (!is7s) return plain;
    var hard = [], soft = [];
    nodes.forEach(function (nd, i) {
      var k = hubGroupKind(nd.group);
      if (k === "primary") hard.push(i); else if (k === "secondary") soft.push(i);
    });
    if (hard.length !== 3 || soft.length !== 3) return plain;
    var out = [];
    hard.forEach(function (i, j) { out[i] = HUB_7S_HARD[j]; });
    soft.forEach(function (i, j) { out[i] = HUB_7S_SOFT[j]; });
    return out;
  }

  // Lines of text set beside a circle and centred on its middle; returns nothing, draws into g.
  function hubTextBlock(g, items, x, y, anchor) {
    var heights = items.map(function (it) { return it.lines * it.lh; });
    var total = heights.reduce(function (a, h) { return a + h; }, 0);
    var top = y - total / 2;
    items.forEach(function (it, i) {
      var base = top + it.lh - 4;
      it.draw(g, x, base, anchor);
      top += heights[i];
    });
  }

  // Estimates inside the figure (FR-006): a hatched underline under the figure's words, from an SVG pattern,
  // as the slide marks a figure in running text. Positions are estimated from the character count.
  var hubHatchSeq = 0;
  function hubHatchPattern(svg, cls) {
    var id = "vb-hub-hatch-" + String(++hubHatchSeq);
    // A pattern is never drawn itself, so it needs no wrapper.
    var pat = svgEl("pattern", { id: id, width: 4, height: 4, patternUnits: "userSpaceOnUse", patternTransform: "rotate(45)" });
    pat.appendChild(svgEl("line", { x1: 0, y1: 0, x2: 0, y2: 4, "class": "vb-hub-hatch-ink" + (cls ? " " + cls : "") }));
    svg.insertBefore(pat, svg.firstChild);
    return id;
  }
  function hubHatchUnder(g, textNode, lh, size, value, patId) {
    if (!textNode || !value) return;
    var x0 = Number(textNode.getAttribute("x")), y0 = Number(textNode.getAttribute("y"));
    var anchor = textNode.getAttribute("text-anchor") || "start";
    var spans = textNode.querySelectorAll("tspan");
    var lines = spans.length ? Array.prototype.map.call(spans, function (ts) { return ts.textContent; }) : [textNode.textContent];
    var cw = size * 0.55;
    lines.forEach(function (ln, i) {
      var at = ln.indexOf(value);
      if (at < 0) return;
      var lineW = ln.length * cw;
      var start = anchor === "middle" ? x0 - lineW / 2 : (anchor === "end" ? x0 - lineW : x0);
      g.appendChild(svgEl("rect", {
        x: (start + at * cw).toFixed(1), y: (y0 + i * lh + 3).toFixed(1),
        width: (value.length * cw).toFixed(1), height: 3.5, fill: "url(#" + patId + ")", "class": "vb-hub-est"
      }));
    });
  }

  function hubLineCount(text, max) {
    var probe = svgWrapText(null, text, 0, 0, max, 10, {});
    return Math.max(1, probe.querySelectorAll("tspan").length);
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

    var is7s = nodes.length === 6;
    var W = 1152, H = 312, cx = 576, cy = 156, R = 124, nr = 24, coreR = 68;
    var CORE_MAX = 16;

    // Hide the separate value only when the summary references it and all whole copies survive the wrap.
    // If an equal figure survives but another copy is cut, keep the centre value (N19-1).
    var coreSum = core.summary ? resolveTokens(core.summary, ctx, figs) : "";
    var coreSaid = false;
    if (coreF && hubCoreInSummary(core)) {
      var probe = svgWrapText(null, coreSum, 0, 0, CORE_MAX, 15, {});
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

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-hub-svg" + (is7s ? " is-7s" : ""), role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + str(core.label) + " — " + nodes.map(function (n) { return str(n.label); }).join(", "));

    var patIds = {};
    var hatchId = function (cls) { var k = cls || ""; if (!patIds[k]) patIds[k] = hubHatchPattern(svg, cls); return patIds[k]; };
    var linesLayer = svgEl("g", { "class": "vb-hub-lines" });
    var nodesLayer = svgEl("g", { "class": "vb-hub-nodes" });

    var angles = hubAngles(nodes, is7s);
    var pts = angles.map(function (a) {
      var r = a * Math.PI / 180;
      return { x: cx + R * Math.cos(r), y: cy + R * Math.sin(r), cos: Math.cos(r), sin: Math.sin(r) };
    });

    if (is7s) {
      var all = [{ x: cx, y: cy }].concat(pts);
      for (var i = 0; i < all.length; i++) {
        for (var j = i + 1; j < all.length; j++) {
          linesLayer.appendChild(svgEl("line", {
            x1: all[i].x.toFixed(1), y1: all[i].y.toFixed(1), x2: all[j].x.toFixed(1), y2: all[j].y.toFixed(1),
            "class": "vb-hub-line is-mesh"
          }));
        }
      }
    }

    nodes.forEach(function (nd, i) {
      var p = pts[i];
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
      if (!is7s) {
        linesLayer.appendChild(svgEl("line", {
          x1: cx, y1: cy, x2: p.x.toFixed(1), y2: p.y.toFixed(1),
          "class": "vb-hub-line" + stateCls
        }));
      }

      var g = svgEl("g", { "class": "vb-hub-node" + stateCls });
      var titleNode = svgEl("title", {});
      titleNode.textContent = str(nd.label) +
        (nd.group ? " [" + str(nd.group) + "]" : "") +
        (nf ? ": " + formatValue(nf) : "") +
        (nd.summary ? " — " + str(nd.summary) : "") +
        (isGap ? " (" + w2t("chưa làm rõ", "not yet clarified") + ")" : "");
      g.appendChild(titleNode);
      g.appendChild(svgEl("circle", {
        cx: p.x.toFixed(1), cy: p.y.toFixed(1), r: nr,
        "class": "vb-hub-node-dot" + stateCls
      }));

      // The words sit outside the circle, beside it: to the right on the right half and at the top, to the
      // left on the left half and at the bottom (as in the 7S figure).
      var right = p.cos > 0.01 || (Math.abs(p.cos) <= 0.01 && p.sin < 0);
      var tx = right ? p.x + nr + 12 : p.x - nr - 12;
      var anchor = right ? "start" : "end";
      var items = [];
      var sName = hubSName(nd);
      if (sName) {
        items.push({ lines: 1, lh: 18, draw: function (gg, x, y, a) {
          var st = svgEl("text", { x: x.toFixed(1), y: y.toFixed(1), "text-anchor": a, "font-size": 14, "class": "vb-hub-node-s" });
          st.textContent = sName;
          gg.appendChild(st);
        } });
      }
      items.push({ lines: hubLineCount(nd.label, 24), lh: 19, draw: function (gg, x, y, a) {
        svgWrapText(gg, str(nd.label), x.toFixed(1), y.toFixed(1), 24, 19, {
          "text-anchor": a, "font-size": 16, "class": "vb-hub-node-label" + stateCls
        });
      } });
      if (nd.ref) {
        items.push({ lines: 1, lh: 19, draw: function (gg, x, y, a) {
          var v = svgEl("text", { x: x.toFixed(1), y: y.toFixed(1), "text-anchor": a, "font-size": 15,
            "class": "vb-hub-node-val" + (!nf ? " is-missing" : "") });
          v.textContent = nf ? figText(nf, true) : "?";
          gg.appendChild(v);
          if (isEstimate(nf)) hubHatchUnder(gg, v, 19, 15, v.textContent, hatchId());
        } });
      }
      if (isGap) {
        var gapLabel = w2t("Chưa làm rõ", "Not yet clarified");
        items.push({ lines: 1, lh: 19, draw: function (gg, x, y, a) {
          // The gap form (D5): a dashed ring before the words, no pill.
          var gx = a === "start" ? x + 16 : x;
          svgGapRing(gg, gx, y, 14, a, gapLabel);
          var gt = svgEl("text", { x: gx.toFixed(1), y: y.toFixed(1), "text-anchor": a, "font-size": 14, "class": "vb-hub-gap-text" });
          gt.textContent = gapLabel;
          gg.appendChild(gt);
        } });
      } else if (nd.summary) {
        items.push({ lines: hubLineCount(nd.summary, 32), lh: 18, draw: function (gg, x, y, a) {
          svgWrapText(gg, str(nd.summary), x.toFixed(1), y.toFixed(1), 32, 18, {
            "text-anchor": a, "font-size": 14, "class": "vb-hub-node-sub"
          });
        } });
      }
      hubTextBlock(g, items, tx, p.y, anchor);
      nodesLayer.appendChild(g);
    });

    svg.appendChild(linesLayer);
    svg.appendChild(nodesLayer);

    var coreG = svgEl("g", { "class": "vb-hub-core" });
    var coreTitle = svgEl("title", {});
    coreTitle.textContent = str(core.label) + (coreF ? ": " + formatValue(coreF) : "") + (coreSum ? " — " + coreSum : "");
    coreG.appendChild(coreTitle);
    coreG.appendChild(svgEl("circle", { cx: cx, cy: cy, r: coreR, "class": "vb-hub-core-box" }));
    var citems = [];
    if (hubSName(core)) {
      citems.push({ lines: 1, lh: 17, draw: function (gg, x, y) {
        var cs = svgEl("text", { x: x, y: y.toFixed(1), "text-anchor": "middle", "font-size": 13, "class": "vb-hub-core-s" });
        cs.textContent = hubSName(core);
        gg.appendChild(cs);
      } });
    }
    citems.push({ lines: hubLineCount(core.label, CORE_MAX), lh: 18, draw: function (gg, x, y) {
      svgWrapText(gg, str(core.label), x, y.toFixed(1), CORE_MAX, 18, {
        "text-anchor": "middle", "font-size": 15, "class": "vb-hub-core-label"
      });
    } });
    if (core.ref && !coreSaid) {
      citems.push({ lines: 1, lh: 26, draw: function (gg, x, y) {
        var cVal = svgEl("text", { x: x, y: y.toFixed(1), "text-anchor": "middle", "font-size": 20, "class": "vb-hub-core-val" });
        cVal.textContent = coreF ? figText(coreF, true) : "?";
        gg.appendChild(cVal);
      } });
    }
    if (coreSum) {
      citems.push({ lines: hubLineCount(coreSum, CORE_MAX), lh: 17, draw: function (gg, x, y) {
        svgWrapText(gg, coreSum, x, y.toFixed(1), CORE_MAX, 17, {
          "text-anchor": "middle", "font-size": 14, "class": "vb-hub-core-sub"
        });
      } });
    }
    hubTextBlock(coreG, citems, cx, cy, "middle");
    if (isEstimate(coreF)) {
      var cv = figText(coreF, true);
      hubHatchUnder(coreG, coreG.querySelector(".vb-hub-core-val"), 26, 20, cv, hatchId("on-deep"));
      hubHatchUnder(coreG, coreG.querySelector(".vb-hub-core-sub"), 17, 14, cv, hatchId("on-deep"));
    }
    svg.appendChild(coreG);
    fig.appendChild(svg);

    // The hard and soft key (the 7S fills) goes to the footer: a plain swatch and words, no pill.
    var hardN = nodes.filter(function (n) { return hubGroupKind(n.group) === "primary"; });
    var softN = nodes.filter(function (n) { return hubGroupKind(n.group) === "secondary"; });
    var hubKeys = [];
    // The footer says each group in the mock's short words; the headings of the tech list keep the long form.
    var short = function (label) { return label.replace(/ \((Hard|Soft|Primary|Secondary)\)$/, ""); };
    if (hardN.length) hubKeys.push(["is-hard", short(hubGroupLabel(hardN, "primary"))]);
    if (softN.length) hubKeys.push(["is-soft", short(hubGroupLabel(softN, "secondary"))]);
    footKey(fig, hubKeys);
    // The hatch marks the estimates in the figure and the footer carries its key, so the label stays for
    // screen readers only.
    if (figs.some(isEstimate)) {
      var est = el("span", "sr-only");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("hub", function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var core = isObj(b.core) ? b.core : null;
    var nodes = arr(b.nodes).filter(isObj);
    if (!core || !str(core.label) || !nodes.length) return fallbackBlock(b, ctx);
    if (ctx.role === "doc") return hubDoc(b, ctx, core, nodes);
    return withPhoneList(hubBoard(b, ctx, core, nodes), b, ctx, function (bb, dc) { return hubDoc(bb, dc, core, nodes); }, true);
  });
