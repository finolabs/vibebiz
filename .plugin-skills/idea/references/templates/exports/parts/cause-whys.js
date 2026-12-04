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

  function causeWhysBoard(b, ctx) {
    var steps = arr(b.steps).filter(function (s) { return isObj(s) || typeof s === "string"; });
    if (!steps.length) return fallbackBlock(b, ctx);
    var fig = el("figure", "vb-cause-wrap");
    addNote(fig, blockTitle(b));
    var figs = [];

    var wrap = el("div", "vb-cause-whys");
    var symCard = el("div", "vb-whys-symptom");
    symCard.appendChild(el("span", "vb-whys-sym-tag", w2t("Triệu chứng", "Symptom")));
    var symTxt = el("div", "vb-whys-sym-text");
    if (str(b.symptom)) symTxt.appendChild(richText(b.symptom, ctx));
    else symTxt.appendChild(gapBadge());
    symCard.appendChild(symTxt);
    wrap.appendChild(symCard);

    var chain = el("ol", "vb-whys-chain");
    steps.forEach(function (st, idx) {
      var o = isObj(st) ? st : { text: st };
      var lvl = typeof o.level === "number" ? o.level : (idx + 1);
      var isRoot = o.root === true;
      var li = el("li", "vb-why-step" + (isRoot ? " is-root" : ""));
      li.style.setProperty("--why-step", String(idx));

      var badgeWrap = el("div", "vb-why-meta");
      badgeWrap.appendChild(el("span", "vb-why-lvl", (isVi ? "Tại sao " : "Why ") + lvl));
      if (isRoot) badgeWrap.appendChild(el("span", "vb-why-root-tag", w2t("Gốc rễ", "Root cause")));
      li.appendChild(badgeWrap);

      var body = el("div", "vb-why-body");
      var txt = el("span", "vb-why-text");
      txt.appendChild(richText(o.text, ctx));
      body.appendChild(txt);
      if (o.ref) {
        var valWrap = el("span", "vb-why-val");
        var res = w2ValSpan(ctx, str(o.ref), true);
        figs.push(res.f);
        valWrap.appendChild(res.node);
        body.appendChild(valWrap);
      }
      li.appendChild(body);
      chain.appendChild(li);
    });
    wrap.appendChild(chain);
    fig.appendChild(wrap);
    if (b.source || figs.length) addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  register("cause/whys", function (b, ctx) {
    return ctx.role === "doc" ? causeWhysDoc(b, ctx) : causeWhysBoard(b, ctx);
  });
