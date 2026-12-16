  // vibebiz part: canvas-scorecard

  function w3KrPct(af, tf) {
    if (!isNum(af) || !isNum(tf) || tf.value <= 0) return null;
    return clamp((af.value / tf.value) * 100, 0, 100);
  }

  function canvasScorecardDoc(b, ctx) {
    var objs = arr(b.objectives).filter(isObj);
    if (!objs.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-canvas-doc vb-scorecard-doc");
    addNote(box, blockTitle(b, "block-title"));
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
            tdObj.appendChild(el("span", "vb-pill vb-pill-neutral", str(obj.perspective)));
            tdObj.appendChild(document.createTextNode(" "));
          }
          tdObj.appendChild(el("strong", null, str(obj.title)));
          if (obj.owner) {
            tdObj.appendChild(el("div", "muted", t("owner") + ": " + str(obj.owner)));
          }
        } else {
          // Name the objective again, so a stacked phone record keeps its group.
          tdObj.appendChild(el("span", "muted", "↳ " + str(obj.title)));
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

  // Two soft fluid grounds (spec 009 v2), drawn by vibebiz: a rounded square with gentle waves, each wave
  // turned inward so the shape stays inside its card; neighbouring objectives take different shapes.
  var W3_SC_BLOBS = [
    "M15 8.5C35 7.5 65 8 85 7C91.5 6.7 94.6 11 94.4 20C94.2 40 93.5 60 92.8 80C92.4 91 88 97 80 97.4C60 98.4 38 98.2 20 97.6C11 97.3 6.6 92 6.2 82C5.6 62 5.2 42 5.4 24C5.5 13 9 8.8 15 8.5Z",
    "M14 4.2C34 3.8 60 4.6 78 6.4C89 7.5 93.6 14 94 25C94.6 45 94.6 62 95 80C95.2 92 91 97.6 82 97.8C62 98 40 97.2 22 95.6C11.5 94.6 7 89 6.6 78C6 60 5.8 40 5.4 22C5.2 10 7.5 4.3 14 4.2Z"
  ];

  function canvasScorecardBoard(b, ctx) {
    var objs = arr(b.objectives).filter(isObj);
    if (!objs.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-canvas-wrap vb-canvas-scorecard-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];

    var grid = el("div", "vb-canvas-scorecard" + (objs.length > 2 ? " is-many" : ""));
    objs.forEach(function (obj, oi) {
      var card = el("div", "vb-sc-card");
      var ground = svgEl("svg", { viewBox: "0 0 100 100", preserveAspectRatio: "none", "aria-hidden": "true", focusable: "false", "class": "vb-sc-ground" });
      ground.appendChild(svgEl("path", { d: W3_SC_BLOBS[oi % W3_SC_BLOBS.length] }));
      card.appendChild(ground);
      if (obj.perspective) card.appendChild(el("div", "vb-sc-perspective", str(obj.perspective)));
      var title = el("div", "vb-sc-title");
      if (obj.title) title.textContent = str(obj.title); else title.appendChild(gapBadge());
      card.appendChild(title);

      var krs = arr(obj.key_results).filter(isObj);
      if (krs.length) {
        var tbl = el("table", "vb-sc-table");
        var thead = el("thead");
        var hr = el("tr");
        hr.appendChild(el("th", "vb-sc-kr-head", w3t("Kết quả then chốt", "Key result")));
        hr.appendChild(el("th", "num-cell", w3t("Hiện tại", "Actual")));
        hr.appendChild(el("th", "num-cell", w3t("Đích", "Target")));
        thead.appendChild(hr);
        tbl.appendChild(thead);
        var tbody = el("tbody");
        krs.forEach(function (kr) {
          var row = el("tr", "vb-sc-kr");
          var txt = el("td", "vb-sc-kr-text");
          if (kr.text) txt.appendChild(richText(kr.text, ctx)); else txt.appendChild(gapBadge());
          row.appendChild(txt);

          var act = el("td", "num-cell vb-sc-actual");
          if (kr.actual_ref) {
            var ar = w3ValSpan(ctx, str(kr.actual_ref), true);
            figs.push(ar.f);
            act.appendChild(ar.node);
          } else {
            // No current value yet: said in words, as the tech row does (no gap mark unless the data marks one),
            // and no track that would read as 0%.
            act.appendChild(el("span", "vb-sc-none", t("gap")));
          }
          row.appendChild(act);

          var tgt = el("td", "num-cell vb-sc-target");
          if (kr.target_ref) {
            var trRes = w3ValSpan(ctx, str(kr.target_ref), true);
            figs.push(trRes.f);
            tgt.appendChild(trRes.node);
          }
          if (kr.gap) tgt.appendChild(w3GapMark(kr.gap, ctx));
          if (!kr.target_ref && !kr.gap) tgt.appendChild(gapBadge());
          row.appendChild(tgt);
          tbody.appendChild(row);
        });
        tbl.appendChild(tbody);
        card.appendChild(tbl);
      } else {
        card.appendChild(gapBadge());
      }
      if (obj.owner) card.appendChild(el("div", "vb-sc-owner", w3t("Phụ trách", "Owner") + ": " + str(obj.owner)));
      grid.appendChild(card);
    });

    fig.appendChild(grid);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }
  register("canvas/scorecard", function (b, ctx) {
    return ctx.role === "doc" ? canvasScorecardDoc(b, ctx) : canvasScorecardBoard(b, ctx);
  });
