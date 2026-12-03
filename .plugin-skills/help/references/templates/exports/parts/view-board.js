  // vibebiz part: view-board

  // Visible words, a figure reference counting as one.
  function words(text) {
    var s = str(text).replace(/\{\{[^}]*\}\}/g, "x").trim();
    return s ? s.split(/\s+/).length : 0;
  }

  function blockWords(b) {
    if (b.type === "text") return words(b.text);
    if (b.type === "list") {
      return arr(b.items).reduce(function (n, it) { return n + words(isObj(it) ? it.text : it); }, 0);
    }
    if (b.type === "callout") return words(b.text);
    return 0;
  }

  function blockText(b) {
    if (b.type === "text") return str(b.text);
    if (b.type === "callout") return (b.label ? str(b.label) + ": " : "") + str(b.text);
    if (b.type === "list") return arr(b.items).map(function (it) { return str(isObj(it) ? it.text : it); }).join("; ");
    return "";
  }
  // ---- Board deck ----
  var PLAIN_GAPS = true;
  var SLIDE_MAP = [
    { n: 1, label: "slide1" }, { n: 2, label: "slide2" }, { n: 3, label: "slide3" },
    { n: 4, label: "slide4" }, { n: 5, label: "slide5" }, { n: 6, label: "slide6" },
    { n: 7, label: "slide7" }, { n: 8, label: "slide8" }, { n: 9, label: "slide9" },
    { n: "appendix", label: "slideAppendix" }
  ];
  // Message plus text, list and callout blocks; beyond this they go to the footer notes.
  var WORD_LIMIT = 30;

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
  var VALID_COMPS = { "hero-side": 1, "hero-full": 1, "split-50": 1, "top-kpi-strip": 1, bento: 1, "focus-banner": 1 };
  // Blocks that count toward the word limit.
  var WORDY = { text: 1, list: 1, callout: 1 };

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

  document.getElementById("idea-title").textContent = str(idea.title);
  if (idea.title) document.title = "vibebiz · " + str(idea.title);
  headerMeta(document.getElementById("deck-meta"));

  var deck = document.getElementById("slides");
  var total = SLIDE_MAP.length + 1;
  var slideRefs = {};

  function slideShell(kickerN, kickerLabel, index) {
    var frame = el("div", "frame");
    var sec = el("section", "slide");
    var head = el("header", "slide-head");
    var kicker = el("div", "kicker");
    kicker.appendChild(el("span", "kicker-n", kickerN));
    kicker.appendChild(el("span", null, kickerLabel));
    if (idea.draft === true) kicker.appendChild(el("span", "tag-gap", t("draftShort")));
    head.appendChild(kicker);
    sec.appendChild(head);
    var foot = el("footer", "slide-foot");
    var lines = el("div", "foot-lines");
    foot.appendChild(lines);
    foot.appendChild(el("span", "pageno", t("slideOf", { n: index + 1, total: total })));
    frame.appendChild(sec);
    return { frame: frame, sec: sec, head: head, foot: foot, lines: lines };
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

  SLIDE_MAP.forEach(function (slot, index) {
    var s = byN[String(slot.n)] || null;
    var isAppendix = slot.n === "appendix";
    var refs = [];
    var sources = [];
    var shownGaps = [];
    var C = function (role) { return { refs: refs, role: role, sources: sources, shownGaps: shownGaps }; };
    var shell = slideShell(isAppendix ? t("appendix") : String(slot.n), t(slot.label), index);
    shell.frame.setAttribute("id", "slide-" + slot.n);
    shell.sec.setAttribute("aria-label", t(slot.label));

    var h2 = el("h2", "slide-title");
    h2.appendChild(s && s.title ? richText(s.title, C("title")) : document.createTextNode(t(slot.label)));
    shell.head.appendChild(h2);
    if (s && s.message) { var msg = el("p", "slide-message"); msg.appendChild(richText(s.message, C("title"))); shell.head.appendChild(msg); }

    var blocks = s ? validBlocks(s.blocks) : [];
    var notes = [];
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
        b = absorbGapItems(b, signs);
        if (!b) return;
        var col = b.type === "meter" ? 0 : (b.type === "questions" ? 2 : 1);
        var role = b.type === "list" || b.type === "questions" ? "cards" : "aside";
        cols[col].appendChild(renderBlock(b, C(role)));
      });
      cols[0].appendChild(gapChips(signs));
      if (s && s.diagram) cols[1].appendChild(diagramSlot(s.diagram, C("aside")));
      body = el("div", "slide-body");
      cols.forEach(function (c) { if (c.childNodes.length) body.appendChild(c); });
    } else {
      var hero = el("div", "hero");
      var extra = el("div", "hero-extra");
      var aside = el("div", "aside");
      var pick = pickLayout(s || {}, blocks);
      layout = pick.layout;
      if (layout !== "diagram" && pick.hero >= 0) heroBlock = blocks[pick.hero];
      comp = inferComposition(s, layout, heroBlock, blocks);
      // top-kpi-strip: the figures blocks form a row above the hero; the rest stay beside it.
      var strip = el("div", "kpi-strip");
      var used = words(s && s.message);
      if (layout === "diagram") {
        hero.appendChild(diagramSlot(s.diagram, C("hero")));
      } else if (pick.hero >= 0) {
        // A plot alone across the body (hero-full, or a hero with no side column) draws to the body's width
        // (UI round 9).
        var heroCtx = C("hero");
        var alone = !(s && s.diagram) && blocks.every(function (b, i) { return i === pick.hero || b.place === "hero"; });
        if (comp === "hero-full" || alone) heroCtx.wide = true;
        hero.appendChild(renderBlock(heroBlock, heroCtx));
        used += blockWords(heroBlock);
      } else {
        var hg = el("div", "hero-gap");
        hg.appendChild(gapBadge());
        hero.appendChild(hg);
      }
      // Supporting blocks: beside the hero, or under it with place "hero"; a
      // chips list stays with the block before it.
      var last = extra;
      blocks.forEach(function (b, i) {
        if (i === pick.hero && layout !== "diagram") return;
        if (WORDY[b.type]) {
          var w = blockWords(b);
          if (used + w > WORD_LIMIT) { notes.push(b); return; }
          used += w;
        }
        var target = comp === "top-kpi-strip" && b.type === "figures" ? strip :
          (b.place === "hero" ? extra : (b.type === "list" && b.form === "chips" ? last : aside));
        target.appendChild(renderBlock(b, C("aside")));
        last = target;
      });
      if (s && s.diagram && layout !== "diagram") aside.appendChild(diagramSlot(s.diagram, C("aside")));
      if (extra.childNodes.length) hero.appendChild(extra);
      var hasAside = aside.childNodes.length > 0;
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
    var gaps = gapsFor("slide", slot.n).filter(function (g) { return shownGaps.indexOf(str(g.field)) < 0; });
    if (!blocks.length || gaps.length) {
      var gbox = el("div", "slide-gaps");
      if (!blocks.length && !gaps.length) gbox.appendChild(gapBadge());
      gaps.forEach(function (g) { gbox.appendChild(gapBadge(str(g.field))); });
      shell.head.appendChild(gbox);
    }

    // Footer: figure sources, frameworks with their result, then notes that did not fit.
    var fw = s ? frameworksLine(s.frameworks, C("aside"), true) : null;
    var src = sourcesLine({ refs: refs, sources: sources });
    if (src) shell.lines.appendChild(src);
    if (fw) shell.lines.appendChild(fw);
    if (notes.length) {
      var np = el("p", "notes");
      np.appendChild(el("span", "line-label", t("notes") + ": "));
      notes.forEach(function (b, i) {
        if (i) np.appendChild(document.createTextNode("; "));
        np.appendChild(richText(blockText(b), C("aside")));
      });
      shell.lines.appendChild(np);
    }
    slideRefs[String(slot.n)] = refs;
    shell.sec.appendChild(shell.foot);
    deck.appendChild(shell.frame);
  });

  // Trace page: the figures by kind, which slide uses which source, and the
  // fields each slide came from. Built from numbers[] and the slides' refs.
  (function () {
    var shell = slideShell(t("appendix"), t("traceTitle"), total - 1);
    shell.frame.setAttribute("id", "slide-trace");
    shell.sec.className = "slide layout-trace";
    shell.sec.setAttribute("aria-label", t("traceTitle"));
    shell.head.appendChild(el("h2", "slide-title", FIG_ORDER.length ? t("traceHeadlineCount", { n: FIG_ORDER.length }) : t("traceHeadline")));
    var body = el("div", "slide-body");

    function kindOf(f) {
      if (f.estimate === true) return "estimate";
      if (f.label === "measured") return "measured";
      if (f.label === "assumed") return "assumed";
      return "unknown";
    }
    var KINDS = [["measured", "kindMeasured"], ["assumed", "kindAssumed"], ["estimate", "kindEstimate"], ["unknown", "noLabel"]];
    var count = { measured: 0, assumed: 0, estimate: 0, unknown: 0 };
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
      SLIDE_MAP.forEach(function (slot) {
        var th = el("th", null, slot.n === "appendix" ? t("appendixShort") : String(slot.n));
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
        SLIDE_MAP.forEach(function (slot) {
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
      legend.appendChild(el("span", null, t("traceNote")));
      // The pending-estimates badge closes the legend row instead of taking a row of its own (16:9 budget).
      if (note) { legend.appendChild(note); note = null; }
      body.appendChild(legend);
    }
    if (note) top.appendChild(note);


    shell.sec.appendChild(body);
    shell.sec.appendChild(shell.foot);
    deck.appendChild(shell.frame);
  })();

  // On a phone, SIPOC rows, phone lists and the source matrix read as labelled records.
  labelTableCells(deck, ".vb-sipoc-table, .trace-matrix, .vb-phone-only table");

  // One "not tech-reviewed" badge per slide, in the kicker row, instead of one beside every estimate.
  Array.prototype.forEach.call(deck.querySelectorAll(".frame"), function (frame) {
    if (!/^slide-(\d+|appendix)$/.test(frame.id)) return;
    var found = frame.querySelectorAll(".slide-head .badge-est, .slide-body .badge-est");
    if (!found.length) return;
    Array.prototype.forEach.call(found, function (b) { b.parentNode.removeChild(b); });
    var kicker = frame.querySelector(".kicker");
    if (kicker) kicker.appendChild(estimateBadge());
  });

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
