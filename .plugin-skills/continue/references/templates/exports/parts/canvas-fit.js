  // vibebiz part: canvas-fit

  // ---- 1. Canvas block (fit, buckets, scorecard) ----

  function w3CanvasItemNode(it, ctx, figs, short) {
    var o = isObj(it) ? it : { text: it };
    var frag = document.createDocumentFragment();
    if (o.group) {
      frag.appendChild(el("span", "vb-fit-group", str(o.group)));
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
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];

    var tblWrap = el("div", "table-wrap");
    var tbl = el("table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, str(valSide.label) || w3t("Giá trị đề xuất", "Value side")));
    hr.appendChild(el("th", null, str(custSide.label) || w3t("Phía khách hàng", "Customer side")));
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
    addNote(fig, blockTitle(b));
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
      head.appendChild(el("div", "vb-fit-label", str(side.label) || fallbackLabel));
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
            summary.appendChild(document.createTextNode(" (" + [vTxt, cTxt].filter(Boolean).join(" ↔ ") + ")"));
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

  register("canvas/fit", function (b, ctx) {
    return ctx.role === "doc" ? canvasFitDoc(b, ctx) : withPhoneList(canvasFitBoard(b, ctx), b, ctx, canvasFitDoc, true);
  });
