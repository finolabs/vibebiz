  // vibebiz part: view-board

  // ---- Board deck ----
  var PLAIN_GAPS = true;
  var SLIDE_MAP = [
    { n: 1, label: "slide1" }, { n: 2, label: "slide2" }, { n: 3, label: "slide3" },
    { n: 4, label: "slide4" }, { n: 5, label: "slide5" }, { n: 6, label: "slide6" },
    { n: 7, label: "slide7" }, { n: 8, label: "slide8" }, { n: 9, label: "slide9" },
    { n: "appendix", label: "slideAppendix" }
  ];
  // Layout hint -> the block type that becomes the hero.
  var LAYOUT_BLOCK = {
    number: "figures", bars: "chart", line: "chart",
    waterfall: "chart", hbar: "chart", stacked: "chart", range: "chart", slope: "chart", bullet: "chart",
    matrix: "matrix", flow: "flow", radar: "radar", pillars: "pillars", hub: "hub", cause: "cause", canvas: "canvas",
    ratio: "ratio", compare: "compare",
    options: "options", timeline: "timeline", meter: "meter", tree: "tree", journey: "journey",
    table: "table", list: "list"
  };
  var AUTO_ORDER = ["journey", "matrix", "flow", "radar", "pillars", "hub", "cause", "canvas", "compare", "options", "timeline", "chart", "ratio", "figures", "meter", "tree", "table", "controls", "list"];
  var TYPE_LAYOUT = {
    journey: "journey", matrix: "matrix", flow: "flow", radar: "radar", pillars: "pillars",
    hub: "hub", cause: "cause", canvas: "canvas", compare: "compare", options: "options",
    timeline: "timeline", ratio: "ratio", figures: "number", meter: "meter", tree: "tree",
    table: "table", controls: "list", list: "list"
  };
  // Layouts with a side column; the others stack the hero above the supporting blocks.
  var SPLIT = {
    number: 1, bars: 1, line: 1, waterfall: 1, hbar: 1, stacked: 1, range: 1, slope: 1, bullet: 1,
    matrix: 1, radar: 1, hub: 1, cause: 1, ratio: 1, compare: 1, meter: 1, tree: 1, diagram: 1, text: 1
  };
  // The nine layouts of spec 009 (D2); the package check lists the same names.
  var VALID_COMPS = {
    "hero-side": 1, "hero-full": 1, "split-50": 1, "top-kpi-strip": 1, bento: 1, "focus-banner": 1,
    annotated: 1, "title-rail": 1, statement: 1
  };
  // Block types that keep their contrast on the deep block of bento.
  var DEEP_OK = { figures: 1, text: 1, callout: 1, list: 1, deadline: 1, tree: 1, controls: 1 };
  // Layouts whose hero draws across the whole body.
  var WIDE_COMPS = { "hero-full": 1, annotated: 1, statement: 1 };
  // The design width (px of the 1280 slide) of a block's column, so a plot draws at the mock's scale there
  // (part 1 chart kit); a plot never grows past it and shrinks with a narrower column.
  function colWidth(comp, layout, col, n) {
    var full = 1152;
    if (comp === "hero-full" || comp === "annotated" || comp === "statement") return col === "hero" ? full : Math.floor((full - 24 * ((n || 1) - 1)) / (n || 1));
    if (comp === "split-50") return 544;
    if (comp === "top-kpi-strip" || layout === "meter" || layout === "tree") return 544;
    if (comp === "hero-side" || comp === "focus-banner") return col === "hero" ? 704 : 368;
    if (comp === "title-rail") return 704;
    return col === "hero" ? 640 : 480;
  }

  function chartLayout(b) {
    var k = str(b.kind);
    return (k === "line" || k === "waterfall" || k === "hbar" || k === "stacked" || k === "range" || k === "slope" || k === "bullet") ? k : "bars";
  }
  // Block types and chart kinds added by the rich layouts; a slide with none of
  // them and no composition lays out exactly as before them (FR-014).
  var NEW_TYPES = { matrix: 1, flow: 1, radar: 1, pillars: 1, hub: 1, cause: 1, canvas: 1 };
  var NEW_KINDS = { waterfall: 1, hbar: 1, stacked: 1, range: 1, slope: 1, bullet: 1 };
  function hasComposition(s) { return !!s && s.composition !== undefined && s.composition !== null; }
  function isLegacySlide(s, blocks) {
    return !hasComposition(s) && !blocks.some(function (b) {
      return hasOwn.call(NEW_TYPES, b.type) || (b.type === "chart" && hasOwn.call(NEW_KINDS, str(b.kind)));
    });
  }
  // A named composition wins; an unknown one falls back to hero-side; an
  // omitted one is inferred from the hero; a legacy slide gets none.
  function inferComposition(s, layout, hb, blocks) {
    if (hasComposition(s)) return typeof s.composition === "string" && hasOwn.call(VALID_COMPS, s.composition) ? s.composition : "hero-side";
    if (isLegacySlide(s, blocks || [])) return null;
    if (hb && ((hb.type === "cause" && hb.form === "forces") || (hb.type === "canvas" && hb.form === "fit"))) return "split-50";
    if (layout === "journey" || layout === "pillars" || layout === "canvas") return "hero-full";
    if (hb && ((hb.type === "timeline" && hb.form === "gantt") ||
      (hb.type === "flow" && (hb.form === "sipoc" || hb.form === "value-chain")) ||
      (hb.type === "cause" && hb.form === "fishbone") ||
      (hb.type === "matrix" && hb.form === "heatmap" && arr(hb.columns).length >= 5))) return "hero-full";
    return "hero-side";
  }
  // Hero blocks that draw a short band; alone on a rich-layout slide they fill the body (UI round 6 whitespace).
  function fillsBody(hb) {
    var f = str(hb.form);
    return (hb.type === "flow" && (f === "chevron" || f === "stage-gate" || f === "sipoc")) ||
      (hb.type === "matrix" && f === "heatmap") || hb.type === "pillars" ||
      (hb.type === "timeline" && f !== "gantt" && f !== "steps");
  }
  function hasSvg(id) { var d = hasOwn.call(DIAG, id) ? DIAG[id] : null; return !!(d && typeof d.svg === "string" && d.svg); }

  function pickLayout(s, blocks) {
    var hint = str(s.layout);
    var i;
    if (hint === "diagram" && s.diagram) return { layout: "diagram", hero: -1 };
    if (hasOwn.call(LAYOUT_BLOCK, hint)) {
      for (i = 0; i < blocks.length; i++) {
        var b = blocks[i];
        if (b.type === LAYOUT_BLOCK[hint] && (b.type !== "chart" || chartLayout(b) === hint)) return { layout: hint, hero: i };
      }
    }
    if (s.diagram && hasSvg(s.diagram)) return { layout: "diagram", hero: -1 };
    for (var k = 0; k < AUTO_ORDER.length; k++) {
      for (i = 0; i < blocks.length; i++) {
        if (blocks[i].type === AUTO_ORDER[k]) {
          return { layout: AUTO_ORDER[k] === "chart" ? chartLayout(blocks[i]) : TYPE_LAYOUT[AUTO_ORDER[k]], hero: i };
        }
      }
    }
    if (s.diagram) return { layout: "diagram", hero: -1 };
    return { layout: "text", hero: blocks.length ? 0 : -1 };
  }

  var board = isObj(data.board) ? data.board : {};
  var byN = {};
  arr(board.slides).forEach(function (s) {
    if (!isObj(s)) return;
    var key = s.n === 10 ? "appendix" : String(s.n);
    if (!hasOwn.call(byN, key)) byN[key] = s;
  });

  // A review shows its roles in board.order, but those left out (spec 011).
  var isReview = idea.kind === "review", SHOWN = SLIDE_MAP;
  if (isReview) {
    var gone = {}, roles = t("reviewRoles").split("|");
    arr(board.left_out).forEach(function (e) { if (isObj(e) && e.n != 9) gone[e.n] = 1; });
    SHOWN = [];
    (Array.isArray(board.order) ? board.order : [1, 2, 3, 4, 5, 6, 7, 8, 9, "appendix"]).forEach(function (n) {
      var m = SLIDE_MAP[n === "appendix" ? 9 : n - 1];
      if (m && m.n == n && !gone[n]) { gone[n] = 1; SHOWN.push({ n: m.n, label: roles[m.n - 1] || m.label }); }
    });
  }
  function formatPeriod(p) {
    var f = str(p && p.from), e = str(p && p.to), names = str(L.months).split(" ");
    function m(x, y) { var k = names[x.slice(5) - 1] || +x.slice(5); return y ? t("monthYear", { m: k, y: x.slice(0, 4) }) : k; }
    return !e ? "" : f === e ? m(e, 1) : t("periodRange", { a: m(f, f.slice(0, 4) !== e.slice(0, 4)), b: m(e, 1) });
  }

  document.getElementById("idea-title").textContent = str(idea.title);
  if (idea.title) document.title = "vibebiz · " + str(idea.title);
  headerMeta(document.getElementById("deck-meta"));

  var deck = document.getElementById("slides");
  // The closing page shows only when the data records the board's decision (D1).
  var closing = isObj(board.closing) && str(board.closing.decision).trim() ? board.closing : null;
  // Page numbers count board pages: the cover, the slides and the appendix, the trace page and the closing page.
  var total = 1 + SHOWN.length + 1 + (closing ? 1 : 0);
  var slideRefs = {};

  function pad2(n) { return n < 10 ? "0" + n : String(n); }

  // The slide frame (spec 009, core v4): an optional section label, the title, the message row, the body
  // and a one-line footer with this slide's sources on the left and "n / total" on the right.
  function slideShell(section, index) {
    var frame = el("div", "frame");
    var sec = el("section", "slide");
    var head = el("header", "slide-head");
    // The label row keeps its height when empty, so every title starts at the same line.
    var label = el("p", "slide-section");
    if (typeof section === "string" && section.trim()) label.appendChild(document.createTextNode(section.trim()));
    if (idea.draft === true) label.appendChild(el("span", "tag-gap", t("draftShort")));
    if (!label.childNodes.length) label.setAttribute("aria-hidden", "true");
    head.appendChild(label);
    sec.appendChild(head);
    var lead = el("div", "slide-lead");
    sec.appendChild(lead);
    var foot = el("footer", "slide-foot");
    var lines = el("div", "foot-lines");
    foot.appendChild(lines);
    foot.appendChild(el("span", "pageno", t("slideOf", { n: pad2(index + 1), total: pad2(total) })));
    frame.appendChild(sec);
    return { frame: frame, sec: sec, head: head, lead: lead, foot: foot, lines: lines };
  }

  // Gap fields as one list (the appendix status column): each field once, with the places it belongs to,
  // and the title of an appendix list that names it (such as "Cần chốt trước khi ký") as a badge on its row.
  function gapChips(signs) {
    var box = el("div", "gap-chips");
    if (!GAPS.length) { box.appendChild(el("p", "muted", t("noGaps"))); return box; }
    box.appendChild(el("div", "block-label", t("gapsTitle")));
    var list = el("ul", "gap-list");
    gapGroups().forEach(function (grp) {
      var row = el("li", "gap-row");
      // A page cue ("Trang 4") never breaks between its word and number (UI round 8).
      var places = grp.places.map(function (p) { return p.replace(/^(\S+) (\d+)$/, "$1 $2"); });
      row.appendChild(el("span", "tag-gap", gapText(grp.g.field) + (places.length ? " (" + places.join("; ") + ")" : "")));
      var key = "k" + str(grp.g.field).trim();
      if (signs && hasOwn.call(signs, key)) row.appendChild(el("span", "gap-sign", signs[key]));
      list.appendChild(row);
    });
    box.appendChild(list);
    return box;
  }

  // An appendix list item that repeats a gap field moves onto that field's row as a badge (UI round 4):
  // returns the list without those items (null when none is left), recording the badges in `signs`.
  function absorbGapItems(b, signs) {
    if (b.type !== "list" || !str(b.title).trim()) return b;
    var fields = GAPS.map(function (g) { return str(g.field).trim(); });
    var items = arr(b.items);
    var keep = items.filter(function (it) {
      var text = str(isObj(it) ? it.text : it).trim();
      if (!text || fields.indexOf(text) < 0) return true;
      signs["k" + text] = str(b.title).trim();
      return false;
    });
    if (keep.length === items.length) return b;
    if (!keep.length) return null;
    var copy = {};
    Object.keys(b).forEach(function (k) { copy[k] = b[k]; });
    copy.items = keep;
    return copy;
  }

  // An appendix list item that ends in its record's code, "... (D-004)" (what vibebiz weighed), shows the sentence
  // alone and the code beside it, as the tech view does (spec 011 US3).
  function idsAside(b) {
    if (!b || b.type !== "list") return b;
    var split = false;
    var items = arr(b.items).map(function (it) {
      var o = isObj(it) ? it : { text: it };
      var m = o.id ? null : trailingRef(o.text);
      if (!m) return it;
      split = true;
      var copy = {};
      Object.keys(o).forEach(function (k) { copy[k] = o[k]; });
      copy.text = m[0];
      copy.id = m[1];
      return copy;
    });
    if (!split) return b;
    var out = {};
    Object.keys(b).forEach(function (k) { out[k] = b[k]; });
    out.items = items;
    return out;
  }

  // Frameworks used (spec 011 FR-020): `board.frameworks`, each once with its origin and result; data packed before
  // it falls back to the slides' `frameworks[]`, each framework once. Null when there is none.
  function appFrameworks(ctx) {
    var list = arr(board.frameworks);
    if (!hasOwn.call(board, "frameworks")) {
      var seen = {};
      list = [];
      SHOWN.forEach(function (slot) {
        arr((byN[String(slot.n)] || {}).frameworks).forEach(function (fw) {
          var o = typeof fw === "string" ? { name: fw } : fw;
          var key = isObj(o) ? str(o.id || o.name) : "";
          if (!key || hasOwn.call(seen, key)) return;
          seen[key] = true;
          list.push(o);
        });
      });
    }
    var items = list.filter(function (fw) { return isObj(fw) && str(fw.name).trim(); });
    if (!items.length) return null;
    var box = el("p", "app-frameworks");
    box.appendChild(el("span", "line-label", t("appFrameworks") + ": "));
    items.forEach(function (fw, i) {
      if (i) box.appendChild(document.createTextNode("; "));
      var item = el("span", "fw-item");
      item.appendChild(el("span", "fw-name", str(fw.name).trim()));
      if (str(fw.origin).trim()) item.appendChild(el("span", "fw-origin", " (" + str(fw.origin).trim() + ")"));
      // The result is its own span: an appendix that does not fit keeps names and origins (fitSlides).
      if (str(fw.result).trim()) {
        var res = el("span", "fw-result");
        res.appendChild(document.createTextNode(": "));
        res.appendChild(richText(fw.result, ctx));
        item.appendChild(res);
      }
      box.appendChild(item);
    });
    return box;
  }

  // Cover (D1, FR-009): built only from data already in the file: the idea's title, the decision slide 1 asks
  // for, the version, the draft state and the state of the estimates. No decoration without data.
  (function () {
    var shell = slideShell(null, 0);
    shell.frame.setAttribute("id", "slide-cover");
    shell.sec.className = "slide is-cover";
    shell.sec.setAttribute("aria-label", t("coverTitle"));
    var ctx = { refs: [], role: "title", sources: [], shownGaps: [] };
    shell.head.firstChild.insertBefore(document.createTextNode(t("deckTitle")), shell.head.firstChild.firstChild);
    shell.head.firstChild.removeAttribute("aria-hidden");
    var h = el("h2", "cover-title");
    if (str(idea.title).trim()) h.appendChild(document.createTextNode(str(idea.title))); else h.appendChild(gapBadge());
    shell.head.appendChild(h);
    var s1 = isReview ? null : byN["1"];
    if (s1 && str(s1.title).trim()) {
      var ask = el("div", "cover-ask");
      ask.appendChild(el("p", "cover-label", t("slide1")));
      var askText = el("p", "cover-ask-text");
      askText.appendChild(richText(s1.title, ctx));
      ask.appendChild(askText);
      shell.lead.appendChild(ask);
    }
    var side = el("dl", "cover-side");
    function row(label, value) {
      var d = el("div", "cover-row");
      d.appendChild(el("dt", "cover-label", label));
      var dd = el("dd", "cover-value");
      dd.appendChild(typeof value === "string" ? document.createTextNode(value) : value);
      d.appendChild(dd);
      side.appendChild(d);
    }
    if (isReview) row(t("period"), formatPeriod(idea.period));
    if (str(idea.version).trim()) row(t("versionLabel"), formatDate(str(idea.version)));
    var estimates = FIG_ORDER.filter(function (id) { return FIG[id].estimate === true; }).length;
    if (estimates && !techOff && !isReview) {
      var est = el("span", "cover-est");
      if (estimatePending) {
        var sw = el("i", "est-sw");
        sw.setAttribute("aria-hidden", "true");
        est.appendChild(sw);
      }
      est.appendChild(document.createTextNode(estimatePending ? t("notTechReviewed") : t("techReviewed")));
      row(t("coverEstimates"), est);
    }
    var body = el("div", "slide-body");
    body.appendChild(side);
    shell.sec.appendChild(body);
    shell.sec.appendChild(shell.foot);
    deck.appendChild(shell.frame);
  })();

  SHOWN.forEach(function (slot, index) {
    index += 1;
    var s = byN[String(slot.n)] || null;
    var isAppendix = slot.n === "appendix";
    var refs = [];
    var sources = [];
    var shownGaps = [];
    var C = function (role) { return { refs: refs, role: role, sources: sources, shownGaps: shownGaps }; };
    var shell = slideShell(s ? s.section : null, index);
    shell.frame.setAttribute("id", "slide-" + slot.n);
    shell.sec.setAttribute("aria-label", t(slot.label));

    var h2 = el("h2", "slide-title");
    h2.appendChild(s && s.title ? richText(s.title, C("title")) : document.createTextNode(t(slot.label)));
    shell.head.appendChild(h2);
    // The message sits in the body, above the evidence it sums up (D3); a missing one shows the gap form.
    var msg = el("p", "slide-message");
    if (s && str(s.message).trim()) msg.appendChild(richText(s.message, C("title")));
    else { msg.className += " is-gap"; msg.appendChild(gapBadge()); }
    shell.lead.appendChild(msg);

    var blocks = s ? validBlocks(s.blocks) : [];
    var layout;
    var comp = null;
    var heroBlock = null;
    var body;

    if (isAppendix) {
      // Three columns: how much is clarified and what is not, assumptions, open questions.
      layout = "appendix";
      var cols = [el("div", "app-col app-status"), el("div", "app-col"), el("div", "app-col")];
      var signs = {};
      blocks.forEach(function (b) {
        b = idsAside(absorbGapItems(b, signs));
        if (!b) return;
        var col = b.type === "meter" ? 0 : (b.type === "questions" ? 2 : 1);
        var role = b.type === "list" || b.type === "questions" ? "cards" : "aside";
        cols[col].appendChild(renderBlock(b, C(role)));
      });
      cols[0].appendChild(gapChips(signs));
      if (s && s.diagram) cols[1].appendChild(diagramSlot(s.diagram, C("aside")));
      body = el("div", "slide-body");
      cols.forEach(function (c) { if (c.childNodes.length) body.appendChild(c); });
      // Frameworks used: one paragraph across the columns, under them.
      var fwBox = appFrameworks(C("aside"));
      if (fwBox) body.appendChild(fwBox);
    } else {
      var refsAtBody = refs.length;
      var hero = el("div", "hero");
      var extra = el("div", "hero-extra");
      var aside = el("div", "aside");
      var pick = pickLayout(s || {}, blocks);
      layout = pick.layout;
      if (layout !== "diagram" && pick.hero >= 0) heroBlock = blocks[pick.hero];
      comp = inferComposition(s, layout, heroBlock, blocks);
      // top-kpi-strip: the figures blocks form a row above the hero; the rest stay beside it.
      var strip = el("div", "kpi-strip");
      if (layout === "diagram") {
        hero.appendChild(diagramSlot(s.diagram, C("hero")));
      } else if (pick.hero >= 0) {
        // A plot alone across the body (hero-full, or a hero with no side column) draws to the body's width
        // (UI round 9).
        var heroCtx = C("hero");
        heroCtx.alone = true;
        var alone = !(s && s.diagram) && blocks.every(function (b, i) { return i === pick.hero || b.place === "hero"; });
        if (hasOwn.call(WIDE_COMPS, comp) || alone) heroCtx.wide = true;
        heroCtx.w = heroCtx.wide ? 1152 : colWidth(comp, layout, "hero");
        // Blocks drawn under the plot leave it less height: a part 1 plot then takes its short form.
        heroCtx.short = (blocks.some(function (b, i) {
          return i !== pick.hero && !(comp === "top-kpi-strip" && b.type === "figures") && (b.place === "hero" || hasOwn.call(WIDE_COMPS, comp) || comp === "title-rail");
        }) ? 1 : 0) + (comp === "top-kpi-strip" ? 1 : 0);
        hero.appendChild(renderBlock(heroBlock, heroCtx));
      } else {
        var hg = el("div", "hero-gap");
        hg.appendChild(gapBadge());
        hero.appendChild(hg);
      }
      // Supporting blocks: beside the hero, or under it with place "hero"; a
      // chips list stays with the block before it. On top-kpi-strip the figures
      // blocks go last into the strip, so the strip knows what the body shows.
      var inStrip = function (b) { return comp === "top-kpi-strip" && b.type === "figures"; };
      // A block that holds its column alone may draw its full form (the deadline's month sheet); one that
      // shares the column keeps its short form (2c, afk q20261211-061450-8b39).
      var last = extra, placed = [], perCol = { extra: 0, aside: 0 };
      blocks.forEach(function (b, i) {
        if ((i === pick.hero && layout !== "diagram") || inStrip(b)) return;
        var target = b.place === "hero" ? extra : (b.type === "list" && b.form === "chips" ? last : aside);
        placed.push([b, target]);
        perCol[target === extra ? "extra" : "aside"]++;
        last = target;
      });
      placed.forEach(function (p) {
        var bctx = C("aside");
        bctx.w = p[1] === extra ? colWidth(comp, layout, "hero") : colWidth(comp, layout, "aside", perCol.aside);
        // Blocks under the hero share its column, and title-rail stacks every block in one column.
        bctx.alone = p[1] === aside && perCol.aside === 1 && comp !== "title-rail" && !(s && s.diagram && layout !== "diagram");
        // Under a cause or a tree, which fill most of the column, a plot takes its shortest form: drawn small it
        // would be scaled down until its labels could not be read.
        var underTall = p[1] === extra && layout !== "diagram" && heroBlock && (heroBlock.type === "cause" || heroBlock.type === "tree");
        bctx.short = (bctx.alone ? 0 : 1) + (comp === "top-kpi-strip" || underTall ? 1 : 0);
        p[1].appendChild(renderBlock(p[0], bctx));
      });
      // The strip drops a metric the body already shows, by figure id, never by an equal value (FR-012).
      var bodyRefs = refs.slice(refsAtBody);
      blocks.forEach(function (b, i) {
        if ((i === pick.hero && layout !== "diagram") || !inStrip(b)) return;
        var left = figItems(b).filter(function (it) { return bodyRefs.indexOf(str(it.ref)) < 0; });
        if (!left.length) return;
        var sctx = C("aside");
        sctx.skipRefs = bodyRefs;
        strip.appendChild(renderBlock(b, sctx));
      });
      if (s && s.diagram && layout !== "diagram") aside.appendChild(diagramSlot(s.diagram, C("aside")));
      if (extra.childNodes.length) hero.appendChild(extra);
      var hasAside = aside.childNodes.length > 0;
      // bento (v4 B): evidence that is figures or words sits in the deep block; a plot keeps the light ground.
      if (comp === "bento" && hasAside && blocks.every(function (b, i) {
        return (i === pick.hero && layout !== "diagram") || b.place === "hero" || hasOwn.call(DEEP_OK, b.type);
      }) && !(s && s.diagram && layout !== "diagram")) aside.className += " is-deep";
      // Legacy slides split only for the layouts that always had a side column.
      body = el("div", "slide-body" + (hasAside && (SPLIT[layout] || comp === "hero-side") ? " split" : ""));
      // A legacy slide (no composition) keeps its layout (FR-014).
      if (comp && heroBlock && !hasAside && !strip.childNodes.length && !extra.childNodes.length && fillsBody(heroBlock)) {
        body.className += " is-fill";
      }
      if (strip.childNodes.length) body.appendChild(strip);
      body.appendChild(hero);
      if (hasAside) body.appendChild(aside);
    }

    shell.sec.className = "slide layout-" + layout + (comp ? " comp-" + comp : "");
    shell.sec.appendChild(body);

    // Gaps for this slide, except those a block already shows in place.
    var shownText = shownGaps.map(gapText);
    var gaps = gapsFor("slide", slot.n).filter(function (g) { return shownText.indexOf(gapText(g.field)) < 0; });
    if (!blocks.length || gaps.length) {
      var gbox = el("div", "slide-gaps");
      if (!blocks.length && !gaps.length) gbox.appendChild(gapBadge());
      gaps.forEach(function (g) { gbox.appendChild(gapBadge(str(g.field))); });
      shell.lead.appendChild(gbox);
    }

    // Footer, one line: the figure sources; fit is measured on the render (FR-014). Frameworks are named in the
    // appendix only (spec 011 FR-020).
    var src = sourcesLine({ refs: refs, sources: sources }, true);
    if (src) shell.lines.appendChild(src);
    slideRefs[String(slot.n)] = refs;
    shell.sec.appendChild(shell.foot);
    deck.appendChild(shell.frame);
  });

  // Trace page: the figures by kind, which slide uses which source, and the
  // fields each slide came from. Built from numbers[] and the slides' refs.
  (function () {
    var shell = slideShell(null, SHOWN.length + 1);
    shell.frame.setAttribute("id", "slide-trace");
    shell.sec.className = "slide layout-trace";
    shell.sec.setAttribute("aria-label", t("traceTitle"));
    shell.head.appendChild(el("h2", "slide-title", FIG_ORDER.length ? t("traceHeadlineCount", { n: FIG_ORDER.length }) : t("traceHeadline")));
    var body = el("div", "slide-body");

    function kindOf(f) {
      if (f.estimate === true && !techOff) return "estimate";
      if (f.label === "measured" || f.label === "confirmed" || f.label === "assumed" || f.label === "projected") return f.label;
      return "unknown";
    }
    var KINDS = [["measured", "kindMeasured"], ["confirmed", "kindConfirmed"], ["assumed", "kindAssumed"],
      ["projected", "kindProjected"], ["estimate", "kindEstimate"], ["unknown", "noLabel"]];
    var count = { measured: 0, confirmed: 0, assumed: 0, projected: 0, estimate: 0, unknown: 0 };
    FIG_ORDER.forEach(function (id) { count[kindOf(FIG[id])]++; });

    var top = el("div", "kind-wrap");
    var bar = el("div", "kind-bar");
    var outside = el("div", "kind-legend");
    // Widths are exact shares of the count; a segment under 15% keeps its label outside the bar.
    KINDS.forEach(function (k) {
      if (!count[k[0]]) return;
      var label = count[k[0]] + " " + t(k[1]);
      var share = count[k[0]] / FIG_ORDER.length;
      var seg = el("div", "kind-seg is-" + k[0] + (share < 0.15 ? " is-narrow" : ""), share < 0.15 ? "" : label);
      seg.style.setProperty("width", (Math.round(share * 10000) / 100) + "%");
      seg.setAttribute("title", label);
      bar.appendChild(seg);
      if (share < 0.15) {
        var key = el("span", "kind-key");
        key.appendChild(el("span", "kind-sw is-" + k[0]));
        key.appendChild(document.createTextNode(label));
        outside.appendChild(key);
      }
    });
    if (bar.childNodes.length) top.appendChild(bar);
    if (outside.childNodes.length) top.appendChild(outside);
    var note = null;
    if (estimatePending && count.estimate) {
      note = el("div", "kind-note");
      note.appendChild(el("span", "badge-est", t("estimatesPending", { n: count.estimate })));
    }
    body.appendChild(top);

    // Source by slide matrix: a dot where the slide shows a figure from that source.
    var srcs = [];
    FIG_ORDER.forEach(function (id) { var s = str(FIG[id].source); if (srcs.indexOf(s) < 0) srcs.push(s); });
    if (srcs.length) {
      var wrap = el("div", "table-wrap");
      var tbl = el("table", "trace-matrix");
      var thead = el("thead");
      var hr = el("tr");
      hr.appendChild(el("th", "corner", t("traceCorner")));
      SHOWN.forEach(function (slot) {
        var th = el("th", null, slot.n === "appendix" ? t("appendixShort") : slidePage(slot.n));
        th.setAttribute("scope", "col");
        th.setAttribute("title", t(slot.label));
        hr.appendChild(th);
      });
      thead.appendChild(hr);
      tbl.appendChild(thead);
      var tbody = el("tbody");
      srcs.forEach(function (src) {
        var tr = el("tr");
        var th = src ? el("th", null, src) : el("th", "missing", t("noSource"));
        th.setAttribute("scope", "row");
        tr.appendChild(th);
        SHOWN.forEach(function (slot) {
          var ids = arr(slideRefs[String(slot.n)]).filter(function (id) { var f = figOf(id); return f && str(f.source) === src; });
          var td = el("td");
          if (!ids.length) {
            td.appendChild(el("span", "dot is-none"));
          } else {
            // One marker per provenance status the page draws from this source, so an estimate never hides
            // an observed value beside it (UI round 6).
            KINDS.forEach(function (k) {
              var of = ids.filter(function (id) { return kindOf(FIG[id]) === k[0]; });
              if (!of.length) return;
              var dot = el("span", "dot is-" + k[0]);
              dot.setAttribute("title", of.join(", "));
              td.appendChild(dot);
              td.appendChild(el("span", "sr-only", of.join(", ") + ": " + t(k[1])));
            });
          }
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      });
      tbl.appendChild(tbody);
      wrap.appendChild(tbl);
      body.appendChild(wrap);
      var legend = el("div", "trace-legend");
      KINDS.forEach(function (k) {
        if (!count[k[0]]) return;
        var item = el("span");
        item.appendChild(el("span", "dot is-" + k[0]));
        item.appendChild(document.createTextNode(t(k[1]) + (k[0] === "estimate" && estimatePending ? ", " + t("notTechReviewed").toLowerCase() : "")));
        legend.appendChild(item);
      });
      if (!techOff) legend.appendChild(el("span", null, t("traceNote")));
      // The pending-estimates badge closes the legend row instead of taking a row of its own (16:9 budget).
      if (note) { legend.appendChild(note); note = null; }
      body.appendChild(legend);
    }
    if (note) top.appendChild(note);

    // Until when a review's figures are real.
    var pr = isObj(idea.period) ? idea.period : {}, ru = str(pr.real_until), to = str(pr.to);
    if (isReview && ru && ru < to + "-" + new Date(+to.slice(0, 4), +to.slice(5), 0).getDate()) body.appendChild(el("p", "muted", t("realUntil", { date: formatDate(ru) })));

    // Every projected figure by name with its basis, and every assumed one when no tech document holds the full
    // table (spec 011); none, nothing said.
    var listed = FIG_ORDER.filter(function (id) { return FIG[id].label === "projected" || (techOff && FIG[id].label === "assumed"); });
    if (listed.length) {
      var box = el("div", "trace-listed");
      box.appendChild(el("p", "trace-listed-title", t(techOff ? "listedTitle" : "projected")));
      var ul = el("ul");
      listed.forEach(function (id) {
        var f = FIG[id];
        var li = el("li");
        li.appendChild(el("span", "trace-listed-name", str(f.name).trim() ? str(f.name).trim() + " (" + id + ")" : id));
        li.appendChild(document.createTextNode(": " + formatValue(f)));
        if (f.label === "projected") {
          li.appendChild(document.createTextNode(" (" + t("projected").toLowerCase() + "; " + t("basis").toLowerCase() + ": " + str(f.basis).trim() + ")"));
        }
        ul.appendChild(li);
      });
      box.appendChild(ul);
      body.appendChild(box);
    }

    shell.sec.appendChild(body);
    shell.sec.appendChild(shell.foot);
    deck.appendChild(shell.frame);
  })();

  // Closing page (D1, FR-010): only with board.closing; the decision as the title, then each action and by when,
  // with who does it when any action names someone (spec 011 FR-021: an owner is optional, an empty cell stays
  // empty). A missing date shows the gap form in its cell.
  if (closing) (function () {
    var shell = slideShell(t("closingSection"), total - 1);
    shell.frame.setAttribute("id", "slide-closing");
    shell.sec.className = "slide layout-closing";
    shell.sec.setAttribute("aria-label", t("closingSection"));
    var refs = [];
    var ctx = { refs: refs, role: "title", sources: [], shownGaps: [] };
    var h2 = el("h2", "slide-title");
    h2.appendChild(richText(closing.decision, ctx));
    shell.head.appendChild(h2);
    var body = el("div", "slide-body");
    var actions = arr(closing.actions).filter(isObj);
    if (!actions.length) {
      body.appendChild(el("p", "closing-none", t("closingNoActions")));
    } else {
      var tbl = el("table", "closing-actions");
      var thead = el("thead");
      var hr = el("tr");
      var owners = actions.some(function (a) { return str(a.owner).trim(); });
      var cols = owners ? ["what", "owner", "when"] : ["what", "when"];
      cols.map(function (k) { return { what: "colAction", owner: "colOwner", when: "colDue" }[k]; }).forEach(function (k) {
        var th = el("th", null, t(k));
        th.setAttribute("scope", "col");
        hr.appendChild(th);
      });
      thead.appendChild(hr);
      tbl.appendChild(thead);
      var tbody = el("tbody");
      actions.forEach(function (a) {
        var tr = el("tr");
        cols.forEach(function (k, i) {
          var cell = el(i ? "td" : "th");
          if (!i) cell.setAttribute("scope", "row");
          var v = k === "when" && /^\d{4}-\d{2}-\d{2}$/.test(str(a[k])) ? formatDate(str(a[k])) : a[k];
          if (str(v).trim()) cell.appendChild(richText(v, ctx)); else if (k !== "owner") cell.appendChild(gapBadge());
          tr.appendChild(cell);
        });
        tbody.appendChild(tr);
      });
      tbl.appendChild(tbody);
      body.appendChild(tbl);
    }
    shell.sec.appendChild(body);
    var src = sourcesLine({ refs: refs, sources: [] }, true);
    if (src) shell.lines.appendChild(src);
    shell.sec.appendChild(shell.foot);
    deck.appendChild(shell.frame);
  })();

  // A footer that does not fit its one line is marked where it shows, never cut silently (edge case,
  // "footer does not fit"): fitSlides below sets it once the page is laid out; the render check reports it.

  // On a phone, SIPOC rows, phone lists and the source matrix read as labelled records.
  labelTableCells(deck, ".vb-sipoc-table, .trace-matrix, .vb-phone-only table");

  // Footer key slot (spec 009 frame): each part's key (hub hard/soft, Gantt diamond, chart marks) leaves the body
  // for the one-line footer, after the sources and before the estimate key; an entry two blocks share shows once.
  Array.prototype.forEach.call(deck.querySelectorAll(".frame"), function (frame) {
    var keys = frame.querySelectorAll(".slide-body .vb-foot-key");
    var lines = frame.querySelector(".foot-lines");
    if (!keys.length || !lines) return;
    var slot = el("span", "foot-key"), seen = {};
    Array.prototype.forEach.call(keys, function (row) {
      Array.prototype.slice.call(row.childNodes).forEach(function (item) {
        var said = item.textContent;
        if (!hasOwn.call(seen, said)) { seen[said] = true; slot.appendChild(item); }
      });
      row.parentNode.removeChild(row);
    });
    lines.appendChild(slot);
  });

  // Estimates (FR-006): a figure followed by its label takes a hatched underline, and the label stays for screen
  // readers only; any other label becomes a hatched swatch (board.css). The footer then carries the key once.
  Array.prototype.forEach.call(deck.querySelectorAll(".frame"), function (frame) {
    if (!/^slide-(\d+|appendix)$/.test(frame.id)) return;
    var found = frame.querySelectorAll(".slide-head .badge-est, .slide-lead .badge-est, .slide-body .badge-est");
    if (!found.length) return;
    Array.prototype.forEach.call(found, function (b) {
      var kids = b.parentNode.childNodes;
      var prev = kids[Array.prototype.indexOf.call(kids, b) - 1];
      if (prev && prev.nodeType === 1 && prev.getAttribute("data-figure")) {
        var cls = prev.getAttribute("class");
        prev.setAttribute("class", (cls ? cls + " " : "") + "is-est");
        b.className = "sr-only";
      }
    });
    var lines = frame.querySelector(".foot-lines");
    if (lines) lines.appendChild(estimateKey());
  });

  // Fit (spec 009 frame): at slide width every slide keeps to 720 of the 1280 design, and nothing is cut.
  // An appendix too tall first shows its frameworks by name and origin only. A body that is too tall first lowers its tallest plots (each to no less than 60% of its height,
  // drawn smaller and centred), then steps its type down in even steps to 80%. A slide or footer that
  // still does not fit keeps the dashed outline and the render check reports it. A narrow frame (a
  // phone) grows taller instead and is never scaled.
  var fitted = [], refit = [];
  function fitSlides() {
    fitted.forEach(function (node) {
      node.style.removeProperty("max-height"); node.style.removeProperty("zoom"); node.style.removeProperty("--fit-zoom");
    });
    refit.forEach(function (r) { r[0].className = r[0].className.replace(" comp-split-50", " comp-" + r[1]); });
    fitted = [];
    refit = [];
    Array.prototype.forEach.call(deck.querySelectorAll(".slide"), function (sec) {
      var body = null, foot = null;
      for (var i = 0; i < sec.childNodes.length; i++) {
        var kid = sec.childNodes[i];
        if (kid.nodeType !== 1) continue;
        if (/(^| )slide-body( |$)/.test(kid.className)) body = kid;
        if (/(^| )slide-foot( |$)/.test(kid.className)) foot = kid;
      }
      sec.className = sec.className.replace(/ is-overfull/g, "");
      if (foot) foot.className = foot.className.replace(/ is-over/g, "");
      var w = sec.getBoundingClientRect().width;
      if (!w || w < 900) return;
      if (foot) {
        var lines = foot.querySelector(".foot-lines");
        if (lines && lines.scrollWidth > lines.clientWidth + 1) foot.className += " is-over";
      }
      if (!body) return;
      var want = w * 720 / 1280;
      var over = function () { return sec.getBoundingClientRect().height - want; };
      // An appendix that does not fit first drops the frameworks' results and keeps their names and origins.
      var fwBox = body.querySelector(".app-frameworks");
      if (fwBox) {
        fwBox.className = fwBox.className.replace(/ is-brief/g, "");
        if (over() > 0.5 && fwBox.querySelector(".fw-result")) fwBox.className += " is-brief";
      }
      shrinkBody(body, over);
      // A side column too narrow for its evidence (hero-side, focus-banner) that still does not fit takes the
      // even halves of split-50 when they fit; otherwise the slide keeps its own composition.
      var own = / comp-(hero-side|focus-banner)( |$)/.exec(sec.className);
      if (over() > 0.5 && own && /(^| )split( |$)/.test(body.className)) {
        unshrink(body);
        sec.className = sec.className.replace(" comp-" + own[1], " comp-split-50");
        shrinkBody(body, over);
        if (over() > 0.5) {
          unshrink(body);
          sec.className = sec.className.replace(" comp-split-50", " comp-" + own[1]);
          shrinkBody(body, over);
        } else {
          refit.push([sec, own[1]]);
        }
      }
      if (over() > 0.5) sec.className += " is-overfull";
    });
  }
  // Lowers the tallest plots, then steps the type down; each change is kept in `fitted` to undo on the next fit.
  function shrinkBody(body, over) {
    if (over() > 0.5) {
      var plots = Array.prototype.slice.call(body.querySelectorAll("svg")).map(function (svg) {
        return { svg: svg, h: svg.getBoundingClientRect().height };
      }).filter(function (p) { return p.h > 120; }).sort(function (a, b) { return b.h - a.h; });
      // A plot that does not set the slide's height (a shorter column beside it) is left as it was.
      for (var j = 0; j < plots.length && over() > 0.5; j++) {
        var before = over();
        var cut = Math.min(before, plots[j].h * 0.4);
        plots[j].svg.style.setProperty("max-height", Math.floor(plots[j].h - cut) + "px");
        if (over() > before - 1) plots[j].svg.style.removeProperty("max-height");
        else fitted.push(plots[j].svg);
      }
    }
    var z = 1;
    while (over() > 0.5 && z > 0.805) {
      z = Math.round((z - 0.04) * 100) / 100;
      body.style.setProperty("zoom", String(z));
      body.style.setProperty("--fit-zoom", String(z));
      if (fitted.indexOf(body) < 0) fitted.push(body);
    }
  }
  function unshrink(body) {
    [body].concat(Array.prototype.slice.call(body.querySelectorAll("svg"))).forEach(function (node) {
      node.style.removeProperty("max-height"); node.style.removeProperty("zoom"); node.style.removeProperty("--fit-zoom");
    });
  }
  // Printing starts from the screen layout, so a window narrower than the slide would fit the wrong width, or
  // nothing under 900px, and add pages. The deck takes the paper's width while it is measured.
  function fitForPrint() {
    deck.style.setProperty("width", "338.67mm");
    deck.style.setProperty("padding", "0");
    fitSlides();
    deck.style.removeProperty("width");
    deck.style.removeProperty("padding");
  }
  fitSlides();
  if (typeof window !== "undefined" && window.addEventListener) {
    var fitTimer = null;
    window.addEventListener("resize", function () { clearTimeout(fitTimer); fitTimer = setTimeout(fitSlides, 120); });
    window.addEventListener("beforeprint", fitForPrint);
    window.addEventListener("afterprint", fitSlides);
  }

  // Arrow keys and Page Up / Page Down move one slide.
  document.addEventListener("keydown", function (e) {
    if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
    var dir = (e.key === "ArrowRight" || e.key === "PageDown") ? 1 : ((e.key === "ArrowLeft" || e.key === "PageUp") ? -1 : 0);
    if (!dir) return;
    var frames = Array.prototype.slice.call(deck.querySelectorAll(".frame"));
    var target = null;
    if (dir > 0) {
      for (var i = 0; i < frames.length; i++) if (frames[i].getBoundingClientRect().top > 20) { target = frames[i]; break; }
    } else {
      for (var j = frames.length - 1; j >= 0; j--) if (frames[j].getBoundingClientRect().top < -20) { target = frames[j]; break; }
    }
    if (!target) return;
    e.preventDefault();
    target.scrollIntoView({ block: "start" });
  });
