  // ---- Wave 3 rich layout blocks: canvas (fit/buckets/scorecard), flow (sipoc/value-chain), multi-level tree, chart (slope/bullet) ----

  function w3t(vi, en) {
    return isVi ? vi : en;
  }

  function w3GapMark(gapVal, ctx) {
    var field = typeof gapVal === "string" ? gapVal : "";
    if (field && ctx.shownGaps && ctx.shownGaps.indexOf(field) < 0) ctx.shownGaps.push(field);
    return gapBadge(field, ctx);
  }

  function w3ChartNote(b, figs, ctx, periodsShown) {
    if (ctx.role !== "doc" && ctx.sources && str(b.source) && ctx.sources.indexOf(str(b.source)) < 0) {
      ctx.sources.push(str(b.source));
    }
    var cap = periodsShown ? chartCaption(str(b.source) || w3CollectSources(figs, ""), []) :
      chartCaption(b.source, figs);
    var hasPeriod = figs.some(function (f) { return f && f.period; });
    if (!hasPeriod && b.period) {
      cap.appendChild(document.createTextNode("; " + t("periodLower") + ": " + resolveTokens(b.period)));
    }
    return cap;
  }

  function w3CollectSources(figList, fallbackSource) {
    var seen = [];
    figList.forEach(function (f) {
      if (f && f.source && seen.indexOf(str(f.source)) < 0) seen.push(str(f.source));
    });
    if (!seen.length && fallbackSource) seen.push(str(fallbackSource));
    return seen.join("; ");
  }

  function w3CollectPeriods(figList, fallbackPeriod) {
    var seen = [];
    figList.forEach(function (f) {
      if (f && f.period && seen.indexOf(str(f.period)) < 0) seen.push(str(f.period));
    });
    if (!seen.length && fallbackPeriod) seen.push(str(fallbackPeriod));
    return seen.join(", ");
  }

  function w3ValSpan(ctx, id, short) {
    var f = useFig(ctx, str(id));
    if (!f) return { f: null, node: el("span", "missing", t("missingFigure", { id: str(id) })) };
    var wrap = document.createDocumentFragment();
    var val = el("span", "fig-inline", short ? figText(f, true) : formatValue(f));
    val.setAttribute("data-figure", str(id));
    wrap.appendChild(val);
    if (isEstimate(f)) wrap.appendChild(estimateBadge());
    return { f: f, node: wrap };
  }

  // The figure's own period beside its value (UI round 8): two series of one metric (actual and target,
  // before and after) are read in place without the register. Only the figure's existing period is shown.
  function w3WithPeriod(ctx, span) {
    if (ctx && ctx.seriesPeriod && span.f && str(span.f.period)) {
      // Value, then its period, then any badge.
      var kids = Array.prototype.slice.call(span.node.childNodes);
      var node = document.createDocumentFragment();
      node.appendChild(kids[0]);
      node.appendChild(el("span", "vb-val-period", resolveTokens(span.f.period)));
      kids.slice(1).forEach(function (k) { node.appendChild(k); });
      span.node = node;
    }
    return span;
  }

  // The one period every figure of a series shares, or "" when they differ or one is missing.
  function w3SeriesPeriod(fs) {
    var p = fs.length && fs[0] ? str(fs[0].period) : "";
    return p && fs.every(function (f) { return f && str(f.period) === p; }) ? p : "";
  }

  function w3ToneClass(tone, allowed, defTone) {
    var s = str(tone);
    return allowed.indexOf(s) >= 0 ? s : defTone;
  }

  function w3NiceDomain(vals, includeZero) {
    var arrVals = vals.filter(function (v) { return typeof v === "number" && isFinite(v); });
    if (includeZero) arrVals.push(0);
    if (!arrVals.length) return [0, 1];
    var lo = minOf(arrVals);
    var hi = maxOf(arrVals);
    if (lo === hi) {
      var pad = Math.max(1, Math.abs(lo) * 0.2);
      return [lo - pad, hi + pad];
    }
    var span = hi - lo;
    return [lo - span * 0.1, hi + span * 0.12];
  }

  function w3DocTable(b, columns, rows, figs, ctx, cls) {
    var fig = el("figure", "chart vb-chart-doc" + (cls ? " " + cls : ""));
    addNote(fig, blockTitle(b, ctx));
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    // A series heading may carry its period: { text, period }; the period is a unit of its own, so a narrow
    // heading puts it on its own line rather than breaking inside "2026-Q4" (UI round 9).
    columns.forEach(function (c) {
      if (!isObj(c)) { hr.appendChild(el("th", null, resolveTokens(c, ctx))); return; }
      var th = el("th", str(c.cls) || null, resolveTokens(c.text, ctx));
      if (str(c.period)) {
        th.appendChild(el("span", "vb-th-sep", " · "));
        th.appendChild(el("span", "vb-th-period", resolveTokens(c.period)));
      }
      hr.appendChild(th);
    });
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    rows.forEach(function (row) {
      var tr = el("tr");
      if (row._hl) tr.className = "is-hl";
      row.cells.forEach(function (cell) {
        var td = el("td");
        if (cell && cell.cls) td.className = cell.cls;
        if (cell && cell.node) td.appendChild(cell.node);
        else td.appendChild(richText(cell, ctx));
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
      if (row.prov) {
        var pr = el("tr", "vb-row-prov" + (row._hl ? " is-hl" : ""));
        var pc = el("td", null, resolveTokens(row.prov));
        pc.setAttribute("colspan", String(columns.length));
        pr.appendChild(pc);
        tbody.appendChild(pr);
      }
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    fig.appendChild(tblWrap);
    addNote(fig, w3ChartNote(b, figs, ctx));
    return fig;
  }

  // ---- 1. Canvas block (fit, buckets, scorecard) ----

  function w3CanvasItemNode(it, ctx, figs, short) {
    var o = isObj(it) ? it : { text: it };
    var frag = document.createDocumentFragment();
    if (o.group) {
      frag.appendChild(el("span", "vb-fit-group", resolveTokens(o.group, ctx)));
    }
    if (o.ref) {
      var res = w3ValSpan(ctx, str(o.ref), short);
      figs.push(res.f);
      frag.appendChild(res.node);
      if (o.text) frag.appendChild(document.createTextNode(" · "));
    }
    if (o.text) frag.appendChild(richText(o.text, ctx));
    if (o.gap) {
      frag.appendChild(document.createTextNode(" "));
      frag.appendChild(w3GapMark(o.gap, ctx));
    }
    if (!o.ref && !o.text && !o.gap) frag.appendChild(gapBadge());
    return frag;
  }

  function canvasFitDoc(b, ctx) {
    var valSide = isObj(b.value_side) ? b.value_side : {};
    var custSide = isObj(b.customer_side) ? b.customer_side : {};
    var valItems = arr(valSide.items);
    var custItems = arr(custSide.items);
    var matches = arr(b.matches).filter(isObj);
    if (!valItems.length && !custItems.length) return fallbackBlock(b, ctx);

    var box = el("div", "vb-canvas-doc vb-fit-doc");
    addNote(box, blockTitle(b, ctx, "block-title"));
    var figs = [];

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, resolveTokens(valSide.label, ctx) || w3t("Giá trị đề xuất", "Value side")));
    hr.appendChild(el("th", null, resolveTokens(custSide.label, ctx) || w3t("Phía khách hàng", "Customer side")));
    hr.appendChild(el("th", null, w3t("Điểm khớp", "Alignment / Note")));
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    var matchedVal = {};
    var matchedCust = {};

    matches.forEach(function (m, idx) {
      var vi = typeof m.value_index === "number" ? m.value_index : -1;
      var ci = typeof m.customer_index === "number" ? m.customer_index : -1;
      if (vi >= 0 && vi < valItems.length) matchedVal[vi] = true;
      if (ci >= 0 && ci < custItems.length) matchedCust[ci] = true;

      var tr = el("tr", "is-hl");
      var tdV = el("td");
      if (vi >= 0 && vi < valItems.length) tdV.appendChild(w3CanvasItemNode(valItems[vi], ctx, figs, false));
      else tdV.textContent = "—";
      tr.appendChild(tdV);

      var tdC = el("td");
      if (ci >= 0 && ci < custItems.length) tdC.appendChild(w3CanvasItemNode(custItems[ci], ctx, figs, false));
      else tdC.textContent = "—";
      tr.appendChild(tdC);

      var tdN = el("td");
      tdN.appendChild(el("span", "vb-pill vb-pill-medium", "#" + String(idx + 1)));
      if (m.note) {
        tdN.appendChild(document.createTextNode(" "));
        tdN.appendChild(richText(m.note, ctx));
      }
      tr.appendChild(tdN);
      tbody.appendChild(tr);
    });

    var unV = [];
    valItems.forEach(function (it, i) { if (!matchedVal[i]) unV.push(it); });
    var unC = [];
    custItems.forEach(function (it, i) { if (!matchedCust[i]) unC.push(it); });
    var maxUn = Math.max(unV.length, unC.length);
    for (var u = 0; u < maxUn; u++) {
      var trU = el("tr");
      var tdUV = el("td");
      if (u < unV.length) tdUV.appendChild(w3CanvasItemNode(unV[u], ctx, figs, false));
      else tdUV.textContent = "—";
      trU.appendChild(tdUV);
      var tdUC = el("td");
      if (u < unC.length) tdUC.appendChild(w3CanvasItemNode(unC[u], ctx, figs, false));
      else tdUC.textContent = "—";
      trU.appendChild(tdUC);
      trU.appendChild(el("td", "muted", "—"));
      tbody.appendChild(trU);
    }

    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function canvasFitBoard(b, ctx) {
    var valSide = isObj(b.value_side) ? b.value_side : {};
    var custSide = isObj(b.customer_side) ? b.customer_side : {};
    var valItems = arr(valSide.items);
    var custItems = arr(custSide.items);
    var matches = arr(b.matches).filter(isObj);
    if (!valItems.length && !custItems.length) return fallbackBlock(b, ctx);

    var fig = el("figure", "vb-canvas-wrap vb-canvas-fit-wrap");
    addNote(fig, blockTitle(b, ctx));
    var figs = [];

    var valMatchIds = {};
    var custMatchIds = {};
    matches.forEach(function (m, idx) {
      var badgeNum = idx + 1;
      if (typeof m.value_index === "number") {
        if (!valMatchIds[m.value_index]) valMatchIds[m.value_index] = [];
        valMatchIds[m.value_index].push(badgeNum);
      }
      if (typeof m.customer_index === "number") {
        if (!custMatchIds[m.customer_index]) custMatchIds[m.customer_index] = [];
        custMatchIds[m.customer_index].push(badgeNum);
      }
    });

    var grid = el("div", "vb-canvas-fit");

    function buildFitCol(side, items, matchMap, sideCls, fallbackLabel) {
      var col = el("div", "vb-fit-side " + sideCls);
      var head = el("div", "vb-fit-head");
      head.appendChild(el("div", "vb-fit-label", resolveTokens(side.label, ctx) || fallbackLabel));
      head.appendChild(el("span", "vb-fit-count", String(items.length)));
      col.appendChild(head);
      if (!items.length) {
        col.appendChild(gapBadge());
        return col;
      }
      var ul = el("ul", "vb-fit-items");
      items.forEach(function (it, idx) {
        var o = isObj(it) ? it : { text: it };
        var mNums = matchMap[idx] || [];
        var isHl = o.highlight === true || mNums.length > 0;
        var li = el("li", "vb-fit-item" + (o.highlight === true ? " is-hl" : (mNums.length ? " is-matched" : "")));
        var body = el("div", "vb-fit-item-body");
        body.appendChild(w3CanvasItemNode(o, ctx, figs, true));
        li.appendChild(body);
        if (mNums.length) {
          var badges = el("span", "vb-fit-badges");
          mNums.forEach(function (num) {
            badges.appendChild(el("span", "vb-fit-match-pill", "#" + String(num)));
          });
          li.appendChild(badges);
        } else if (isHl && o.highlight === true) {
          li.className += " is-hl";
        }
        ul.appendChild(li);
      });
      col.appendChild(ul);
      return col;
    }

    grid.appendChild(buildFitCol(valSide, valItems, valMatchIds, "is-value", w3t("Giá trị đề xuất", "Value side")));
    grid.appendChild(buildFitCol(custSide, custItems, custMatchIds, "is-customer", w3t("Phía khách hàng", "Customer side")));
    fig.appendChild(grid);

    if (matches.length) {
      var mBox = el("div", "vb-fit-matches");
      matches.forEach(function (m, idx) {
        var row = el("div", "vb-fit-match-row");
        row.appendChild(el("span", "vb-fit-match-pill", "#" + String(idx + 1)));
        var vObj = typeof m.value_index === "number" ? valItems[m.value_index] : null;
        var cObj = typeof m.customer_index === "number" ? custItems[m.customer_index] : null;
        var vTxt = isObj(vObj) ? str(vObj.text) : str(vObj);
        var cTxt = isObj(cObj) ? str(cObj.text) : str(cObj);
        var summary = el("span", "vb-fit-match-text");
        if (m.note) {
          summary.appendChild(richText(m.note, ctx));
          if (vTxt || cTxt) {
            summary.appendChild(document.createTextNode(" (" + resolveTokens([vTxt, cTxt].filter(Boolean).join(" ↔ "), ctx) + ")"));
          }
        } else {
          summary.appendChild(richText([vTxt, cTxt].filter(Boolean).join(" ↔ "), ctx));
        }
        row.appendChild(summary);
        mBox.appendChild(row);
      });
      fig.appendChild(mBox);
    }

    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  function canvasBucketsDoc(b, ctx) {
    var cols = arr(b.columns).filter(isObj);
    if (!cols.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-canvas-doc vb-buckets-doc");
    addNote(box, blockTitle(b, ctx, "block-title"));
    var figs = [];

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    [w3t("Nhóm", "Bucket"), w3t("Số lượng / Chỉ số", "Count / Metric"), w3t("Hạng mục", "Items")].forEach(function (c) {
      hr.appendChild(el("th", null, c));
    });
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    cols.forEach(function (col) {
      var tr = el("tr");
      var tdLab = el("td");
      tdLab.appendChild(el("strong", null, resolveTokens(col.label, ctx)));
      tr.appendChild(tdLab);

      var items = arr(col.items);
      var tdMeta = el("td", "num-cell");
      tdMeta.appendChild(document.createTextNode(String(items.length)));
      if (col.ref) {
        var r = w3ValSpan(ctx, str(col.ref), false);
        figs.push(r.f);
        tdMeta.appendChild(document.createTextNode(" · "));
        tdMeta.appendChild(r.node);
      }
      tr.appendChild(tdMeta);

      var tdItems = el("td");
      if (items.length) {
        var ul = el("ul", "list");
        items.forEach(function (it) {
          var o = isObj(it) ? it : { text: it };
          var li = el("li");
          if (o.ref) {
            var res = w3ValSpan(ctx, str(o.ref), false);
            figs.push(res.f);
            li.appendChild(res.node);
            if (o.text) li.appendChild(document.createTextNode(" · "));
          }
          if (o.text) li.appendChild(richText(o.text, ctx));
          if (o.gap) {
            li.appendChild(document.createTextNode(" "));
            li.appendChild(w3GapMark(o.gap, ctx));
          }
          if (!o.ref && !o.text && !o.gap) li.appendChild(gapBadge());
          ul.appendChild(li);
        });
        tdItems.appendChild(ul);
      } else {
        tdItems.appendChild(el("span", "muted", "—"));
      }
      tr.appendChild(tdItems);
      tbody.appendChild(tr);
    });

    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function canvasBucketsBoard(b, ctx) {
    var cols = arr(b.columns).filter(isObj);
    if (!cols.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-canvas-wrap vb-canvas-buckets-wrap");
    addNote(fig, blockTitle(b, ctx));
    var figs = [];

    var colCount = Math.min(4, Math.max(1, cols.length));
    var grid = el("div", "vb-canvas-buckets cols-" + String(colCount));
    cols.forEach(function (col) {
      var tone = w3ToneClass(col.tone, ["must", "should", "could", "wont", "neutral"], "neutral");
      var card = el("div", "vb-bucket-col is-tone-" + tone);
      var head = el("div", "vb-bucket-head");
      head.appendChild(el("div", "vb-bucket-label", resolveTokens(col.label, ctx)));
      var items = arr(col.items);
      head.appendChild(el("span", "vb-bucket-count", String(items.length)));
      card.appendChild(head);

      if (col.ref) {
        var met = el("div", "vb-bucket-metric");
        var res = w3ValSpan(ctx, str(col.ref), true);
        figs.push(res.f);
        met.appendChild(res.node);
        card.appendChild(met);
      }

      if (items.length) {
        var ul = el("ul", "vb-bucket-items");
        items.forEach(function (it) {
          var o = isObj(it) ? it : { text: it };
          var li = el("li", "vb-bucket-item" + (o.highlight === true ? " is-hl" : ""));
          if (o.icon) li.appendChild(icon(str(o.icon), "vb-bucket-ico"));
          var body = el("span", "vb-bucket-item-body");
          if (o.ref) {
            var r = w3ValSpan(ctx, str(o.ref), true);
            figs.push(r.f);
            body.appendChild(r.node);
            if (o.text) body.appendChild(document.createTextNode(" · "));
          }
          if (o.text) body.appendChild(richText(o.text, ctx));
          if (o.gap) {
            body.appendChild(document.createTextNode(" "));
            body.appendChild(w3GapMark(o.gap, ctx));
          }
          if (!o.ref && !o.text && !o.gap) body.appendChild(gapBadge());
          li.appendChild(body);
          ul.appendChild(li);
        });
        card.appendChild(ul);
      } else {
        card.appendChild(gapBadge());
      }
      grid.appendChild(card);
    });

    fig.appendChild(grid);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  function w3KrPct(af, tf) {
    if (!isNum(af) || !isNum(tf) || tf.value <= 0) return null;
    return clamp((af.value / tf.value) * 100, 0, 100);
  }

  function canvasScorecardDoc(b, ctx) {
    var objs = arr(b.objectives).filter(isObj);
    if (!objs.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-canvas-doc vb-scorecard-doc");
    addNote(box, blockTitle(b, ctx, "block-title"));
    var figs = [];

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    [
      w3t("Mục tiêu", "Objective"),
      w3t("Kết quả then chốt", "Key result"),
      w3t("Hiện tại", "Actual"),
      w3t("Mục tiêu", "Target"),
      w3t("Tiến độ", "Progress")
    ].forEach(function (c) { hr.appendChild(el("th", null, c)); });
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    objs.forEach(function (obj) {
      var krs = arr(obj.key_results).filter(isObj);
      if (!krs.length) krs = [{ text: "" }];
      krs.forEach(function (kr, ki) {
        // A later key result continues its objective's record (UI round 4: one heading per objective on a phone).
        var tr = el("tr", ((kr.highlight === true ? "is-hl " : "") + (ki > 0 ? "is-cont" : "")).trim() || null);
        var tdObj = el("td");
        if (ki === 0) {
          if (obj.perspective) {
            tdObj.appendChild(el("span", "vb-pill vb-pill-neutral", resolveTokens(obj.perspective, ctx)));
            tdObj.appendChild(document.createTextNode(" "));
          }
          tdObj.appendChild(el("strong", null, resolveTokens(obj.title, ctx)));
          if (obj.owner) {
            tdObj.appendChild(el("div", "muted", t("owner") + ": " + resolveTokens(obj.owner, ctx)));
          }
        } else {
          // Name the objective again, so a stacked phone record keeps its group.
          tdObj.appendChild(el("span", "muted", "↳ " + resolveTokens(obj.title, ctx)));
        }
        tr.appendChild(tdObj);

        var tdKr = el("td");
        if (kr.text) tdKr.appendChild(richText(kr.text, ctx)); else tdKr.appendChild(gapBadge());
        tr.appendChild(tdKr);

        var tdAct = el("td", "num-cell");
        var af = null;
        if (kr.actual_ref) {
          var ar = w3ValSpan(ctx, str(kr.actual_ref), false);
          af = ar.f;
          figs.push(af);
          tdAct.appendChild(ar.node);
        } else {
          // Not a gap unless the data marks one: plain muted text, as on the board.
          tdAct.appendChild(el("span", "muted", t("gap")));
        }
        tr.appendChild(tdAct);

        var tdTgt = el("td", "num-cell");
        var tf = null;
        if (kr.target_ref) {
          var trRes = w3ValSpan(ctx, str(kr.target_ref), false);
          tf = trRes.f;
          figs.push(tf);
          tdTgt.appendChild(trRes.node);
        } else if (!kr.gap) {
          tdTgt.textContent = "—";
        }
        if (kr.gap) {
          if (tdTgt.childNodes.length) tdTgt.appendChild(document.createTextNode(" "));
          tdTgt.appendChild(w3GapMark(kr.gap, ctx));
        }
        tr.appendChild(tdTgt);

        var pct = w3KrPct(af, tf);
        tr.appendChild(el("td", "num-cell", pct !== null ? String(Math.round(pct)) + "%"
          : (kr.actual_ref ? "—" : w3t("Chờ số hiện tại", "Awaits the actual"))));
        tbody.appendChild(tr);
      });
    });

    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function canvasScorecardBoard(b, ctx) {
    var objs = arr(b.objectives).filter(isObj);
    if (!objs.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-canvas-wrap vb-canvas-scorecard-wrap");
    addNote(fig, blockTitle(b, ctx));
    var figs = [];

    var grid = el("div", "vb-canvas-scorecard");
    objs.forEach(function (obj) {
      var card = el("div", "vb-sc-card");
      var head = el("div", "vb-sc-head");
      if (obj.perspective || obj.owner) {
        var topMeta = el("div", "vb-sc-top");
        if (obj.perspective) topMeta.appendChild(el("span", "vb-sc-perspective", resolveTokens(obj.perspective, ctx)));
        if (obj.owner) topMeta.appendChild(el("span", "vb-sc-owner", resolveTokens(obj.owner, ctx)));
        head.appendChild(topMeta);
      }
      head.appendChild(el("div", "vb-sc-title", resolveTokens(obj.title, ctx)));
      card.appendChild(head);

      var krs = arr(obj.key_results).filter(isObj);
      if (krs.length) {
        var list = el("div", "vb-sc-krs");
        krs.forEach(function (kr) {
          var row = el("div", "vb-sc-kr" + (kr.highlight === true ? " is-hl" : ""));
          var txt = el("div", "vb-sc-kr-text");
          if (kr.text) txt.appendChild(richText(kr.text, ctx)); else txt.appendChild(gapBadge());
          row.appendChild(txt);

          var meta = el("div", "vb-sc-kr-meta");
          var af = null;
          var tf = null;
          if (kr.actual_ref) {
            // Each value names itself, so the pair never relies on its order (UI round 6).
            var ar = w3ValSpan(ctx, str(kr.actual_ref), true);
            af = ar.f;
            figs.push(af);
            meta.appendChild(el("span", "vb-sc-tgt-lbl", w3t("Thực tế", "Actual") + ": "));
            meta.appendChild(ar.node);
            if (kr.target_ref || kr.gap) {
              meta.appendChild(el("span", "vb-sc-sep", " · "));
              meta.appendChild(el("span", "vb-sc-tgt-lbl", t("target") + ": "));
            }
          } else {
            // No current value yet: say so, as the tech row does (no gap badge unless the data marks a gap).
            meta.appendChild(el("span", "vb-sc-none", t("gap")));
            meta.appendChild(el("span", "vb-sc-sep", " · "));
            meta.appendChild(el("span", "vb-sc-tgt-lbl", t("target") + ": "));
          }
          if (kr.target_ref) {
            var trRes = w3ValSpan(ctx, str(kr.target_ref), true);
            tf = trRes.f;
            figs.push(tf);
            meta.appendChild(trRes.node);
          }
          if (kr.gap) meta.appendChild(w3GapMark(kr.gap, ctx));
          row.appendChild(meta);

          var pct = w3KrPct(af, tf);
          if (!kr.actual_ref) {
            // An empty track would read as 0% progress.
            row.appendChild(el("div", "vb-sc-await", w3t("Chờ số hiện tại", "Awaits the actual")));
            list.appendChild(row);
            return;
          }
          var barSvg = svgEl("svg", { viewBox: "0 0 100 6", preserveAspectRatio: "none", "aria-hidden": "true", focusable: "false", "class": "vb-sc-bar-svg" });
          barSvg.appendChild(svgEl("rect", { x: 0, y: 0, width: 100, height: 6, rx: 3, "class": "vb-sc-bar-track" }));
          if (pct !== null) {
            barSvg.appendChild(svgEl("rect", { x: 0, y: 0, width: Math.max(2, pct).toFixed(1), height: 6, rx: 3, "class": "vb-sc-bar-fill" + (kr.highlight === true ? " is-hl" : "") }));
          }
          row.appendChild(barSvg);
          list.appendChild(row);
        });
        card.appendChild(list);
      }
      grid.appendChild(card);
    });

    fig.appendChild(grid);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  BLOCKS.canvas = function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    if (b.form === "fit") return ctx.role === "doc" ? canvasFitDoc(b, ctx) : withPhoneList(canvasFitBoard(b, ctx), b, ctx, canvasFitDoc, true);
    if (b.form === "buckets") return ctx.role === "doc" ? canvasBucketsDoc(b, ctx) : canvasBucketsBoard(b, ctx);
    if (b.form === "scorecard") return ctx.role === "doc" ? canvasScorecardDoc(b, ctx) : canvasScorecardBoard(b, ctx);
    return fallbackBlock(b, ctx);
  };

  // ---- 2. Flow Wave 3 extensions (sipoc, value-chain) ----

  function flowSipoc(b, ctx) {
    var rows = arr(b.rows).filter(isObj);
    if (!rows.length) return fallbackBlock(b, ctx);
    var hasReq = rows.some(function (r) { return !!str(r.requirement); });
    var isDoc = ctx.role === "doc";
    var wrap = el(isDoc ? "div" : "figure", isDoc ? "vb-flow-doc vb-sipoc-doc" : "vb-flow-wrap vb-sipoc-wrap");
    addNote(wrap, blockTitle(b, ctx, isDoc ? "block-title" : "chart-title"));

    var cols = [
      w3t("Nhà cung cấp (S)", "Supplier (S)"),
      w3t("Đầu vào (I)", "Input (I)"),
      w3t("Quy trình (P)", "Process (P)"),
      w3t("Đầu ra (O)", "Output (O)"),
      w3t("Khách hàng (C)", "Customer (C)")
    ];
    if (hasReq) cols.push(w3t("Yêu cầu", "Requirements"));

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table", "vb-sipoc-table");
    var thead = el("thead");
    var hr = el("tr");
    cols.forEach(function (c) { hr.appendChild(el("th", null, c)); });
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var keys = ["supplier", "input", "process", "output", "customer"];
    if (hasReq) keys.push("requirement");

    var tbody = el("tbody");
    rows.forEach(function (r) {
      var tr = el("tr");
      if (r.highlight === true) tr.className = "is-hl";
      keys.forEach(function (k, ki) {
        var td = el("td", ki === 2 ? "is-process" : (k === "requirement" ? "is-req" : null));
        var val = r[k];
        if (val !== undefined && val !== null && str(val) !== "") {
          td.appendChild(richText(val, ctx));
        } else if (k === "requirement") {
          td.textContent = "—";
        } else {
          // A blank S, I, P, O or C cell is not yet clarified (the row carries gap).
          td.appendChild(r.gap ? w3GapMark(r.gap, ctx) : gapBadge());
        }
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    wrap.appendChild(tblWrap);
    if (b.source) addNote(wrap, sourceNote(b.source, [], ctx));
    return wrap;
  }

  function flowValueChainDoc(b, ctx) {
    var support = arr(b.support).filter(isObj);
    var primary = arr(b.primary).filter(isObj);
    if (!support.length && !primary.length) return fallbackBlock(b, ctx);

    var box = el("div", "vb-flow-doc vb-vc-doc");
    addNote(box, blockTitle(b, ctx, "block-title"));
    var figs = [];
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    [
      w3t("Nhóm hoạt động", "Activity group"),
      w3t("Hoạt động", "Activity"),
      w3t("Chỉ số", "Metric"),
      w3t("Ghi chú", "Note")
    ].forEach(function (c) { hr.appendChild(el("th", null, c)); });
    thead.appendChild(hr);
    tbl.appendChild(thead);

    var tbody = el("tbody");
    function appendGroup(groupLabel, list) {
      list.forEach(function (it, idx) {
        var tr = el("tr", ((it.highlight === true ? "is-hl " : "") + (idx > 0 ? "is-cont" : "")).trim() || null);
        // Later rows name their group again on a wide table; on a phone they continue the group's record.
        tr.appendChild(el("td", idx > 0 ? "muted" : null, idx === 0 ? groupLabel : "↳ " + groupLabel));
        var tdLab = el("td");
        tdLab.appendChild(el("strong", null, resolveTokens(it.label, ctx)));
        tr.appendChild(tdLab);
        var tdRef = el("td", "num-cell");
        if (it.ref) {
          var r = w3ValSpan(ctx, str(it.ref), false);
          figs.push(r.f);
          if (str(it.measure)) tdRef.appendChild(document.createTextNode(resolveTokens(it.measure, ctx) + ": "));
          tdRef.appendChild(r.node);
        } else {
          tdRef.textContent = "—";
        }
        tr.appendChild(tdRef);
        var tdNote = el("td");
        if (it.note) tdNote.appendChild(richText(it.note, ctx)); else tdNote.textContent = "—";
        tr.appendChild(tdNote);
        tbody.appendChild(tr);
      });
    }

    appendGroup(w3t("Hoạt động hỗ trợ", "Support activities"), support);
    appendGroup(w3t("Hoạt động chính", "Primary activities"), primary);
    if (isObj(b.margin) && (b.margin.label || b.margin.ref)) {
      appendGroup(w3t("Biên giá trị", "Margin"), [b.margin]);
    }

    tbl.appendChild(tbody);
    tblWrap.appendChild(tbl);
    box.appendChild(tblWrap);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  function flowValueChainBoard(b, ctx) {
    var support = arr(b.support).filter(isObj);
    var primary = arr(b.primary).filter(isObj);
    if (!support.length && !primary.length) return fallbackBlock(b, ctx);

    var fig = el("figure", "vb-flow-wrap vb-vc-wrap");
    addNote(fig, blockTitle(b, ctx));
    var figs = [];
    var hasMargin = isObj(b.margin) && (b.margin.label || b.margin.ref);

    var shell = el("div", "vb-value-chain" + (hasMargin ? " has-margin" : ""));
    var main = el("div", "vb-vc-main");

    if (support.length) {
      var supBand = el("div", "vb-vc-support");
      supBand.appendChild(el("div", "vb-vc-band-title", w3t("Hoạt động hỗ trợ", "Support activities")));
      var supRows = el("div", "vb-vc-support-rows");
      support.forEach(function (s) {
        var row = el("div", "vb-vc-support-item" + (s.highlight === true ? " is-hl" : ""));
        var lab = el("span", "vb-vc-sup-label");
        lab.appendChild(richText(s.label, ctx));
        row.appendChild(lab);
        if (s.note) {
          var nt = el("span", "vb-vc-sup-note");
          nt.appendChild(richText(s.note, ctx));
          row.appendChild(nt);
        }
        supRows.appendChild(row);
      });
      supBand.appendChild(supRows);
      main.appendChild(supBand);
    }

    if (primary.length) {
      var priWrap = el("div", "vb-vc-primary-wrap");
      priWrap.appendChild(el("div", "vb-vc-band-title", w3t("Hoạt động chính", "Primary activities")));
      var priRow = el("ol", "vb-vc-primary");
      primary.forEach(function (p, idx) {
        var step = el("li", "vb-vc-primary-step" + (p.highlight === true ? " is-hl" : ""));
        var top = el("div", "vb-vc-step-top");
        top.appendChild(el("span", "vb-vc-step-num", String(idx + 1)));
        if (p.ref) {
          var valWrap = el("span", "vb-vc-step-val");
          // The measure's name sits beside its figure (UI round 7).
          if (str(p.measure)) valWrap.appendChild(el("span", "vb-vc-step-measure", resolveTokens(p.measure, ctx)));
          var r = w3ValSpan(ctx, str(p.ref), true);
          figs.push(r.f);
          valWrap.appendChild(r.node);
          top.appendChild(valWrap);
        }
        step.appendChild(top);
        var lab = el("div", "vb-vc-step-label");
        lab.appendChild(richText(p.label, ctx));
        step.appendChild(lab);
        if (p.note) {
          var nt = el("div", "vb-vc-step-note");
          nt.appendChild(richText(p.note, ctx));
          step.appendChild(nt);
        }
        priRow.appendChild(step);
      });
      priWrap.appendChild(priRow);
      main.appendChild(priWrap);
    }

    shell.appendChild(main);

    if (hasMargin) {
      var margin = el("div", "vb-vc-margin");
      margin.appendChild(icon("arrow", "vb-vc-margin-ico"));
      margin.appendChild(el("div", "vb-vc-margin-label", resolveTokens(b.margin.label || w3t("Biên giá trị", "Margin"), ctx)));
      if (b.margin.ref) {
        var mr = w3ValSpan(ctx, str(b.margin.ref), true);
        figs.push(mr.f);
        var mv = el("div", "vb-vc-margin-val");
        mv.appendChild(mr.node);
        margin.appendChild(mv);
      }
      shell.appendChild(margin);
    }

    fig.appendChild(shell);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  var _prevFlowW3 = BLOCKS.flow;
  BLOCKS.flow = function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    if (b.form === "sipoc") return flowSipoc(b, ctx);
    if (b.form === "value-chain") return ctx.role === "doc" ? flowValueChainDoc(b, ctx) : flowValueChainBoard(b, ctx);
    return _prevFlowW3 ? _prevFlowW3(b, ctx) : fallbackBlock(b, ctx);
  };

  // ---- 3. Upgrade BLOCKS.tree (recursive 1-3 levels, operator, excluded) ----

  function w3TreeHasMulti(kids) {
    return kids.some(function (k) {
      return arr(k.children).filter(isObj).length > 0 || !!k.operator || k.excluded === true;
    });
  }

  function w3TreeOpBadge(op, cls) {
    var s = str(op);
    if (s !== "×" && s !== "+" && s !== "=") return null;
    return el("span", cls || "vb-tree-op", s);
  }

  BLOCKS.tree = function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var kids = arr(b.children).filter(isObj);

    if (ctx.role === "doc") {
      var wrap = el("div", "tree-doc vb-tree-doc");
      addNote(wrap, blockTitle(b, ctx, "block-title"));
      var ul = el("ul", "list");
      var rootLi = el("li");
      var rootStrong = el("strong");
      if (b.root) rootStrong.appendChild(richText(b.root, ctx));
      rootLi.appendChild(b.root ? rootStrong : gapBadge());
      var rootOp = w3TreeOpBadge(b.operator, "vb-tree-op-inline");
      if (rootOp) {
        rootLi.appendChild(document.createTextNode(" "));
        rootLi.appendChild(rootOp);
      }

      function renderDocKids(list, depth) {
        var sub = el("ul", "list vb-tree-doc-list");
        list.forEach(function (k) {
          var subKids = depth < 3 ? arr(k.children).filter(isObj) : [];
          var isExcl = k.excluded === true;
          var item = el("li", "vb-tree-doc-item" + (isExcl ? " is-excluded" : ""));
          var labSpan = el("span", "vb-tree-doc-label", resolveTokens(k.label, ctx));
          item.appendChild(labSpan);
          if (k.ref || k.text || !subKids.length) {
            item.appendChild(document.createTextNode(": "));
            item.appendChild(treeValue(k, ctx));
          }
          if (isExcl) {
            item.appendChild(document.createTextNode(" "));
            item.appendChild(el("span", "vb-tree-excl-note", "(" + w3t("loại trừ", "excluded") + ")"));
          }
          var opBadge = subKids.length ? w3TreeOpBadge(k.operator, "vb-tree-op-inline") : null;
          if (opBadge) {
            item.appendChild(document.createTextNode(" "));
            item.appendChild(opBadge);
          }
          if (subKids.length) {
            item.appendChild(renderDocKids(subKids, depth + 1));
          }
          sub.appendChild(item);
        });
        return sub;
      }

      // Excluded top-level branches leave the equation's list and follow it under "Ngoài phép tính", as on
      // the board, so they never read as a third operand (UI round 4).
      var inKids = kids.filter(function (k) { return k.excluded !== true; });
      var outKids = kids.filter(function (k) { return k.excluded === true; });
      if (inKids.length) rootLi.appendChild(renderDocKids(inKids, 1));
      ul.appendChild(rootLi);
      wrap.appendChild(ul);
      if (outKids.length) {
        var outDoc = el("div", "vb-tree-out-doc");
        outDoc.appendChild(el("div", "vb-tree-out-label", w3t("Ngoài phép tính", "Outside the equation")));
        outDoc.appendChild(renderDocKids(outKids, 1));
        wrap.appendChild(outDoc);
      }
      if (b.source) addNote(wrap, sourceNote(b.source, [], ctx));
      return wrap;
    }

    var isMulti = !!b.operator || w3TreeHasMulti(kids);
    if (!isMulti) {
      var fig = el("figure", "tree");
      addNote(fig, blockTitle(b, ctx));
      var root = el("div", "tree-root");
      if (b.root) root.appendChild(richText(b.root, ctx)); else root.appendChild(gapBadge());
      fig.appendChild(root);
      var row = el("div", "tree-kids");
      kids.forEach(function (k) {
        var node = el("div", "tree-node" + (k.highlight === true ? " is-hl" : ""));
        node.appendChild(el("div", "tree-label", resolveTokens(k.label, ctx)));
        node.appendChild(treeValue(k, ctx));
        row.appendChild(node);
      });
      fig.appendChild(row);
      if (b.source) addNote(fig, sourceNote(b.source, [], ctx));
      return fig;
    }

    var mFig = el("figure", "tree vb-tree-multi");
    addNote(mFig, blockTitle(b, ctx));
    var mRoot = el("div", "tree-root");
    if (b.root) mRoot.appendChild(richText(b.root, ctx)); else mRoot.appendChild(gapBadge());
    mFig.appendChild(mRoot);

    var topOp = w3TreeOpBadge(b.operator, "vb-tree-op");
    if (topOp) {
      var opRow = el("div", "vb-tree-op-row");
      opRow.appendChild(topOp);
      mFig.appendChild(opRow);
    }

    function buildTreeCard(k, hasSub) {
      var isExcl = k.excluded === true;
      var card = el("div", "tree-node vb-tree-node" + (k.highlight === true && !isExcl ? " is-hl" : "") + (isExcl ? " is-excluded" : ""));
      var head = el("div", "vb-tree-node-head");
      head.appendChild(el("div", "tree-label", resolveTokens(k.label, ctx)));
      if (isExcl) head.appendChild(el("span", "vb-tree-excl-tag", w3t("Loại trừ", "Excluded")));
      card.appendChild(head);
      if (k.ref || k.text || !hasSub) {
        card.appendChild(treeValue(k, ctx));
      }
      return card;
    }

    function renderSubList(subKids, depth) {
      var subWrap = el("div", "vb-tree-sub is-d" + String(depth));
      subKids.forEach(function (sk) {
        var nested = depth < 3 ? arr(sk.children).filter(isObj) : [];
        var item = el("div", "vb-tree-sub-branch");
        item.appendChild(buildTreeCard(sk, nested.length > 0));
        if (nested.length) {
          var subOp = w3TreeOpBadge(sk.operator, "vb-tree-op is-sub");
          if (subOp) item.appendChild(subOp);
          item.appendChild(renderSubList(nested, depth + 1));
        }
        subWrap.appendChild(item);
      });
      return subWrap;
    }

    var topRow = el("div", "tree-kids vb-tree-level is-d1");
    // Excluded branches sit outside the equation, in their own row after it.
    var outRow = null;
    kids.forEach(function (k) {
      if (k.excluded !== true) return;
      if (!outRow) {
        outRow = el("div", "vb-tree-out");
        outRow.appendChild(el("div", "vb-tree-out-label", w3t("Ngoài phép tính", "Outside the equation")));
      }
      var exKids = arr(k.children).filter(isObj);
      var exBranch = el("div", "vb-tree-branch");
      exBranch.appendChild(buildTreeCard(k, exKids.length > 0));
      if (exKids.length) {
        var exOp = w3TreeOpBadge(k.operator, "vb-tree-op is-sub");
        if (exOp) {
          var exOpRow = el("div", "vb-tree-op-row is-sub");
          exOpRow.appendChild(exOp);
          exBranch.appendChild(exOpRow);
        }
        exBranch.appendChild(renderSubList(exKids, 2));
      }
      outRow.appendChild(exBranch);
    });
    kids.filter(function (k) { return k.excluded !== true; }).forEach(function (k) {
      var d2Kids = arr(k.children).filter(isObj);
      var branch = el("div", "vb-tree-branch");
      branch.appendChild(buildTreeCard(k, d2Kids.length > 0));
      if (d2Kids.length) {
        var op = w3TreeOpBadge(k.operator, "vb-tree-op is-sub");
        if (op) {
          var subOpRow = el("div", "vb-tree-op-row is-sub");
          subOpRow.appendChild(op);
          branch.appendChild(subOpRow);
        }
        branch.appendChild(renderSubList(d2Kids, 2));
      }
      topRow.appendChild(branch);
    });
    mFig.appendChild(topRow);
    if (outRow) mFig.appendChild(outRow);
    if (b.source) addNote(mFig, sourceNote(b.source, [], ctx));
    return mFig;
  };

  // ---- 4. Chart Wave 3 extensions (slope, bullet) ----

  // An "after" value the data labels as an assumption is a projection, not a result: say so beside it.
  function w3Projected(f) { return !!f && f.label === "assumed"; }

  function chartSlope(b, ctx) {
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    var figs = [];
    var missing = [];
    var rowsData = items.map(function (it) {
      var ff = useFig(ctx, str(it.from_ref));
      var tf = useFig(ctx, str(it.to_ref));
      figs.push(ff, tf);
      if (!ff) missing.push(str(it.from_ref));
      if (!tf) missing.push(str(it.to_ref));
      return { item: it, ff: ff, tf: tf };
    });

    if (ctx.role === "doc") {
      // A column already labelled as projected says it once for the series when every value in it is one.
      var projOnce = /dự kiến|projected/i.test(str(b.right_label)) &&
        rowsData.every(function (rd) { return w3Projected(rd.tf); });
      // In the tech document each series names its period: once in its heading when every value shares it,
      // otherwise beside each value (UI round 8).
      var fromPeriod = ctx.seriesPeriod ? w3SeriesPeriod(rowsData.map(function (rd) { return rd.ff; })) : "";
      var toPeriod = ctx.seriesPeriod ? w3SeriesPeriod(rowsData.map(function (rd) { return rd.tf; })) : "";
      // Beside the plot on a phone, the records read top to bottom as the plot's start labels do: highest
      // start value first, rows without a number last, ties in data order (UI round 9).
      var ordered = !ctx.phone ? rowsData : rowsData.map(function (rd, i) { return { rd: rd, i: i }; }).sort(function (a, c) {
        var av = isNum(a.rd.ff) ? a.rd.ff.value : -Infinity, cv = isNum(c.rd.ff) ? c.rd.ff.value : -Infinity;
        return av === cv ? a.i - c.i : cv - av;
      }).map(function (x) { return x.rd; });
      // With every value's period said in its heading or beside it, the period column would repeat it (N15-3).
      var periodSaid = !!ctx.seriesPeriod && rowsData.every(function (rd) {
        return [rd.ff, rd.tf].every(function (f) { return f && str(f.period); });
      });
      var rows = ordered.map(function (rd) {
        var rFrom = w3ValSpan(ctx, str(rd.item.from_ref), false);
        var rTo = w3ValSpan(ctx, str(rd.item.to_ref), false);
        if (!fromPeriod) w3WithPeriod(ctx, rFrom);
        if (!toPeriod) w3WithPeriod(ctx, rTo);
        if (w3Projected(rd.tf) && !projOnce) rTo.node.appendChild(el("span", "vb-proj-tag", w3t("dự kiến", "projected")));
        var diffStr = "—";
        if (isNum(rd.ff) && isNum(rd.tf) && str(rd.ff.unit) === str(rd.tf.unit)) {
          diffStr = deltaText(Math.round((rd.tf.value - rd.ff.value) * 100) / 100, rd.tf.unit, false);
        }
        var rowFigs = [rd.ff, rd.tf];
        return {
          _hl: rd.item.highlight === true,
          cells: [
            str(rd.item.label),
            { cls: "num-cell", node: rFrom.node },
            { cls: "num-cell", node: rTo.node },
            { cls: "num-cell", node: document.createTextNode(diffStr) },
            w3CollectSources(rowFigs, b.source)
          ].concat(periodSaid ? [] : [w3CollectPeriods(rowFigs, b.period)])
        };
      });
      var slopeDoc = w3DocTable(b, [
        w3t("Chỉ số", "Metric"),
        // A number keeps its word ("12 tuần") when a narrow heading wraps (UI round 7).
        { text: resolveTokens(b.left_label, ctx).replace(/(\d) (?=[^\s\d])/g, "$1 ") || w3t("Trước", "Before"), period: fromPeriod },
        { text: resolveTokens(b.right_label, ctx).replace(/(\d) (?=[^\s\d])/g, "$1 ") || w3t("Sau", "After"), period: toPeriod },
        w3t("Thay đổi", "Change"),
        // Provenance headings are marked, so the phone hides them by class, whatever the column count (N16-2).
        { text: t("source"), cls: "vb-prov-col" }
      ].concat(periodSaid ? [] : [{ text: t("period"), cls: "vb-prov-col" }]), rows, figs, ctx, "vb-slope-doc");
      slopeDoc.vbNoteProv = { source: str(b.source) || w3CollectSources(figs, ""), period: w3CollectPeriods(figs, b.period) };
      return slopeDoc;
    }

    var fig = el("figure", "chart vb-slope-wrap");
    addNote(fig, blockTitle(b, ctx));

    var vals = [];
    rowsData.forEach(function (rd) {
      if (isNum(rd.ff)) vals.push(rd.ff.value);
      if (isNum(rd.tf)) vals.push(rd.tf.value);
    });
    var dom = w3NiceDomain(vals, false);
    var lo = dom[0], hi = dom[1];

    // Each column names the period its values share on a line under its heading (UI round 9: 76% is 2026-Q3,
    // 94% is 2026-Q4), so the plot starts one line lower.
    var lPeriod = w3SeriesPeriod(rowsData.map(function (rd) { return rd.ff; }));
    var rPeriod = w3SeriesPeriod(rowsData.map(function (rd) { return rd.tf; }));
    var W = 560, LEFT_X = 204, RIGHT_X = 368, TOP = (lPeriod || rPeriod) ? 58 : 42;
    var minGap = 34;
    var H = Math.max(312, rowsData.length * (minGap + 26) + 72);
    var BOTTOM = H - 24;
    var plotH = BOTTOM - TOP;
    var py = function (v) { return TOP + (1 - (v - lo) / (hi - lo)) * plotH; };

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-slope-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? resolveTokens(b.title, ctx) + ": " : "") + rowsData.map(function (rd) {
      return resolveTokens(rd.item.label, ctx) + " " + (rd.ff ? formatValue(rd.ff) : "?") + " → " + (rd.tf ? formatValue(rd.tf) : "?");
    }).join(", "));

    svg.appendChild(svgEl("line", { x1: LEFT_X, x2: LEFT_X, y1: TOP - 8, y2: BOTTOM + 6, "class": "vb-slope-guide" }));
    svg.appendChild(svgEl("line", { x1: RIGHT_X, x2: RIGHT_X, y1: TOP - 8, y2: BOTTOM + 6, "class": "vb-slope-guide" }));

    var lHead = svgEl("text", { x: LEFT_X, y: 20, "text-anchor": "end", "font-size": 13, "class": "vb-slope-colhead" });
    lHead.textContent = resolveTokens(b.left_label, ctx) || w3t("Trước", "Before");
    svg.appendChild(lHead);

    var rHead = svgEl("text", { x: RIGHT_X, y: 20, "text-anchor": "start", "font-size": 13, "class": "vb-slope-colhead" });
    rHead.textContent = resolveTokens(b.right_label, ctx) || w3t("Sau", "After");
    svg.appendChild(rHead);
    [[lPeriod, LEFT_X, "end"], [rPeriod, RIGHT_X, "start"]].forEach(function (h) {
      if (!h[0]) return;
      var p = svgEl("text", { x: h[1], y: 37, "text-anchor": h[2], "font-size": 12, "class": "vb-slope-colperiod" });
      p.textContent = h[0];
      svg.appendChild(p);
    });

    var pts = rowsData.filter(function (rd) { return isNum(rd.ff) && isNum(rd.tf); }).map(function (rd) {
      return {
        rd: rd,
        y1: py(rd.ff.value),
        y2: py(rd.tf.value),
        ly1: py(rd.ff.value),
        ly2: py(rd.tf.value)
      };
    });

    function deOverlap(list, key) {
      list.sort(function (a, c) { return a[key] - c[key]; });
      for (var i = 1; i < list.length; i++) {
        if (list[i][key] - list[i - 1][key] < minGap) {
          list[i][key] = list[i - 1][key] + minGap;
        }
      }
      if (list.length && list[list.length - 1][key] > BOTTOM) {
        var shift = list[list.length - 1][key] - BOTTOM;
        list[list.length - 1][key] -= shift;
        for (var j = list.length - 2; j >= 0; j--) {
          if (list[j + 1][key] - list[j][key] < minGap) {
            list[j][key] = list[j + 1][key] - minGap;
          }
        }
      }
    }
    deOverlap(pts.slice(), "ly1");
    deOverlap(pts.slice(), "ly2");

    var anyHl = pts.some(function (p) { return p.rd.item.highlight === true; });
    var ordered = pts.filter(function (p) { return p.rd.item.highlight !== true; })
      .concat(pts.filter(function (p) { return p.rd.item.highlight === true; }));

    ordered.forEach(function (p) {
      var hl = !anyHl || p.rd.item.highlight === true;
      var hlCls = hl ? " is-hl" : " is-dim";
      var dirCls = p.rd.tf.value >= p.rd.ff.value ? " is-up" : " is-down";
      var proj = w3Projected(p.rd.tf);
      var projCls = proj ? " is-proj" : "";

      svg.appendChild(svgEl("line", {
        x1: LEFT_X, x2: RIGHT_X, y1: p.y1.toFixed(1), y2: p.y2.toFixed(1),
        "class": "vb-slope-line" + hlCls + dirCls + projCls
      }));
      svg.appendChild(svgEl("circle", { cx: LEFT_X, cy: p.y1.toFixed(1), r: hl ? 4.5 : 3.5, "class": "vb-slope-dot" + hlCls }));
      svg.appendChild(svgEl("circle", { cx: RIGHT_X, cy: p.y2.toFixed(1), r: hl ? 4.5 : 3.5, "class": "vb-slope-dot" + hlCls + projCls }));

      var name = resolveTokens(p.rd.item.label, ctx);
      var value = figText(p.rd.ff, true);
      var nameChars = Array.from(name);
      var shortName = nameChars.length > 24 ? nameChars.slice(0, 23).join("").trimEnd() + "…" : name;
      var labelX = LEFT_X - 10;
      var leftLab = svgEl("text", { x: labelX, y: (p.ly1 - 4).toFixed(1),
        "text-anchor": "end", "font-size": 12,
        "class": "vb-slope-label-l" + hlCls
      });
      var nameLine = svgEl("tspan", { x: labelX });
      nameLine.textContent = shortName;
      leftLab.appendChild(nameLine);
      var valueLine = svgEl("tspan", { x: labelX, dy: 16 });
      valueLine.textContent = value;
      leftLab.appendChild(valueLine);
      if (shortName !== name) {
        var title = svgEl("title", {});
        title.textContent = name + " · " + value;
        leftLab.appendChild(title);
      }
      svg.appendChild(leftLab);

      var rightText = figText(p.rd.tf, true);
      if (str(p.rd.ff.unit) === str(p.rd.tf.unit)) {
        rightText += " (" + deltaText(Math.round((p.rd.tf.value - p.rd.ff.value) * 100) / 100, p.rd.tf.unit, true) + ")";
      }
      var rLab = svgEl("text", {
        x: RIGHT_X + 10, y: (p.ly2 + 4).toFixed(1),
        "text-anchor": "start", "font-size": 12,
        "class": "vb-slope-label-r" + hlCls
      });
      rLab.textContent = rightText;
      if (proj) {
        var tag = svgEl("tspan", { "class": "vb-slope-proj" });
        tag.textContent = " · " + w3t("dự kiến", "projected");
        rLab.appendChild(tag);
      }
      svg.appendChild(rLab);
    });

    fig.appendChild(svg);
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    // A mixed-period column maps periods to full metric names in the caption.
    var cap = w3ChartNote(b, figs, ctx, true);
    [[lPeriod, lHead.textContent, "ff"], [rPeriod, rHead.textContent, "tf"]].forEach(function (column) {
      if (column[0] || !rowsData.some(function (rd) { return rd[column[2]] && rd[column[2]].period; })) return;
      var periods = rowsData.map(function (rd) {
        var f = rd[column[2]];
        return resolveTokens(rd.item.label, ctx) + ": " + (f && str(f.period) || t("noPeriod"));
      });
      cap.appendChild(document.createTextNode("; " + column[1] + " — " + periods.join(" · ")));
    });
    addNote(fig, cap);
    return fig;
  }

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

  function w3BandBounds(bandFs, maxF) {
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
      if (cur !== null && (cur + " · " + p).length <= 78) lines[lines.length - 1] = cur + " · " + p;
      else lines.push(p);
    });
    if (lines.length <= 2) return lines;
    var second = lines[1];
    while (second.length + 2 > 78 && second.lastIndexOf(" · ") > 0) second = second.slice(0, second.lastIndexOf(" · "));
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
      return { item: it, af: af, tf: tf, mf: mf, bandFs: bandFs, bandIds: bandIds };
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
            if (!firstBand) bandFrag.appendChild(document.createTextNode(" · "));
            bandFrag.appendChild(line);
            firstBand = false;
          });
          var tail = w3BandTail(rd.bandFs, rd.mf);
          if (tail) {
            bandFrag.appendChild(document.createTextNode(" · "));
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
          prov: t("source") + ": " + (rowSrc || "—") + (rowPeriod ? " · " + t("period") + ": " + rowPeriod : "")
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
        cap.appendChild(document.createTextNode("; " + w3t("số liệu theo", "figures from") + ": " + resolveTokens(sharedSrc)));
      }
      return bulletDoc;
    }

    var fig = el("figure", "chart vb-bullet-wrap");
    addNote(fig, blockTitle(b, ctx));

    var legend = el("div", "vb-chart-legend vb-bullet-legend");
    [
      ["is-actual", w3t("Thực tế", "Actual")],
      ["is-target", w3t("Mục tiêu", "Target")],
      ["is-poor", w3t("Kém", "Poor")],
      ["is-ok", w3t("Đạt", "Fair")],
      ["is-good", w3t("Tốt", "Good")]
    ].forEach(function (pair) {
      var item = el("span", "vb-legend-item");
      item.appendChild(el("span", "vb-legend-swatch vb-bullet-sw " + pair[0]));
      item.appendChild(document.createTextNode(pair[1]));
      legend.appendChild(item);
    });
    fig.appendChild(legend);

    var units = rowsData.map(function (rd) { return rd.af ? str(rd.af.unit) : ""; });
    var sameUnit = units.every(function (u) { return u === units[0]; });
    var hasCustomMax = rowsData.some(function (rd) { return !!rd.mf; });

    function rowMaxOf(rd) {
      var vals = [];
      if (isNum(rd.af) && rd.af.value > 0) vals.push(rd.af.value);
      if (isNum(rd.tf) && rd.tf.value > 0) vals.push(rd.tf.value);
      rd.bandFs.forEach(function (bf) { if (isNum(bf) && bf.value > 0) vals.push(bf.value); });
      if (!vals.length) vals.push(1);
      if (isNum(rd.mf) && rd.mf.value > 0) return Math.max(rd.mf.value, maxOf(vals));
      return maxOf(vals) * 1.1;
    }
    var sharedMax = maxOf(rowsData.map(rowMaxOf));
    var minRowMax = minOf(rowsData.map(rowMaxOf));
    var useShared = sameUnit && !hasCustomMax && sharedMax <= minRowMax * 4;

    // W leaves room after RIGHT for the longest "actual / target" label with its period (UI round 10).
    var W = 672, LEFT = 176, RIGHT = 448, TOP = 12, ROW_H = 62, BOT = 12;
    var H = TOP + rowsData.length * ROW_H + BOT;
    var plotW = RIGHT - LEFT;

    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vb-chart-svg vb-bullet-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? resolveTokens(b.title, ctx) + ": " : "") + rowsData.map(function (rd) {
      return resolveTokens(rd.item.label, ctx) + " " + (rd.af ? formatValue(rd.af) : "?") + " / " + (rd.tf ? formatValue(rd.tf) : "?");
    }).join(", "));

    var anyHl = rowsData.some(function (rd) { return rd.item.highlight === true; });
    rowsData.forEach(function (rd, i) {
      var cy = TOP + i * ROW_H + ROW_H / 2;
      var hl = !anyHl || rd.item.highlight === true;
      var rMax = useShared ? sharedMax : rowMaxOf(rd);
      if (rMax <= 0) rMax = 1;
      var px = function (v) { return LEFT + clamp(v / rMax, 0, 1) * plotW; };

      svgWrapText(svg, resolveTokens(rd.item.label, ctx), LEFT - 10, cy + 4, 22, 14, {
        "text-anchor": "end", "font-size": 12,
        "class": "vb-bullet-label" + (hl ? " is-hl" : "")
      });

      svg.appendChild(svgEl("rect", {
        x: LEFT, y: (cy - 12).toFixed(1), width: plotW, height: 24, rx: 4,
        "class": "vb-bullet-track"
      }));

      // Each band keeps its own slot (poor, fair, good): a missing threshold
      // leaves its band undrawn instead of shifting the others.
      var bandCls = ["is-poor", "is-ok", "is-good"];
      var prevX = LEFT;
      rd.bandFs.forEach(function (bf, bi) {
        if (!isNum(bf)) { prevX = null; return; }
        var endX = px(bf.value);
        var bw = prevX === null ? 0 : Math.max(0, endX - prevX);
        if (bw > 0) {
          svg.appendChild(svgEl("rect", {
            x: prevX.toFixed(1), y: (cy - 12).toFixed(1), width: bw.toFixed(1), height: 24,
            "class": "vb-bullet-band " + bandCls[bi]
          }));
        }
        prevX = endX;
      });
      // At most two lines of whole bounds, rather than run past the plot.
      w3BandBounds(rd.bandFs, rd.mf).forEach(function (line, li) {
        var bNode = svgEl("text", { x: LEFT, y: (cy + 25 + li * 12).toFixed(1), "font-size": 10.5, "class": "vb-bullet-bounds" });
        bNode.textContent = line;
        svg.appendChild(bNode);
      });

      if (isNum(rd.af)) {
        var aw = Math.max(3, px(rd.af.value) - LEFT);
        svg.appendChild(svgEl("rect", {
          x: LEFT, y: (cy - 5).toFixed(1), width: aw.toFixed(1), height: 10, rx: 2,
          "class": "vb-bullet-actual" + (hl ? " is-hl" : "")
        }));
      }

      if (isNum(rd.tf)) {
        var tx = px(rd.tf.value);
        svg.appendChild(svgEl("line", {
          x1: tx.toFixed(1), x2: tx.toFixed(1),
          y1: (cy - 14).toFixed(1), y2: (cy + 14).toFixed(1),
          "class": "vb-bullet-target"
        }));
      }

      // Two labelled lines, actual over target, so the pair never relies on its order (UI round 6).
      var vNode = svgEl("text", {
        x: RIGHT + 10, y: (cy - 3).toFixed(1),
        "text-anchor": "start", "font-size": 12,
        "class": "vb-chart-val vb-bullet-val" + (hl ? " is-hl" : "")
      });
      [[w3t("Thực tế", "Actual"), rd.af], [w3t("Mục tiêu", "Target"), rd.tf]].forEach(function (pv, pi) {
        var line = svgEl("tspan", { x: RIGHT + 10, dy: pi ? 15 : 0 });
        var lbl = svgEl("tspan", { "class": "vb-pair-lbl" });
        lbl.textContent = pv[0] + " ";
        line.appendChild(lbl);
        line.appendChild(document.createTextNode(pv[1] ? figText(pv[1], true) : "?"));
        // The value's own period beside it, from the figure only, as the phone cards show it (UI round 10).
        if (pv[1] && str(pv[1].period)) {
          var per = svgEl("tspan", { "class": "vb-pair-period" });
          per.textContent = " · " + resolveTokens(pv[1].period);
          line.appendChild(per);
        }
        vNode.appendChild(line);
      });
      svg.appendChild(vNode);
    });

    fig.appendChild(svg);
    if (figs.some(isEstimate)) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    addNote(fig, w3ChartNote(b, figs, ctx));
    return fig;
  }

  var _prevChartW3 = BLOCKS.chart;
  BLOCKS.chart = function (b, ctx) {
    var fn = isObj(b) ? (b.kind === "slope" ? chartSlope : (b.kind === "bullet" ? chartBullet : null)) : null;
    if (!fn) return _prevChartW3(b, ctx);
    return ctx.role === "doc" ? fn(b, ctx) : withPhoneList(fn(b, ctx), b, ctx, fn, false);
  };
