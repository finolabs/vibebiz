  // vibebiz part: table
  // A table cell read as a plain number: digits with Vietnamese ("1.200,5") or English ("1,200.5") separators.
  // Anything else (words, a figure token, a unit) is not a number, so its column draws no bar.
  // A table cell read as a plain number in the idea's language: "1.200,5" in Vietnamese, "1,200.5" otherwise.
  // Anything else (words, a figure token, a unit) is not a number, so its column draws no bar.
  function tableNumber(cell) {
    var s = str(cell).trim();
    var re = isVi ? /^-?\d{1,3}(?:\.\d{3})*(?:,\d+)?$|^-?\d+(?:,\d+)?$/ : /^-?\d{1,3}(?:,\d{3})*(?:\.\d+)?$|^-?\d+(?:\.\d+)?$/;
    if (!re.test(s)) return null;
    return Number(isVi ? s.replace(/\./g, "").replace(",", ".") : s.replace(/,/g, ""));
  }

  // Slides (spec 009 2b, table C): full width, horizontal rules only, the first column the row's name, a numeric
  // column right-aligned with an in-cell bar from 0 to that column's largest value (Datawrapper's bar column;
  // only when every filled cell of the column is a number, none below 0). An empty cell is the gap form, no bar.
  // A long table keeps the rows that fit; the rest are named as in the tech document (fitted on the render).
  function boardTable(b, ctx) {
    var cols = arr(b.columns);
    var rows = arr(b.rows).map(arr);
    var width = cols.length;
    rows.forEach(function (r) { if (r.length > width) width = r.length; });
    var scale = [];
    for (var c = 0; c < width; c++) {
      var vals = [], ok = true, any = false;
      rows.forEach(function (r) {
        if (!ok || c >= r.length || str(r[c]).trim() === "") return;
        var n = tableNumber(r[c]);
        if (n === null || n < 0) ok = false;
        else { vals.push(n); any = true; }
      });
      scale.push(ok && any && maxOf(vals) > 0 ? maxOf(vals) : 0);
    }
    var wrap = el("div", "table-wrap vb-tbl");
    var tbl = el("table");
    if (cols.length) {
      var thead = el("thead");
      var htr = el("tr");
      for (var h = 0; h < width; h++) {
        var th = el("th", scale[h] ? "is-num" : null, str(cols[h]));
        th.setAttribute("scope", "col");
        htr.appendChild(th);
        if (scale[h]) htr.appendChild(el("th", "vb-tbl-barh"));
      }
      thead.appendChild(htr);
      tbl.appendChild(thead);
    }
    var tbody = el("tbody");
    rows.forEach(function (r) {
      var tr = el("tr");
      for (var i = 0; i < width; i++) {
        var cell = i < r.length ? r[i] : "";
        var empty = str(cell).trim() === "";
        var td = el("td", [i === 0 ? "is-first" : "", scale[i] ? "is-num" : "", empty ? "is-gap" : ""].filter(Boolean).join(" ") || null);
        if (empty) td.appendChild(gapBadge());
        else td.appendChild(richText(cell, ctx));
        tr.appendChild(td);
        if (scale[i]) {
          var bar = el("td", "vb-tbl-bar");
          if (!empty) {
            var fill = el("span", "vb-tbl-fill");
            fill.setAttribute("aria-hidden", "true");
            fill.setAttribute("style", "width: " + String(Math.round(tableNumber(cell) / scale[i] * 1000) / 10) + "%");
            bar.appendChild(fill);
          }
          tr.appendChild(bar);
        }
      }
      tbody.appendChild(tr);
    });
    tbl.appendChild(tbody);
    wrap.appendChild(tbl);
    // Every row shows: a table the slide cannot hold is the deck's overflow to report, never rows left out
    // (FR-032: what a slide shows is the model's to choose).
    sourceNote(b.source, [], ctx);
    return wrap;
  }

  register("table", function (b, ctx) {
    if (ctx.role !== "doc") return boardTable(b, ctx);
    var wrap = table(b.columns, b.rows, ctx);
    if (b.source) wrap.appendChild(el("div", "cap", t("source") + ": " + str(b.source)));
    return wrap;
  });
