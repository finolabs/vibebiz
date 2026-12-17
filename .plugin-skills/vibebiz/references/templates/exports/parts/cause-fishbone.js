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

  // Board v4 (part 1 mock cause-fishbone): the standard fishbone across the block. A 2 px spine runs into the
  // head on the right (an ink-ruled box, 18 px); the bones (1.5 px) meet it at evenly spaced points, alternating
  // above and below, each named at its outer end (18 px); causes (16 px) end at their twigs, the figure bold
  // right after the words, hatched when estimated. Marked branches take the accent on bone and name, a marked
  // cause is bold; the rest are --mark-2. Period once in the block head.
  function causeFishboneBoard(b, ctx) {
    var branches = arr(b.branches).filter(isObj);
    if (!branches.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vc-fig vb-fishbone-wrap");
    var figs = [], missing = [], est = false;
    var headFigs = [];
    branches.forEach(function (br) { arr(br.causes).forEach(function (c) { if (isObj(c) && c.ref && figOf(str(c.ref))) headFigs.push(figOf(str(c.ref))); }); });
    vcHead(fig, b, null, headFigs);
    var W = vcWidth(ctx), H = 280, spineY = 148, n = branches.length;
    var headW = 208, headH = 80, E = W - headW - 16;
    var lean = 0.93 * (spineY - 28);
    var first = Math.min(E - 40, 368), pitch = n > 1 ? Math.min(176, (E - 40 - first) / (n - 1)) : 0;
    var svg = vcSvg(W, H, (b.title ? str(b.title) + ": " : "") + resolveTokens(b.problem, ctx) + "; " +
      branches.map(function (br) { return resolveTokens(br.category, ctx); }).join(", "));
    svg.setAttribute("class", "vc vb-fishbone-svg");
    vcLine(svg, 0, spineY, E - 10, spineY, "vb-fishbone-spine");
    svg.appendChild(svgEl("polygon", { points: E + "," + spineY + " " + (E - 12) + "," + (spineY - 6) + " " + (E - 12) + "," + (spineY + 6), "class": "vb-fishbone-arrow" }));
    var hx = W - headW;
    svg.appendChild(svgEl("rect", { x: hx + 0.75, y: spineY - headH / 2, width: headW - 1.5, height: headH, rx: 18, "class": "vb-fishbone-head" }));
    var prob = resolveTokens(b.problem, ctx, figs), pmax = prob.length > 16 ? Math.ceil(prob.length / 2) + 1 : 18;
    vcWrap(svg, prob, hx + headW / 2, spineY + 7 - (vcLines(prob, pmax).length - 1) * 12, pmax, 24, "vb-fishbone-head-label", "middle");
    branches.forEach(function (br, i) {
      var hl = br.highlight === true, top = i % 2 === 0;
      var ax = E - 40 - (n - 1 - i) * pitch, endY = top ? 28 : H - 28;
      var boneX = function (y) { return ax - lean * Math.abs(spineY - y) / Math.abs(spineY - endY); };
      var g = svgEl("g", { "class": "vb-fishbone-branch" + (hl ? " is-hl" : "") });
      vcLine(g, boneX(endY), endY, ax, spineY, "vb-fishbone-rib");
      vcT(g, boneX(endY), top ? 18 : H - 4, "vb-fishbone-cat", resolveTokens(br.category, ctx, figs), "middle");
      var causes = arr(br.causes), N = Math.max(1, causes.length);
      var step = Math.min(48, (spineY - 28 - 32) / N);
      causes.forEach(function (c, k) {
        var o = isObj(c) ? c : { text: c };
        var cHl = o.highlight === true;
        var cf = o.ref ? useFig(ctx, str(o.ref)) : null;
        if (o.ref) { figs.push(cf); if (!cf) missing.push(str(o.ref)); }
        var y = top ? spineY - 40 - (N - 1 - k) * step : spineY + 40 + k * step, bx = boneX(y);
        vcLine(g, bx - 24, y, bx, y, "vb-fishbone-twig");
        var words = resolveTokens(o.text, ctx, figs), num = cf ? figText(cf, true) : (o.ref ? "?" : "");
        var cg = svgEl("g", { "class": "vb-fishbone-cause" + (cHl ? " is-hl" : "") });
        var tn = svgEl("title", {});
        tn.textContent = resolveTokens(br.category, ctx) + ": " + resolveTokens(o.text, ctx) + (cf ? " " + formatValue(cf) : "");
        cg.appendChild(tn);
        // A cause too long for the room left of its bone (to the edge, or to the bone two places back) wraps
        // onto a line above; the figure stays on the last line.
        var tx = bx - 32, room = i < 2 ? tx : 2 * pitch - 64, lines = vcLines(words, Math.max(12, Math.floor(room / 8.5) - num.length - 1));
        if (!lines.length) lines = [""];
        lines.slice(0, -1).forEach(function (ln, li) { vcT(cg, tx, y + 5 - 20 * (lines.length - 1 - li), cHl ? "vc-lb" : "vc-l", ln, "end"); });
        var txt = svgEl("text", { x: tx.toFixed(1), y: (y + 5).toFixed(1), "class": cHl ? "vc-lb" : "vc-l", "text-anchor": "end" });
        txt.appendChild(document.createTextNode(lines[lines.length - 1] + (num ? " " : "")));
        if (num) { var ns = svgEl("tspan", { "class": "vb-fishbone-num" }); ns.textContent = num; txt.appendChild(ns); }
        cg.appendChild(txt);
        if (cf && isEstimate(cf)) { vcHz(cg, svg, tx, y + 5, vcTW(num, 16, true), "end"); est = true; }
        g.appendChild(cg);
      });
      svg.appendChild(g);
    });
    fig.appendChild(svg);
    if (est || figs.some(isEstimate)) vcEstFlag(fig);
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("cause/fishbone", function (b, ctx) {
    return ctx.role === "doc" ? causeFishboneDoc(b, ctx) : withPhoneList(causeFishboneBoard(b, ctx), b, ctx, causeFishboneDoc, true);
  });
