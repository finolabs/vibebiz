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
    "M94.5 50.0C94.3 58.0 94.0 68.8 93.9 73.7C93.7 78.7 93.6 78.1 93.4 79.8C93.3 81.6 93.1 82.9 92.9 84.3C92.7 85.6 92.4 86.7 92.0 87.8C91.6 88.8 91.2 89.7 90.6 90.6C90.0 91.4 89.3 92.2 88.5 92.9C87.7 93.6 86.9 94.2 85.8 94.8C84.7 95.4 83.6 96.0 81.9 96.5C80.3 97.0 81.2 97.4 75.8 97.7C70.5 98.0 58.6 98.3 50.0 98.3C41.4 98.4 29.4 98.3 24.1 97.9C18.7 97.6 19.6 97.1 18.1 96.5C16.5 95.8 15.6 95.0 14.8 94.1C13.9 93.3 13.4 92.3 12.8 91.4C12.3 90.4 11.9 89.5 11.4 88.6C10.9 87.8 10.4 87.0 9.8 86.2C9.2 85.3 8.5 84.7 7.8 83.7C7.1 82.8 6.3 82.0 5.6 80.5C4.9 79.1 4.2 80.2 3.6 75.1C3.1 70.0 2.6 58.5 2.4 50.0C2.1 41.5 2.1 29.5 2.1 24.1C2.2 18.7 2.5 19.3 2.8 17.6C3.2 15.8 3.7 14.6 4.3 13.5C4.8 12.3 5.5 11.4 6.2 10.6C6.9 9.8 7.6 9.1 8.5 8.5C9.4 7.9 10.3 7.4 11.4 7.0C12.5 6.6 13.6 6.4 15.0 6.2C16.4 6.0 17.8 5.9 19.7 5.9C21.5 5.8 21.1 5.9 26.2 6.0C31.2 6.1 42.1 6.2 50.0 6.2C57.9 6.2 68.6 6.3 73.7 6.2C78.8 6.1 78.4 6.0 80.3 5.9C82.3 5.8 83.9 5.5 85.6 5.5C87.2 5.4 88.7 5.3 90.0 5.5C91.3 5.7 92.5 6.0 93.4 6.6C94.4 7.1 95.1 7.9 95.6 9.0C96.1 10.1 96.3 11.4 96.4 12.9C96.5 14.5 96.4 16.2 96.2 18.3C96.0 20.3 95.6 20.2 95.4 25.5C95.1 30.7 94.8 42.0 94.5 50.0Z",
    "M94.5 50.0C94.6 58.0 94.8 69.1 94.8 74.3C94.9 79.4 95.0 79.0 95.1 81.0C95.1 82.9 95.1 84.4 95.0 85.9C94.9 87.4 94.7 88.7 94.4 90.0C94.1 91.2 93.8 92.2 93.2 93.2C92.6 94.1 91.9 94.9 91.0 95.6C90.1 96.2 89.0 96.7 87.6 97.1C86.3 97.5 84.8 97.7 82.8 97.8C80.9 97.9 81.3 97.8 75.8 97.7C70.3 97.6 58.4 97.3 50.0 97.0C41.6 96.7 30.3 96.3 25.1 95.9C20.0 95.6 20.9 95.1 19.3 94.6C17.7 94.2 16.6 93.7 15.5 93.2C14.4 92.6 13.6 92.1 12.7 91.5C11.9 90.8 11.2 90.2 10.6 89.4C9.9 88.7 9.4 87.9 8.9 87.0C8.4 86.1 8.0 85.1 7.6 83.9C7.2 82.7 6.9 81.5 6.7 79.8C6.4 78.1 6.2 78.8 6.0 73.8C5.8 68.8 5.7 58.0 5.5 50.0C5.4 42.0 5.2 30.9 5.2 25.7C5.1 20.6 5.0 21.0 4.9 19.0C4.9 17.1 4.9 15.6 5.0 14.1C5.1 12.6 5.3 11.3 5.6 10.0C5.9 8.8 6.2 7.8 6.8 6.8C7.4 5.9 8.1 5.1 9.0 4.4C9.9 3.8 11.0 3.3 12.4 2.9C13.7 2.5 15.2 2.3 17.2 2.2C19.1 2.1 18.7 2.2 24.2 2.3C29.7 2.4 41.6 2.7 50.0 3.0C58.4 3.3 69.7 3.7 74.9 4.1C80.0 4.4 79.1 4.9 80.7 5.4C82.3 5.8 83.4 6.3 84.5 6.8C85.6 7.4 86.4 7.9 87.3 8.5C88.1 9.2 88.8 9.8 89.4 10.6C90.1 11.3 90.6 12.1 91.1 13.0C91.6 13.9 92.0 14.9 92.4 16.1C92.8 17.3 93.1 18.5 93.3 20.2C93.6 21.9 93.8 21.2 94.0 26.2C94.2 31.2 94.3 42.0 94.5 50.0Z"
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
