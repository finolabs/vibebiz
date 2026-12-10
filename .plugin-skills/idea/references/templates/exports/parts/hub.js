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
        // The gap form (D5): a dashed ring before the words, no pill.
        var half = gapLabel.length * 3.6;
        g.appendChild(svgEl("circle", {
          cx: (nx - half - 2).toFixed(1), cy: (ny + 23.5).toFixed(1), r: 6,
          "class": "vb-hub-gap-ring"
        }));
        var gapTxt = svgEl("text", {
          x: (nx + 8).toFixed(1), y: (ny + 28.5).toFixed(1),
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

  register("hub", function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var core = isObj(b.core) ? b.core : null;
    var nodes = arr(b.nodes).filter(isObj);
    if (!core || !str(core.label) || !nodes.length) return fallbackBlock(b, ctx);
    if (ctx.role === "doc") return hubDoc(b, ctx, core, nodes);
    return withPhoneList(hubBoard(b, ctx, core, nodes), b, ctx, function (bb, dc) { return hubDoc(bb, dc, core, nodes); }, true);
  });
