  // vibebiz part: flow-sipoc

  // ---- 2. Flow Wave 3 extensions (sipoc, value-chain) ----

  function flowSipoc(b, ctx) {
    var rows = arr(b.rows).filter(isObj);
    if (!rows.length) return fallbackBlock(b, ctx);
    var hasReq = rows.some(function (r) { return !!str(r.requirement); });
    var isDoc = ctx.role === "doc";
    var wrap = el(isDoc ? "div" : "figure", isDoc ? "vb-flow-doc vb-sipoc-doc" : "vc-fig vb-flow-wrap vb-sipoc-wrap");
    if (isDoc) addNote(wrap, blockTitle(b, "block-title"));
    else {
      // Board v4 (part 1 mock flow-sipoc): the block head names the period of the figures in the cells once.
      var ids = [];
      JSON.stringify(rows).replace(/\{\{([A-Za-z0-9._-]+)\}\}/g, function (_, id) { ids.push(id); return _; });
      vcHead(wrap, b, null, ids.map(figOf).filter(Boolean));
    }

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
    // Board: S, I, P, O and C read as one band of chevrons; the requirement column stands outside it.
    cols.forEach(function (c, ci) { hr.appendChild(el("th", !isDoc && ci < 5 ? "is-step" : null, c)); });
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

  register("flow/sipoc", flowSipoc);
