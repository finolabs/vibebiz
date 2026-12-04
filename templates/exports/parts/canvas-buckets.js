  // vibebiz part: canvas-buckets

  function w3ToneClass(tone, allowed, defTone) {
    var s = str(tone);
    return allowed.indexOf(s) >= 0 ? s : defTone;
  }

  function canvasBucketsDoc(b, ctx) {
    var cols = arr(b.columns).filter(isObj);
    if (!cols.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-canvas-doc vb-buckets-doc");
    addNote(box, blockTitle(b, "block-title"));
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
      tdLab.appendChild(el("strong", null, str(col.label)));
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
    addNote(fig, blockTitle(b));
    var figs = [];

    var colCount = Math.min(4, Math.max(1, cols.length));
    var grid = el("div", "vb-canvas-buckets cols-" + String(colCount));
    cols.forEach(function (col) {
      var tone = w3ToneClass(col.tone, ["must", "should", "could", "wont", "neutral"], "neutral");
      var card = el("div", "vb-bucket-col is-tone-" + tone);
      var head = el("div", "vb-bucket-head");
      head.appendChild(el("div", "vb-bucket-label", str(col.label)));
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
  register("canvas/buckets", function (b, ctx) {
    return ctx.role === "doc" ? canvasBucketsDoc(b, ctx) : canvasBucketsBoard(b, ctx);
  });
