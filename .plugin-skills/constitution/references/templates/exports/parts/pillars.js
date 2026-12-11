  // vibebiz part: pillars

  // ---- 2. Pillars block ----

  // The pillars' total (optional `total_ref` and `total_label`): one line under the pillars, never summed here.
  function pillarsTotal(b, ctx, figs, cls, short) {
    if (!b.total_ref) return null;
    var line = el("p", cls);
    var res = w2ValSpan(ctx, str(b.total_ref), short);
    figs.push(res.f);
    var num = el("span", cls + "-num");
    num.appendChild(res.node);
    line.appendChild(num);
    if (str(b.total_label)) line.appendChild(document.createTextNode(" " + str(b.total_label)));
    return line;
  }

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
            if (o.text) li.appendChild(document.createTextNode("; "));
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
    addNote(box, pillarsTotal(b, ctx, figs, "vb-pillars-total", false));
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  // Pillars (spec 009, pillars v4): equal columns sharing four rows (name, number, metric, key points), so
  // names and numbers line up across pillars. The priority pillar is filled deep, a pillar with a number
  // soft, a pillar without one is a thin outline. On a full-width slide each column's text starts on a
  // 64 px major and its frame hangs 32 px outside the text (board.css, --pillar-w).
  function pillarsBoard(b, ctx, items) {
    var fig = el("figure", "vb-pillars-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];
    var grid = el("div", "vb-pillars");
    var n = Math.min(6, Math.max(1, items.length));
    grid.style.setProperty("--pillar-cols", String(n));
    // Column pitch on 64 px majors: the widest multiple of 64 that fits n columns in 1280 px, less one gap.
    var pitch = 64 * Math.max(1, Math.floor(1280 / (64 * n)));
    // As shares of a full-width body (1152 px, hung 32 px each side to 1216): column, gutter, padding.
    var pct = function (v) { return String(Math.round(v * 100000) / 1000) + "%"; };
    grid.style.setProperty("--pillar-col", pct((pitch - 64) / 1216));
    grid.style.setProperty("--pillar-gutter", pct(64 / 1216));
    grid.style.setProperty("--pillar-pad", pct(32 / (pitch - 64)));

    items.forEach(function (it) {
      var tone = it.highlight === true ? "is-hl" : (it.ref ? "is-num" : "is-open");
      var card = el("div", "vb-pillar " + tone + (it.gap ? " is-gap" : ""));
      var lab = el("div", "vb-pillar-label");
      lab.appendChild(richText(it.label, ctx));
      card.appendChild(lab);

      var num = el("div", "vb-pillar-num");
      if (it.ref) {
        var res = w2ValSpan(ctx, str(it.ref), true);
        figs.push(res.f);
        num.appendChild(res.node);
      } else if (it.gap) {
        num.appendChild(w2GapMark(it.gap, ctx));
      }
      card.appendChild(num);

      var sum = el("div", "vb-pillar-summary");
      if (it.summary) sum.appendChild(richText(it.summary, ctx));
      card.appendChild(sum);

      var pts = arr(it.points);
      var ul = el("ul", "vb-pillar-points");
      pts.forEach(function (pt) {
        var o = isObj(pt) ? pt : { text: pt };
        var li = el("li", o.highlight === true ? "is-hl" : null);
        if (o.ref) {
          var pRes = w2ValSpan(ctx, str(o.ref), true);
          figs.push(pRes.f);
          li.appendChild(pRes.node);
          if (o.text) li.appendChild(document.createTextNode("; "));
        }
        if (o.text) li.appendChild(richText(o.text, ctx));
        if (o.gap) {
          li.appendChild(document.createTextNode(" "));
          li.appendChild(w2GapMark(o.gap, ctx));
        }
        ul.appendChild(li);
      });
      card.appendChild(ul);
      grid.appendChild(card);
    });

    fig.appendChild(grid);
    addNote(fig, pillarsTotal(b, ctx, figs, "vb-pillars-total", true));
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("pillars", function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    return ctx.role === "doc" ? pillarsDoc(b, ctx, items) : pillarsBoard(b, ctx, items);
  });
