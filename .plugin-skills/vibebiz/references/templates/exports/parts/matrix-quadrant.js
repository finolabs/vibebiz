  // vibebiz part: matrix-quadrant

  // ---- 1. Matrix block (quadrant, scatter, heatmap) ----

  function matrixQuadrantDoc(b, ctx) {
    var box = el("div", "vb-matrix-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];
    if (isObj(b.x_axis) || isObj(b.y_axis)) {
      var parts = [];
      if (isObj(b.x_axis) && (b.x_axis.low || b.x_axis.high)) {
        parts.push("X: " + str(b.x_axis.low) + " → " + str(b.x_axis.high));
      }
      if (isObj(b.y_axis) && (b.y_axis.low || b.y_axis.high)) {
        parts.push("Y: " + str(b.y_axis.low) + " → " + str(b.y_axis.high));
      }
      if (parts.length) box.appendChild(el("p", "muted", parts.join("; ")));
    }
    var tblWrap = el("div", "table-wrap");
    var tbl = el("table", "vb-matrix-doc-table");
    var thead = el("thead");
    var hr = el("tr");
    hr.appendChild(el("th", null, w1t("Góc phần tư", "Quadrant")));
    hr.appendChild(el("th", null, w1t("Nội dung", "Items")));
    thead.appendChild(hr);
    tbl.appendChild(thead);
    var tbody = el("tbody");
    arr(b.quadrants).forEach(function (q) {
      if (!isObj(q)) return;
      var tr = el("tr");
      var tdLab = el("td");
      var labStrong = el("strong", null, str(q.label));
      tdLab.appendChild(labStrong);
      if (q.gap) {
        tdLab.appendChild(document.createTextNode(" "));
        tdLab.appendChild(w1GapMark(q.gap, ctx));
      }
      tr.appendChild(tdLab);
      var tdItems = el("td");
      var items = arr(q.items);
      if (!items.length) {
        tdItems.appendChild(q.gap ? w1GapMark(q.gap, ctx) : el("span", "muted", "—"));
      } else {
        var ul = el("ul", "list");
        items.forEach(function (it) {
          var o = isObj(it) ? it : { text: it };
          var li = el("li");
          if (o.ref) {
            var res = w1ValSpan(ctx, str(o.ref), false);
            figs.push(res.f);
            li.appendChild(res.node);
            if (o.text) li.appendChild(document.createTextNode("; "));
          }
          if (o.text) li.appendChild(richText(o.text, ctx));
          if (o.gap) {
            li.appendChild(document.createTextNode(" "));
            li.appendChild(w1GapMark(o.gap, ctx));
          }
          if (!o.ref && !o.text && !o.gap) li.appendChild(gapBadge());
          ul.appendChild(li);
        });
        tdItems.appendChild(ul);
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

  function matrixQuadrantBoard(b, ctx) {
    var quads = arr(b.quadrants).filter(isObj);
    if (!quads.length) return fallbackBlock(b, ctx);
    // Part 1 v4 (mock matrix-quadrant): the head and its period line, the item named before its value, one
    // gap row per quadrant; tone is never a colour, only the marked quadrant takes the accent.
    var fig = el("figure", "vc-fig vb-matrix-quad-wrap");
    if (b.title) fig.appendChild(el("p", "vc-h", str(b.title)));
    var uLine = el("p", "vc-u");
    fig.appendChild(uLine);
    var figs = [];
    var hasY = isObj(b.y_axis) && (b.y_axis.low || b.y_axis.high);
    var hasX = isObj(b.x_axis) && (b.x_axis.low || b.x_axis.high);
    var frame = el("div", "vb-matrix-quad-frame" + (hasY ? " has-yaxis" : ""));
    if (hasY) {
      var ya = el("div", "vb-quad-yaxis");
      ya.appendChild(el("span", "vb-axis-end is-high", str(b.y_axis.high)));
      ya.appendChild(el("span", "vb-axis-end is-low", str(b.y_axis.low)));
      frame.appendChild(ya);
    }
    var main = el("div", "vb-quad-main");
    var grid = el("div", "vb-matrix-quad");
    var posClasses = ["is-tl", "is-tr", "is-bl", "is-br"];
    quads.slice(0, 4).forEach(function (q, idx) {
      var tone = w1ToneClass(q.tone, ["positive", "warning", "risk", "neutral"], "neutral");
      var card = el("div", "vb-quad-card is-tone-" + tone + " " + (posClasses[idx] || "") + (q.highlight === true ? " is-hl" : ""));
      var head = el("div", "vb-quad-head");
      head.appendChild(el("div", "vb-quad-label", str(q.label)));
      card.appendChild(head);
      // The quadrant's two axis ends; shown only when the cards stack on a phone.
      var coords = [hasY && idx < 4 ? str(idx < 2 ? b.y_axis.high : b.y_axis.low) : "",
        hasX && idx < 4 ? str(idx % 2 === 0 ? b.x_axis.low : b.x_axis.high) : ""].filter(Boolean);
      if (coords.length) card.appendChild(el("div", "vb-quad-coords", coords.join("; ")));
      var items = arr(q.items);
      if (items.length) {
        var ul = el("ul", "vb-quad-items");
        items.forEach(function (it) {
          var o = isObj(it) ? it : { text: it };
          var li = el("li", "vb-quad-item" + (o.highlight === true ? " is-hl" : ""));
          var body = el("span", "vb-quad-item-body");
          if (o.text) body.appendChild(richText(o.text, ctx));
          if (o.ref) {
            var res = w1ValSpan(ctx, str(o.ref), true);
            figs.push(res.f);
            if (o.text) body.appendChild(document.createTextNode(" "));
            var vw = el("span", "vb-quad-val");
            vw.appendChild(res.node);
            body.appendChild(vw);
          }
          if (o.gap) {
            body.appendChild(document.createTextNode(" "));
            body.appendChild(w1GapMark(o.gap, ctx));
          }
          if (!o.ref && !o.text && !o.gap) body.appendChild(gapBadge());
          li.appendChild(body);
          ul.appendChild(li);
        });
        // A quadrant-level gap is one row under its items, unless an item already carries the mark.
        if (q.gap && !items.some(function (it) { return isObj(it) && it.gap; })) {
          var gl = el("li", "vb-quad-item");
          gl.appendChild(w1GapMark(q.gap, ctx));
          ul.appendChild(gl);
        }
        card.appendChild(ul);
      } else if (q.gap) {
        card.appendChild(w1GapMark(q.gap, ctx));
      } else {
        card.appendChild(gapBadge());
      }
      grid.appendChild(card);
    });
    main.appendChild(grid);
    if (hasX) {
      var xa = el("div", "vb-quad-xaxis");
      xa.appendChild(el("span", "vb-axis-end is-low", str(b.x_axis.low)));
      xa.appendChild(el("span", "vb-axis-end is-high", str(b.x_axis.high)));
      main.appendChild(xa);
    }
    frame.appendChild(main);
    fig.appendChild(frame);
    var per = vcPeriods(figs, b.period ? str(b.period) : "").join(", ");
    if (per) uLine.textContent = w1t("Kỳ đánh giá: ", "Assessed: ") + per; else fig.removeChild(uLine);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("matrix/quadrant", function (b, ctx) {
    return ctx.role === "doc" ? matrixQuadrantDoc(b, ctx) : matrixQuadrantBoard(b, ctx);
  });
