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

  function canvasScorecardBoard(b, ctx) {
    var objs = arr(b.objectives).filter(isObj);
    if (!objs.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-canvas-wrap vb-canvas-scorecard-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];

    var grid = el("div", "vb-canvas-scorecard");
    objs.forEach(function (obj) {
      var card = el("div", "vb-sc-card");
      var head = el("div", "vb-sc-head");
      if (obj.perspective || obj.owner) {
        var topMeta = el("div", "vb-sc-top");
        if (obj.perspective) topMeta.appendChild(el("span", "vb-sc-perspective", str(obj.perspective)));
        if (obj.owner) topMeta.appendChild(el("span", "vb-sc-owner", str(obj.owner)));
        head.appendChild(topMeta);
      }
      head.appendChild(el("div", "vb-sc-title", str(obj.title)));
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
  register("canvas/scorecard", function (b, ctx) {
    return ctx.role === "doc" ? canvasScorecardDoc(b, ctx) : canvasScorecardBoard(b, ctx);
  });
