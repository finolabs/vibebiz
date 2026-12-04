  // vibebiz part: pillars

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

  register("pillars", function (b, ctx) {
    if (!isObj(b)) return fallbackBlock(b, ctx);
    var items = arr(b.items).filter(isObj);
    if (!items.length) return fallbackBlock(b, ctx);
    return ctx.role === "doc" ? pillarsDoc(b, ctx, items) : pillarsBoard(b, ctx, items);
  });
