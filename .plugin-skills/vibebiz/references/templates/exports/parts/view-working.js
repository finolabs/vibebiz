  // vibebiz part: view-working

  // ---- Working page ----
  // The page reads {"page", "figures", "blocks"} (specs/008-artifact-first/plan-2-working-page.md, "Page data"),
  // not a data.json. Core read the data block at load, so drawWorking() sets core's idea, labels, theme and
  // figures again from its input before drawing. The shell calls it once: with the data block (one file) or
  // with what its loader brought from the page's own folder (several files).
  var PLAIN_GAPS = false;
  var WORKING_LABELS = {
    vi: {
      wpInProgress: "Bản đang làm, chưa phải bản trình",
      wpUpdated: "Cập nhật {date}",
      wpSettled: "Đã rõ",
      wpOpen: "Đang làm rõ",
      wpUnknown: "Chưa rõ trạng thái",
      wpSections: "Các mục trên trang",
      wpNoTopics: "Chưa có chủ đề nào có thông tin.",
      wpFigures: "Số liệu đến giờ",
      wpFigure: "Số liệu",
      wpNoFigures: "Chưa có số liệu nào.",
      wpOpenTitle: "Những điều chưa làm rõ",
      wpOwner: "Người bổ sung: {owner}",
      wpOwnerYou: "Người bổ sung: anh/chị",
      wpNext: "Bước tiếp theo",
      wpNotLoaded: "Không tải được phần này của trang. Các phần khác vẫn đúng.",
      wpFiguresNotLoaded: "Không tải được bảng số liệu, nên các số liệu tạm hiện là chưa làm rõ.",
      wpFooter: "Trang do vibebiz dựng từ hồ sơ ý tưởng và cập nhật sau mỗi vòng hỏi.",
      readError: "Không tải được dữ liệu của trang này. Tải lại trang sau ít phút.",
      missingFigure: "chưa làm rõ"
    },
    en: {
      wpInProgress: "Work in progress, not the version to present",
      wpUpdated: "Updated {date}",
      wpSettled: "Settled",
      wpOpen: "Being clarified",
      wpUnknown: "Status not known",
      wpSections: "Sections on this page",
      wpNoTopics: "No topic has any information yet.",
      wpFigures: "Figures so far",
      wpFigure: "Figure",
      wpNoFigures: "No figures yet.",
      wpOpenTitle: "Not yet clarified",
      wpOwner: "To be supplied by: {owner}",
      wpOwnerYou: "To be supplied by: you",
      wpNext: "What comes next",
      wpNotLoaded: "This part of the page could not be loaded. The other parts are correct.",
      wpFiguresNotLoaded: "The figures could not be loaded, so they show as not yet clarified for now.",
      wpFooter: "Page built by vibebiz from the idea's files and updated after every round of questions.",
      readError: "This page's data could not be loaded. Reload the page in a few minutes.",
      missingFigure: "not yet clarified"
    }
  };

  function figureTable(ids) {
    var wrap = el("div", "table-wrap");
    var tbl = el("table", "figures-table");
    tbl.setAttribute("aria-labelledby", "figures-title");
    var head = el("tr");
    [t("wpFigure"), t("colValue"), t("source"), t("period"), t("colKind")].forEach(function (c) { head.appendChild(el("th", null, c)); });
    var thead = el("thead");
    thead.appendChild(head);
    tbl.appendChild(thead);
    // As in the tech view: consecutive figures with the same source form one group, one card on a phone.
    var provKey = function (id) {
      var f = hasOwn.call(FIG, id) ? FIG[id] : null;
      return f && f.source && f.period ? str(f.source) : null;
    };
    var runs = [];
    ids.forEach(function (id) {
      var key = provKey(id);
      var last = runs[runs.length - 1];
      if (last && key !== null && last.key === key) last.ids.push(id);
      else runs.push({ key: key, ids: [id] });
    });
    var sameIn = function (run, field) {
      return run.ids.every(function (id) { return str(FIG[id][field]) === str(FIG[run.ids[0]][field]); });
    };
    runs.forEach(function (run) {
      var tbody = el("tbody", run.ids.length > 1 ? "fig-group" : null);
      var grouped = run.ids.length > 1;
      var samePeriod = grouped && sameIn(run, "period");
      var sameKind = grouped && sameIn(run, "label");
      if (grouped) {
        var f0 = FIG[run.ids[0]];
        var pr = el("tr", "fig-prov");
        var pd = el("td", "fig-prov-cell");
        pd.setAttribute("colspan", "5");
        pd.setAttribute("data-label", t("source"));
        pd.appendChild(el("span", null, t("source") + ": " + str(f0.source)));
        if (samePeriod) pd.appendChild(el("span", null, t("period") + ": " + str(f0.period)));
        if (sameKind) {
          var kk = el("span", null, t("colKind") + ": ");
          kk.appendChild(kindText(f0));
          pd.appendChild(kk);
        }
        pr.appendChild(pd);
        tbody.appendChild(pr);
      }
      run.ids.forEach(function (id) {
        var f = FIG[id];
        var tr = el("tr");
        // The figure's plain name, never its id: the page shows no code. It heads its row for a screen reader.
        var nm = el("th", "wp-fig-name", str(f.name) || "—");
        nm.setAttribute("scope", "row");
        tr.appendChild(nm);
        var v = el("td", "num-cell", formatValue(f));
        if (isEstimate(f)) v.appendChild(estimateBadge());
        tr.appendChild(v);
        var pc = grouped ? "vb-grp-prov" : null;
        tr.appendChild(f.source ? el("td", pc, str(f.source)) : el("td", "missing", t("noSource")));
        tr.appendChild(f.period ? el("td", samePeriod ? pc : null, str(f.period)) : el("td", "missing", t("noPeriod")));
        var k = el("td", sameKind ? pc : null);
        k.appendChild(kindText(f));
        tr.appendChild(k);
        tbody.appendChild(tr);
      });
      tbl.appendChild(tbody);
    });
    wrap.appendChild(tbl);
    return wrap;
  }

  // Core's theme step, run again on the page's own theme (core ran it on the data block at load).
  function applyWorkingTheme(theme) {
    if (!isObj(theme)) return;
    var root = document.documentElement.style;
    ["light", "dark"].forEach(function (mode) {
      var set = theme[mode];
      if (!isObj(set)) return;
      var out = themeMode(set, mode, document.documentElement.getAttribute("data-view"));
      Object.keys(out).forEach(function (key) {
        root.setProperty("--brand-" + key.replace(/_/g, "-") + "-" + mode, out[key]);
      });
    });
    var fonts = theme.fonts;
    if (isObj(fonts)) {
      ["display", "text"].forEach(function (key) {
        var v = fonts[key];
        if (typeof v !== "string" || !/^[A-Za-z0-9 ,"'-]{1,200}$/.test(v)) return;
        var names = [], cur = "", q = "";
        for (var i = 0; i < v.length; i++) {
          var ch = v.charAt(i);
          if (q) { if (ch === q) q = ""; } else if (ch === '"' || ch === "'") q = ch; else if (ch === ",") { names.push(cur); cur = ""; continue; }
          cur += ch;
        }
        names.push(cur);
        names = names.map(function (n) { n = n.trim(); return /^["']/.test(n) ? n : n.replace(/ {2,}/g, " "); });
        if (names.some(function (n) { return !/^(?:"[A-Za-z0-9 ,'-]+"|'[A-Za-z0-9 ,"-]+'|[A-Za-z0-9-]+(?: [A-Za-z0-9-]+)*)$/.test(n); })) return;
        root.setProperty("--brand-font-" + key, names.join(", ") + ", " + FONT_STACK);
      });
    }
  }

  // input: {"page", "figures", "blocks"}, or null when page.json could not be read.
  // figuresLost: figures.json could not be loaded (several files only).
  // The shape both shells accept for the figures and for a block file; anything else shows the same notice
  // on the one-file page as on the several-file page.
  function workingFigures(v) {
    return Array.isArray(v) && v.every(function (f) {
      return isObj(f) && typeof f.id === "string" && f.id && (typeof f.value === "number" || (typeof f.value === "string" && f.value.trim())) && str(f.unit).trim();
    });
  }
  function workingBlock(v) {
    return isObj(v) && isObj(v.block) && typeof v.block.type === "string" && v.block.type !== "";
  }

  function drawWorking(input, figuresLost) {
    var page = isObj(input) && isObj(input.page) ? input.page : null;
    if (page && !figuresLost && !workingFigures(input.figures)) { figuresLost = true; input.figures = []; }
    idea = page && isObj(page.idea) ? page.idea : {};
    data = { idea: idea, numbers: isObj(input) ? input.figures : null, theme: page ? page.theme : null };
    readError = !page;
    lang = /^[A-Za-z]{2,3}(-[A-Za-z0-9]{1,8})*$/.test(str(idea.language)) ? idea.language : "vi";
    isVi = lang.toLowerCase() === "vi" || lang.toLowerCase().indexOf("vi-") === 0;
    L = {};
    [isVi ? LABELS.vi : LABELS.en, isVi ? WORKING_LABELS.vi : WORKING_LABELS.en].forEach(function (set) {
      for (var k in set) if (hasOwn.call(set, k)) L[k] = set[k];
    });
    document.documentElement.setAttribute("lang", lang);
    if (!isVi) {
      Array.prototype.slice.call(document.querySelectorAll("[data-label]")).forEach(function (node) {
        var key = node.getAttribute("data-label");
        if (hasOwn.call(L, key)) node.textContent = L[key];
      });
    }
    applyWorkingTheme(data.theme);
    techOff = idea.estimate_status === "not-applicable";
    estimatePending = !techOff && idea.estimate_status !== "tech-reviewed";
    FIG = {};
    FIG_ORDER = [];
    arr(data.numbers).forEach(function (f) {
      if (isObj(f) && typeof f.id === "string" && !hasOwn.call(FIG, f.id)) { FIG[f.id] = f; FIG_ORDER.push(f.id); }
    });
    GAPS = [];
    EVERY_DIGIT = true;

    var head = document.getElementById("doc-head");
    document.getElementById("idea-title").textContent = str(idea.title);
    if (idea.title) document.title = "vibebiz · " + str(idea.title);
    var sentence = document.getElementById("idea-sentence");
    if (str(idea.sentence)) sentence.appendChild(richText(idea.sentence, { refs: [], role: "title" }));
    else if (page) sentence.appendChild(gapBadge());
    // Metadata line (decision D6): the label, the update date and a link to the next step at the end of the page.
    var metaLine = document.getElementById("wp-meta");
    if (idea.updated) metaLine.appendChild(el("span", "wp-updated", t("wpUpdated", { date: formatDate(str(idea.updated)) })));
    if (page) {
      var nextLink = el("a", "wp-next-link", t("wpNext"));
      nextLink.setAttribute("href", "#sec-next");
      metaLine.appendChild(nextLink);
    }
    var nav = document.getElementById("doc-nav");
    if (!isVi) nav.setAttribute("aria-label", t("wpSections"));
    head.removeChild(nav);
    headerMeta(head);
    head.appendChild(nav);
    if (!page) return;
    // Section list (spec 009 FR-018): shown from six sections, the topics plus what is not yet clarified and the
    // figures; the next step is reached from the metadata line.
    var toc = document.getElementById("toc");
    var tocItems = [];
    function addToc(label, anchor) { tocItems.push({ label: label, anchor: anchor }); }

    // Topics in the page's order, each with its state and its blocks.
    var box = document.getElementById("topics");
    var blocks = isObj(input.blocks) ? input.blocks : {};
    var topics = arr(page.topics).filter(isObj);
    if (!topics.length) box.appendChild(el("p", "muted", t("wpNoTopics")));
    topics.forEach(function (topic, i) {
      var ctx = { refs: [], role: "doc", seriesPeriod: true };
      var sec = el("section", "doc-section");
      var anchor = "wp-topic-" + (i + 1);
      sec.setAttribute("id", anchor);
      var heading = str(topic.heading) || t("gap");
      sec.appendChild(el("h2", null, heading));
      addToc(heading, anchor);
      // A state the page does not know shows as unknown, never as settled or open (FR-020).
      var state = topic.state === "settled" ? "settled" : topic.state === "open" ? "open" : "unknown";
      sec.appendChild(el("p", "wp-state is-" + state, t(state === "settled" ? "wpSettled" : state === "open" ? "wpOpen" : "wpUnknown")));
      arr(topic.blocks).forEach(function (id) {
        var file = typeof id === "string" && hasOwn.call(blocks, id) ? blocks[id] : null;
        if (!workingBlock(file)) { sec.appendChild(el("p", "notice bad", t("wpNotLoaded"))); return; }
        validBlocks([file.block]).forEach(function (b) {
          var node = renderBlock(b, ctx);
          if (node) sec.appendChild(node);
        });
      });
      var src = sourcesLine(ctx);
      if (src) {
        var meta = el("div", "section-meta");
        meta.appendChild(src);
        sec.appendChild(meta);
      }
      box.appendChild(sec);
    });

    var figSec = document.getElementById("sec-figures");
    var figTitle = el("h2", null, t("wpFigures"));
    figTitle.id = "figures-title";
    figSec.appendChild(figTitle);
    addToc(t("wpFigures"), "sec-figures");
    if (figuresLost) figSec.appendChild(el("p", "notice bad", t("wpFiguresNotLoaded")));
    if (FIG_ORDER.length) figSec.appendChild(figureTable(FIG_ORDER));
    else if (!figuresLost) figSec.appendChild(el("p", "muted", t("wpNoFigures")));

    var openSec = document.getElementById("sec-open");
    openSec.appendChild(el("h2", null, t("wpOpenTitle")));
    addToc(t("wpOpenTitle"), "sec-open");
    var open = arr(page.open).filter(function (o) { return isObj(o) && str(o.text); });
    if (!open.length) openSec.appendChild(el("p", "muted", t("noGaps")));
    else {
      var list = el("div", "gaps-list");
      var ul = el("ul");
      open.forEach(function (o) {
        var li = el("li");
        li.appendChild(gapBadge());
        li.appendChild(el("span", null, str(o.text)));
        li.appendChild(el("span", "muted", str(o.owner) ? t("wpOwner", { owner: str(o.owner) }) : t("wpOwnerYou")));
        ul.appendChild(li);
      });
      list.appendChild(ul);
      openSec.appendChild(list);
    }

    var nextSec = document.getElementById("sec-next");
    nextSec.appendChild(el("h2", null, t("wpNext")));
    if (str(page.next)) nextSec.appendChild(el("p", "wp-next", str(page.next)));
    else nextSec.appendChild(gapBadge());

    // The list follows the page's order: topics, what is not yet clarified, figures.
    var order = ["sec-open", "sec-figures"];
    tocItems.sort(function (a, b) { return order.indexOf(a.anchor) - order.indexOf(b.anchor); });
    if (tocItems.length >= 6) {
      tocItems.forEach(function (it) {
        var li = el("li");
        var a = el("a", null, it.label);
        a.setAttribute("href", "#" + it.anchor);
        li.appendChild(a);
        toc.appendChild(li);
      });
      nav.removeAttribute("hidden");
    }

    // Narrow screens show each table row as a labelled record, as in the tech view.
    labelTableCells(document.body);
    Array.prototype.forEach.call(document.querySelectorAll(".vb-radar-doc, .vb-slope-doc"), markSharedProvenance);
  }
