  // vibebiz part: cause-fishbone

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
  register("cause/fishbone", function (b, ctx) {
    return ctx.role === "doc" ? causeFishboneDoc(b, ctx) : withPhoneList(causeFishboneBoard(b, ctx), b, ctx, causeFishboneDoc, true);
  });
