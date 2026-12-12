  // vibebiz part: cause-whys

  // ---- 4. Cause block (whys, fishbone, forces) ----

  function causeWhysDoc(b, ctx) {
    var steps = arr(b.steps).filter(function (s) { return isObj(s) || typeof s === "string"; });
    if (!steps.length) return fallbackBlock(b, ctx);
    var box = el("div", "vb-cause-doc");
    addNote(box, blockTitle(b, "block-title"));
    var figs = [];

    var sym = el("p", "vb-cause-symptom");
    sym.appendChild(el("strong", null, w2t("Triệu chứng: ", "Symptom: ")));
    if (str(b.symptom)) sym.appendChild(richText(b.symptom, ctx));
    else sym.appendChild(gapBadge());
    box.appendChild(sym);

    var ol = el("ol", "list vb-whys-doc-list");
    steps.forEach(function (st, idx) {
      var o = isObj(st) ? st : { text: st };
      var lvl = typeof o.level === "number" ? o.level : (idx + 1);
      var li = el("li", o.root === true ? "is-root" : null);
      li.appendChild(el("span", "item-id", w2t("Tại sao ", "Why ") + lvl + ":"));
      li.appendChild(richText(o.text, ctx));
      if (o.ref) {
        li.appendChild(document.createTextNode(" ("));
        var res = w2ValSpan(ctx, str(o.ref), false);
        figs.push(res.f);
        li.appendChild(res.node);
        li.appendChild(document.createTextNode(")"));
      }
      if (o.root === true) {
        li.appendChild(document.createTextNode(" "));
        li.appendChild(el("span", "vb-pill vb-pill-strong", w2t("Nguyên nhân gốc", "Root cause")));
      }
      ol.appendChild(li);
    });
    box.appendChild(ol);
    if (b.source || figs.length) addNote(box, sourceNote(b.source, figs, ctx));
    return box;
  }

  // Board v4 (part 1 mock cause-whys): a vertical chain of dots, the symptom first (ink dot, bold), each why a
  // quiet kicker over its text, the root cause last in accent ink with a filled accent dot; measured values in
  // their own "Số đo" column. No cards, tags or indents.
  function causeWhysBoard(b, ctx) {
    var steps = arr(b.steps).filter(function (s) { return isObj(s) || typeof s === "string"; });
    if (!steps.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vc-fig vb-cause-wrap");
    if (b.title) fig.appendChild(el("p", "vc-h", str(b.title)));
    var uLine = el("p", "vc-u");
    fig.appendChild(uLine);
    var figs = [];
    var anyVal = steps.some(function (st) { return isObj(st) && st.ref; });
    var ol = el("ol", "vw-list" + (anyVal ? " has-val" : ""));
    var row = function (cls, kicker, textNode, valNode) {
      var li = el("li", "vw-row " + cls);
      var main = el("div", "vw-main");
      main.appendChild(el("p", "vw-k", kicker));
      var p = el("p", "vw-t");
      p.appendChild(textNode);
      main.appendChild(p);
      li.appendChild(main);
      if (anyVal) li.appendChild(valNode || el("span", "vw-v"));
      ol.appendChild(li);
    };
    var symVal = anyVal ? el("span", "vw-v vw-vh", w2t("Số đo", "Measure")) : null;
    row("is-sym", w2t("Triệu chứng", "Symptom"), str(b.symptom) ? richText(b.symptom, ctx) : gapBadge(), symVal);
    steps.forEach(function (st, idx) {
      var o = isObj(st) ? st : { text: st };
      var lvl = typeof o.level === "number" ? o.level : (idx + 1);
      var isRoot = o.root === true;
      var v = null;
      if (o.ref) {
        var res = w2ValSpan(ctx, str(o.ref), true);
        figs.push(res.f);
        v = el("span", "vw-v");
        v.appendChild(res.node);
      }
      row(isRoot ? "is-root" : "", (isVi ? "Tại sao " : "Why ") + lvl + (isRoot ? w2t(", nguyên nhân gốc", ", root cause") : ""), richText(o.text, ctx), v);
    });
    fig.appendChild(ol);
    var per = vcPeriods(figs.filter(Boolean), "").join(", ");
    if (per) uLine.textContent = w2t("Số đo trong kỳ ", "Measured in ") + per; else fig.removeChild(uLine);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("cause/whys", function (b, ctx) {
    return ctx.role === "doc" ? causeWhysDoc(b, ctx) : causeWhysBoard(b, ctx);
  });
