  // vibebiz part: chart-bullet

  // Each band's bounds in words: poor up to the first threshold, then fair and good between thresholds.
  // Band bounds without shared endpoints (a lower band stops "under" the next one's start),
  // then the scale maximum when it is a figure above the last band; returned as up to two lines,
  // the second ending with "…" when bounds are left out (the tech view and phone list keep them all).
  // The stretch above the top band, named explicitly so no reading is left without a meaning (UI round 4):
  // the recorded cutoffs stay as they are. Empty when the top band reaches the scale maximum.
  function w3BandTail(bandFs, maxF) {
    var top = bandFs.length === 3 ? bandFs[2] : null;
    if (!isNum(top) || !isNum(bandFs[1])) return "";
    if (isNum(maxF) && maxF.value <= top.value) return "";
    return w3t("Trên ", "Above ") + figText(top, true) + w3t(": chưa xếp dải", ": no band set");
  }

  function w3BandBounds(bandFs, maxF, all) {
    var names = [w3t("Kém", "Poor"), w3t("Đạt", "Fair"), w3t("Tốt", "Good")];
    var parts = [];
    var last = bandFs.length - 1;
    bandFs.forEach(function (bf, i) {
      if (!isNum(bf)) return;
      var prev = i > 0 ? bandFs[i - 1] : null;
      if (i === 0) parts.push(names[0] + " < " + figText(bf, true));
      else if (isNum(prev)) parts.push(names[i] + " " + figText(prev, true) + " – " + (i < last ? w3t("dưới ", "under ") : "") + figText(bf, true));
    });
    var top = bandFs[last];
    var tail = w3BandTail(bandFs, maxF);
    if (parts.length && tail) parts.push(tail);
    if (parts.length && isNum(maxF) && isNum(top) && maxF.value > top.value) {
      parts.push(w3t("Thang tối đa ", "Scale max ") + figText(maxF, true));
    }
    // Lines of whole segments, so a bound never splits across lines.
    var lines = [];
    parts.forEach(function (p) {
      var cur = lines.length ? lines[lines.length - 1] : null;
      if (cur !== null && (cur + "; " + p).length <= 78) lines[lines.length - 1] = cur + "; " + p;
      else lines.push(p);
    });
    if (all || lines.length <= 2) return lines;
    var second = lines[1];
    while (second.length + 2 > 78 && second.lastIndexOf("; ") > 0) second = second.slice(0, second.lastIndexOf("; "));
    return [lines[0], second + " …"];
  }

  function chartBullet(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var figs = [];
    var missing = [];

    var rowsData = items.map(function (it) {
      var af = useFig(ctx, str(it.actual_ref));
      var tf = useFig(ctx, str(it.target_ref));
      var mf = it.max_ref ? useFig(ctx, str(it.max_ref)) : null;
      figs.push(af, tf);
      if (mf) figs.push(mf);
      if (!af) missing.push(str(it.actual_ref));
      if (!tf) missing.push(str(it.target_ref));
      if (it.max_ref && !mf) missing.push(str(it.max_ref));

      // Thresholds come only from band_refs: [poor, fair, good] in ascending order.
      var bandIds = arr(it.band_refs).slice(0, 3);
      var bandFs = bandIds.map(function (bid) {
        var idStr = str(bid);
        if (!idStr) return null;
        var bf = useFig(ctx, idStr);
        figs.push(bf);
        if (!bf) missing.push(idStr);
        return bf;
      });
      return { item: it, lab: resolveTokens(it.label, ctx), af: af, tf: tf, mf: mf, bandFs: bandFs, bandIds: bandIds };
    });

    if (ctx.role === "doc") {
      var hasMaxCol = rowsData.some(function (rd) { return !!rd.item.max_ref; });
      var rows = rowsData.map(function (rd) {
        var rAct = w3WithPeriod(ctx, w3ValSpan(ctx, str(rd.item.actual_ref), false));
        var rTgt = w3WithPeriod(ctx, w3ValSpan(ctx, str(rd.item.target_ref), false));
        var bandFrag = document.createDocumentFragment();
        var validBands = rd.bandIds.filter(Boolean);
        if (validBands.length) {
          // Each band named with its bounds: poor below the first threshold, fair and good between thresholds.
          var bandNames = [w3t("Kém", "Poor"), w3t("Đạt", "Fair"), w3t("Tốt", "Good")];
          var firstBand = true;
          rd.bandIds.forEach(function (bid, bi) {
            if (!bid) return;
            var prevId = bi > 0 ? rd.bandIds[bi - 1] : null;
            if (bi > 0 && !prevId) return;
            var line = el("span", "vb-bullet-range");
            line.appendChild(document.createTextNode(bandNames[bi] + (bi === 0 ? " < " : " ")));
            if (bi > 0) {
              line.appendChild(w3ValSpan(ctx, str(prevId), false).node);
              line.appendChild(document.createTextNode(" – " + (bi < rd.bandIds.length - 1 ? w3t("dưới ", "under ") : "")));
            }
            line.appendChild(w3ValSpan(ctx, str(bid), false).node);
            if (!firstBand) bandFrag.appendChild(document.createTextNode("; "));
            bandFrag.appendChild(line);
            firstBand = false;
          });
          var tail = w3BandTail(rd.bandFs, rd.mf);
          if (tail) {
            bandFrag.appendChild(document.createTextNode("; "));
            bandFrag.appendChild(el("span", "vb-bullet-range", tail));
          }
        } else {
          bandFrag.appendChild(document.createTextNode("—"));
        }
        var rowFigs = [rd.af, rd.tf, rd.mf].concat(rd.bandFs);
        var cells = [
          str(rd.item.label),
          { cls: "num-cell", node: rAct.node },
          { cls: "num-cell", node: rTgt.node },
          { cls: "vb-bullet-ranges", node: bandFrag }
        ];
        // The scale maximum shows with its value and badge, as on the board.
        if (hasMaxCol) cells.push(rd.item.max_ref ? { cls: "num-cell", node: w3ValSpan(ctx, str(rd.item.max_ref), false).node } : "—");
        var rowSrc = w3CollectSources(rowFigs, b.source);
        // The actual and target name their periods beside them, so the provenance line names only the row's
        // other periods (the bands', the maximum's), and none when there are none (N15-3).
        var saidP = ctx.seriesPeriod ? [rAct.f, rTgt.f].filter(function (f) { return f && str(f.period); })
          .map(function (f) { return str(f.period); }) : [];
        var restP = saidP.length ? w3CollectPeriods(rowFigs.filter(function (f) { return f && saidP.indexOf(str(f.period)) < 0; }), "") : null;
        var rowPeriod = restP === null ? (w3CollectPeriods(rowFigs, b.period) || "—") : restP;
        return {
          _hl: rd.item.highlight === true,
          cells: cells,
          _src: rowSrc,
          // Provenance sits on its own line below the comparison (UI round 4), not in narrow columns.
          prov: t("source") + ": " + (rowSrc || "—") + (rowPeriod ? "; " + t("period") + ": " + rowPeriod : "")
        };
      });
      // Provenance every row shares is said once, in the block's source note; when the figures' shared
      // source is not the block's own, the note names it too (code review round 9 F2).
      var sharedSrc = null;
      if (rows.every(function (r) { return r.prov === rows[0].prov; })) {
        sharedSrc = rows[0]._src;
        rows.forEach(function (r) { delete r.prov; });
      }
      var bulletDoc = w3DocTable(b, [
        w3t("Chỉ tiêu", "Metric"),
        w3t("Thực tế", "Actual"),
        w3t("Mục tiêu", "Target"),
        w3t("Dải ngưỡng", "Bands")
      ].concat(hasMaxCol ? [w3t("Thang tối đa", "Scale max")] : []), rows, figs, ctx, "vb-bullet-doc");
      var cap = bulletDoc.lastChild;
      if (sharedSrc && str(b.source) && sharedSrc !== str(b.source) && cap && cap.tagName && cap.tagName.toLowerCase() === "figcaption") {
        cap.appendChild(document.createTextNode("; " + w3t("số liệu theo", "figures from") + ": " + sharedSrc));
      }
      return bulletDoc;
    }

    return bulletV4(b, ctx, rowsData, figs, missing);
  }

  // Board v4 (part 1 mock chart-bullet, Fio chose A 10/12): a left column with the name and the actual as a
  // big figure; bands --band-1/2/3 (darker is worse) with the first named by its bound; one actual colour,
  // a fully rounded bar; the target dashed --target-ink and named above; the unbanded tail a dashed box;
  // band edges as ticks under the bands. A row whose bounds have no room lists them under the chart.
  function bulletV4(b, ctx, rowsData, figs, missing) {
    var fig = el("figure", "vc-fig vb-bullet-wrap");
    var per = function (fs) { return vcPeriods(fs.filter(Boolean), "").join(", "); };
    var ap = per(rowsData.map(function (rd) { return rd.af; })), tp = per(rowsData.map(function (rd) { return rd.tf; }));
    var extra = [ap ? w3t("Thực tế ", "Actual ") + ap : "", tp ? w3t("mục tiêu cho ", "target for ") + tp : ""].filter(Boolean).join("; ");
    var head = el("p", "vc-h", str(b.title));
    fig.appendChild(head);
    if (extra) fig.appendChild(el("p", "vc-u", extra));
    var W = vcWidth(ctx), n = rowsData.length, RH = n >= 3 ? 88 : 96;
    var LX = Math.round(W / 3), PR = W - 72;
    // A name on more than one line pushes its row down by the extra lines, so the big figure never sits on it.
    var LBL_MAX = Math.max(12, Math.floor((LX - 48) / 9));
    var extras = rowsData.map(function (rd) { return (vcLines(rd.lab, LBL_MAX).length - 1) * 20; });
    var tops = [], H = 0;
    extras.forEach(function (x) { tops.push(H); H += RH + x; });
    var svg = vcSvg(W, H, (b.title ? str(b.title) + ": " : "") + rowsData.map(function (rd) {
      return rd.lab + " " + (rd.af ? formatValue(rd.af) : "?") + " / " + (rd.tf ? formatValue(rd.tf) : "?");
    }).join(", "));
    svg.setAttribute("class", "vc vb-bullet-svg");
    var est = false, tail = false, unfit = [];
    // The unbanded stretch is named in the plot like a band; the footer key names it only where that name does not fit.
    var tailName = w3t("ngoài dải", "no band");
    var bandCls = ["is-poor", "is-ok", "is-good"], bandFill = ["vc-b1", "vc-b2", "vc-b3"];
    rowsData.forEach(function (rd, i) {
      var T = tops[i];
      var hl = rd.item.highlight === true;
      vcWrap(svg, rd.lab, 0, T + 16, LBL_MAX, 20, "vc-lb vb-bullet-label" + (hl ? " is-hl" : ""));
      T += extras[i];
      if (isNum(rd.af)) {
        var fp = figParts(rd.af, true);
        var big = svgEl("text", { x: 0, y: T + 64, "class": "vb-bullet-fig" });
        big.textContent = fp.num;
        svg.appendChild(big);
        var bw = vcTW(fp.num, 40, true);
        if (fp.rest) vcT(svg, bw + 10, T + 64, "vc-tk vb-bullet-unit", fp.rest);
        if (isEstimate(rd.af)) { vcHz(svg, svg, 0, T + 64, Math.min(bw, 64)); est = true; }
      } else vcGap(svg, 0, T + 60, rd.item.actual_ref, ctx);
      var vals = [];
      if (isNum(rd.af) && rd.af.value > 0) vals.push(rd.af.value);
      if (isNum(rd.tf) && rd.tf.value > 0) vals.push(rd.tf.value);
      rd.bandFs.forEach(function (bf) { if (isNum(bf) && bf.value > 0) vals.push(bf.value); });
      var rMax = isNum(rd.mf) && rd.mf.value > 0 ? Math.max(rd.mf.value, maxOf(vals.concat(0))) : (vals.length ? maxOf(vals) * 1.1 : 1);
      var px = function (v) { return LX + clamp(v / rMax, 0, 1) * (PR - LX); };
      var unit = rd.af ? figParts(rd.af, true) : null;
      var tickText = function (f) { return figParts(f, true).num.replace(/%$/, ""); };
      // Bands, each in its own slot: a missing threshold leaves its band undrawn instead of shifting the others.
      var prevX = LX, prevV = 0, ticks = [[LX, "0"]], names = [], fits = true;
      rd.bandFs.forEach(function (bf, bi) {
        if (!isNum(bf)) { prevX = null; return; }
        var endX = px(bf.value);
        if (prevX !== null && endX - prevX > 2) {
          // The bands meet straight; the row is round only at its free end, the last band's or the tail's.
          var end = PR - endX <= 5 && !rd.bandFs.slice(bi + 1).some(isNum);
          var r = svgEl("path", { d: vcBar(+(prevX + (bi ? 1 : 0)).toFixed(1), T + 32, +(endX - prevX - (bi ? 1 : 0) - 1).toFixed(1), 40, "right", end ? 8 : 0),
            "class": "vb-bullet-band " + bandCls[bi] + " " + bandFill[bi] });
          svg.appendChild(r);
          var nm = bi === 0 ? w3t("kém dưới ", "poor under ") + figParts(bf, true).num : (bi === 1 ? w3t("đạt", "fair") : w3t("tốt", "good"));
          names.push([prevX + 8, nm, endX - prevX - 16, bi]);
        }
        ticks.push([endX, tickText(bf)]);
        prevX = endX; prevV = bf.value;
      });
      var lastX = ticks[ticks.length - 1][0];
      if (rd.bandFs.length && PR - lastX > 5) {
        svg.appendChild(svgEl("path", { d: vcBar(+(lastX + 3).toFixed(1), T + 33, +(PR - lastX - 4).toFixed(1), 38, "right"), "class": "vb-bullet-tail" }));
        if (vcTW(tailName, 14, true) <= PR - lastX - 16) names.push([lastX + 8, tailName, PR - lastX - 16, 3]);
        else tail = true;
      }
      if (isNum(rd.af)) {
        // The fill is as long as its value, never longer: a short one shrinks its corners, a zero draws none.
        var aw = +(px(rd.af.value) - LX).toFixed(1);
        if (aw > 0) svg.appendChild(svgEl("path", { d: vcBar(LX, T + 40, aw, 16, "right"), "class": "vb-bullet-actual" + (hl ? " is-hl" : "") }));
      }
      names.forEach(function (nm) {
        if (vcTW(nm[1], 14, true) <= nm[2]) vcT(svg, nm[0], T + 70, "vb-bullet-bname" + (nm[3] === 0 ? " is-b1" : ""), nm[1]);
        else if (nm[3] === 0) fits = false;
      });
      if (isNum(rd.tf)) {
        var tx = px(rd.tf.value);
        vcLine(svg, tx, T + 22, tx, T + 78, "vc-tg vb-bullet-target");
        var tl = w3t("Mục tiêu ", "Target ") + figText(rd.tf, true), tw = vcTW(tl, 14, true);
        var lx = Math.min(tx + 4, W) - tw;
        vcT(svg, lx, T + 14, "vc-tl", tl);
        if (isEstimate(rd.tf)) { vcHz(svg, svg, lx + tw - 48, T + 14, 48); est = true; }
      }
      // Ticks: 0, every band edge, and the scale end with its unit beyond the plot.
      var maxT = (isNum(rd.mf) ? figText(rd.mf, true) : (unit && unit.rest ? unit.rest : ""));
      var lastEnd = -Infinity;
      ticks.forEach(function (tk, ti) {
        var w = vcTW(tk[1], 12, false), x0 = ti ? tk[0] - w / 2 : tk[0];
        if (x0 < lastEnd + 8 || x0 + w > PR + 4) { fits = false; return; }
        vcT(svg, x0, T + 88, "vc-tk", tk[1]);
        lastEnd = x0 + w;
      });
      if (maxT && vcTW(maxT, 12, false) <= W - PR - 12) vcT(svg, PR + 12, T + 88, "vc-tk", maxT); else if (maxT) fits = false;
      if (!fits) unfit.push(rd);
    });
    fig.appendChild(svg);
    if (unfit.length) {
      var list = el("div", "vb-chart-legend vb-bullet-vals");
      unfit.forEach(function (rd) {
        list.appendChild(el("span", "vb-bullet-bounds", rd.lab + ": " + w3BandBounds(rd.bandFs, rd.mf, true).join("; ")));
      });
      fig.appendChild(list);
    }
    // The target is named on its line and the actual by its figure, so the footer key names only the dashed
    // box of an unbanded stretch too short to carry its name.
    if (tail) footKey(fig, [["is-open", w3t("Ngoài dải", "No band")]]);
    if (est || figs.some(isEstimate)) vcEstFlag(fig);
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("chart/bullet", function (b, ctx) {
    return ctx.role === "doc" ? chartBullet(b, ctx) : withPhoneList(chartBullet(b, ctx), b, ctx, chartBullet, false);
  });
