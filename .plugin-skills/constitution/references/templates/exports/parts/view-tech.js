  // vibebiz part: view-tech
  // Figures ledger, one table grammar (spec 009 FR-016, mock tech-css v4 A): figures are grouped into runs that
  // share a name (when the data names them) or else a source; each run opens with a group row that says the
  // name and unit, or the source, once. The rows keep period, value and code. A source or kind shared by every
  // figure in the table is said once in a line under it; one shared by a run sits in the run's group row; one
  // that changes inside a run gets its own column. On a narrow screen the table scrolls sideways; in print its
  // header repeats on every page.
  function figureTable(ids) {
    var wrap = el("div", "table-wrap");
    var tbl = el("table", "figures-table");
    var figs = ids.map(function (id) { return { id: id, f: hasOwn.call(FIG, id) ? FIG[id] : null }; });
    var known = figs.filter(function (x) { return x.f; });
    var allSame = function (list, field) {
      return list.length > 0 && list.every(function (x) { return str(x.f[field]) && str(x.f[field]) === str(list[0].f[field]); });
    };
    var tableSource = known.length === figs.length && allSame(known, "source");
    var tableKind = known.length === figs.length && known.length > 0 && known.every(function (x) {
      return (x.f.label === "measured" || x.f.label === "assumed") && x.f.label === known[0].f.label;
    });
    var keyOf = function (x) {
      if (!x.f) return null;
      var name = str(x.f.name).trim();
      if (name) return "n:" + name;
      return x.f.source ? "s:" + str(x.f.source) : null;
    };
    var runs = [];
    figs.forEach(function (x) {
      var key = keyOf(x);
      var last = runs[runs.length - 1];
      if (last && key !== null && last.key === key) last.items.push(x);
      else runs.push({ key: key, items: [x] });
    });
    runs.forEach(function (run) {
      var list = run.items.filter(function (x) { return x.f; });
      run.named = !!run.key && run.key.charAt(0) === "n";
      run.sameUnit = run.named && list.length === run.items.length && allSame(list, "unit");
      run.sameSource = !tableSource && list.length === run.items.length && allSame(list, "source");
      run.sameKind = !tableKind && list.length === run.items.length && list.every(function (x) { return x.f.label === list[0].f.label; });
    });
    var sourceCol = !tableSource && runs.some(function (r) { return !r.sameSource && !(r.key && r.key.charAt(0) === "s"); });
    var kindCol = !tableKind && runs.some(function (r) { return !r.sameKind; });
    var cols = [t("period"), t("colValue"), t("colId")];
    if (sourceCol) cols.push(t("source"));
    if (kindCol) cols.push(t("colKind"));
    var colgroup = el("colgroup");
    ["fig-c-period", "fig-c-value", "fig-c-code"].concat(sourceCol ? ["fig-c-source"] : [], kindCol ? ["fig-c-kind"] : [])
      .forEach(function (c) { colgroup.appendChild(el("col", c)); });
    tbl.appendChild(colgroup);
    var head = el("tr");
    cols.forEach(function (c) { head.appendChild(el("th", null, c)); });
    var thead = el("thead");
    thead.appendChild(head);
    tbl.appendChild(thead);
    runs.forEach(function (run) {
      var tbody = el("tbody", "fig-group");
      var f0 = run.items[0].f;
      var gr = el("tr", "fig-grp");
      var gh = el("th", "fig-grp-cell");
      gh.setAttribute("colspan", String(cols.length));
      gh.setAttribute("scope", "rowgroup");
      if (!f0) gh.appendChild(el("span", "missing", t("missingFigure", { id: run.items[0].id })));
      else if (run.named) {
        var unit = run.sameUnit ? str(f0.unit) : "";
        gh.appendChild(el("span", "fig-grp-name", str(f0.name).trim() + (unit ? " (" + unit + ")" : "")));
      } else if (run.key) gh.appendChild(el("span", "fig-grp-name", str(f0.source)));
      else gh.appendChild(el("span", "missing", t("noSource")));
      if (f0 && run.named && run.sameSource && !sourceCol) gh.appendChild(el("span", "fig-grp-note", t("source") + ": " + str(f0.source)));
      if (f0 && run.sameKind && !kindCol) {
        var kk = el("span", "fig-grp-note");
        kk.appendChild(kindText(f0));
        gh.appendChild(kk);
      }
      gr.appendChild(gh);
      tbody.appendChild(gr);
      run.items.forEach(function (x) {
        var f = x.f;
        var tr = el("tr");
        if (!f) {
          var miss = el("td", "missing", t("missingFigure", { id: x.id }));
          miss.setAttribute("colspan", String(cols.length - 1));
          tr.appendChild(miss);
          tr.appendChild(el("td", "item-id", x.id));
          tbody.appendChild(tr);
          return;
        }
        tr.appendChild(f.period ? el("td", "fig-period", str(f.period)) : el("td", "missing", t("noPeriod")));
        var v = el("td", "num-cell", run.sameUnit ? formatPlain(f) : formatValue(f));
        if (isEstimate(f)) v.appendChild(estimateBadge());
        tr.appendChild(v);
        tr.appendChild(el("td", "item-id", x.id));
        // A column, once there, holds every row's value, so no cell is left empty.
        if (sourceCol) tr.appendChild(f.source ? el("td", null, str(f.source)) : el("td", "missing", t("noSource")));
        if (kindCol) {
          var k = el("td");
          k.appendChild(kindText(f));
          tr.appendChild(k);
        }
        tbody.appendChild(tr);
      });
      tbl.appendChild(tbody);
    });
    wrap.appendChild(tbl);
    var notes = [];
    if (tableSource) notes.push(t("source") + ": " + str(known[0].f.source) + ".");
    if (tableKind) notes.push(t(known[0].f.label === "measured" ? "ledgerAllMeasured" : "ledgerAllAssumed"));
    if (notes.length) {
      var foot = el("p", "fig-ledger-note");
      foot.textContent = notes.join(" ");
      wrap.appendChild(foot);
    }
    return wrap;
  }

  // Last page (spec 009 FR-017, mock tech-prd v4 A): open questions as one table of code, question, who answers
  // and whether it blocks; the decisions vibebiz weighed as a ruled list with each code on the left.
  function questionsTable(b, ctx) {
    var items = arr(b.items).filter(isObj);
    var anyDue = items.some(function (q) { return /^\d{4}-\d{2}-\d{2}$/.test(str(q.due)); });
    var wrap = el("div", "table-wrap");
    var tbl = el("table", "doc-questions");
    var head = el("tr");
    [t("colId"), t("colQuestion"), t("owner"), t("colProgress")].concat(anyDue ? [t("colDue")] : [])
      .forEach(function (c) { head.appendChild(el("th", null, c)); });
    var thead = el("thead");
    thead.appendChild(head);
    tbl.appendChild(thead);
    var body = el("tbody");
    items.filter(function (q) { return q.blocking === true; }).concat(items.filter(function (q) { return q.blocking !== true; }))
      .forEach(function (q) {
        var tr = el("tr");
        tr.appendChild(el("td", "item-id", str(q.id)));
        var tx = el("td");
        if (str(q.text)) tx.appendChild(richText(q.text, ctx)); else tx.appendChild(gapBadge());
        tr.appendChild(tx);
        var ow = el("td");
        if (str(q.owner)) ow.appendChild(document.createTextNode(str(q.owner))); else ow.appendChild(gapBadge(t("owner").toLowerCase()));
        tr.appendChild(ow);
        tr.appendChild(el("td", q.blocking === true ? "q-blocks" : null, t(q.blocking === true ? "blockingShort" : "nonBlockingShort")));
        if (anyDue) {
          var due = /^\d{4}-\d{2}-\d{2}$/.test(str(q.due)) ? str(q.due) : "";
          var dc = el("td");
          if (due) dc.appendChild(document.createTextNode(formatDate(due))); else dc.appendChild(gapBadge(t("answerBy")));
          tr.appendChild(dc);
        }
        body.appendChild(tr);
      });
    tbl.appendChild(body);
    wrap.appendChild(tbl);
    return wrap;
  }

  function weighedList(b, ctx) {
    var box = el("div", "doc-weighed");
    if (str(b.title)) box.appendChild(el("h3", null, str(b.title)));
    var ul = el("ul", "doc-weighed-list");
    arr(b.items).forEach(function (it) {
      var text = str(isObj(it) ? it.text : it);
      if (!text) return;
      // A trailing "(D-004)" is the record's code: it moves to the left column.
      var m = /^(.*?)\s*\(([A-Z]{1,3}-\d{1,4})\)\s*$/.exec(text);
      var li = el("li");
      li.appendChild(el("span", "item-id", m ? m[2] : ""));
      var tx = el("span", "doc-weighed-text");
      tx.appendChild(richText(m ? m[1] : text, ctx));
      li.appendChild(tx);
      ul.appendChild(li);
    });
    box.appendChild(ul);
    return box;
  }

  function renderBlocks(blocks, ctx) {
    var frag = document.createDocumentFragment();
    validBlocks(blocks).forEach(function (b) {
      var node = ctx.section === "open-questions" && b.type === "questions" ? questionsTable(b, ctx)
        : ctx.section === "open-questions" && b.type === "list" && b.mirror_of === "weighed-for-you" ? weighedList(b, ctx)
        : renderBlock(b, ctx);
      if (node) frag.appendChild(node);
    });
    return frag;
  }

  // Spec Kit names of the idea's files and headings, said in Vietnamese on a Vietnamese page (decision D9);
  // the English names stay in spec.md. A name not listed here shows as written. Keys join words with "_".
  var FIELD_VI = {
    "problem_&_why": "Vấn đề và lý do", "outcome": "Kết quả", "clarifications": "Phần làm rõ",
    "alternatives": "Các phương án", "size_and_scenarios": "Quy mô và kịch bản", "cost_&_risk": "Chi phí và rủi ro",
    "user_scenarios_&_testing": "Câu chuyện người dùng", "requirements": "Yêu cầu", "key_entities": "Dữ liệu chính",
    "success_criteria": "Tiêu chí thành công", "ai-fit": "Mức phù hợp của AI", "ai_fit": "Mức phù hợp của AI",
    "assumptions": "Giả định", "glossary": "Thuật ngữ", "glossary.md": "Thuật ngữ",
    "open_questions": "Câu hỏi mở", "open-questions.md": "Câu hỏi mở", "decisions.md": "Quyết định",
    "assumptions.md": "Giả định", "coverage.md": "Bảng độ phủ", "plan.md": "Kế hoạch", "spec.md": "Bản yêu cầu",
    "pilot_roadmap_and_decision_points": "Lộ trình thí điểm và các mốc quyết định"
  };
  function fieldName(name) {
    var n = str(name).trim();
    var bare = n.replace(/^spec\./, "");
    if (!isVi) return bare;
    var story = /^user story (\d+)$/i.exec(bare);
    if (story) return "Câu chuyện " + story[1];
    var key = bare.toLowerCase().replace(/\s+/g, "_");
    return hasOwn.call(FIELD_VI, key) ? FIELD_VI[key] : bare;
  }

  function basedOn(fields) {
    var list = arr(fields).map(fieldName).filter(Boolean);
    if (!list.length) return null;
    var p = el("p", "based-on");
    p.appendChild(el("span", "line-label", t("basedOn") + ": "));
    p.appendChild(document.createTextNode(list.join(", ")));
    return p;
  }

  function gapsList() {
    var box = el("div", "gaps-list");
    box.appendChild(el("h3", null, t("gapsTitle")));
    if (!GAPS.length) { box.appendChild(el("p", "muted", t("noGaps"))); return box; }
    var ul = el("ul");
    gapGroups(true).forEach(function (grp) {
      var li = el("li");
      li.appendChild(gapBadge());
      li.appendChild(el("span", null, gapText(grp.g.field)));
      if (grp.places.length) li.appendChild(el("span", "muted", " (" + grp.places.join("; ") + ")"));
      ul.appendChild(li);
    });
    box.appendChild(ul);
    return box;
  }

  // ---- Tech document ----
  var PLAIN_GAPS = false;
  var SECTION_MAP = [
    { id: "business-context", label: "sec_business_context", required: true },
    { id: "user-stories", label: "sec_user_stories", required: true },
    { id: "requirements", label: "sec_requirements", required: true },
    { id: "key-entities", label: "sec_key_entities", required: true },
    { id: "success-criteria", label: "sec_success_criteria", required: true },
    { id: "assumptions", label: "sec_assumptions", required: false },
    { id: "ai-fit", label: "sec_ai_fit", required: true },
    { id: "non-functional", label: "sec_non_functional", required: true },
    { id: "glossary", label: "sec_glossary", required: true },
    { id: "open-questions", label: "sec_open_questions", required: true }
  ];

  var tech = isObj(data.tech) ? data.tech : {};
  var byId = {};
  var extra = [];
  arr(tech.sections).forEach(function (s) {
    if (!isObj(s) || typeof s.id !== "string" || hasOwn.call(byId, s.id)) return;
    byId[s.id] = s;
  });
  var known = {};
  SECTION_MAP.forEach(function (slot) { known[slot.id] = true; });
  arr(tech.sections).forEach(function (s) {
    if (isObj(s) && typeof s.id === "string" && !known[s.id] && byId[s.id] === s) extra.push({ id: s.id, label: null, required: false });
  });

  document.getElementById("idea-title").textContent = str(idea.title);
  if (idea.title) document.title = "vibebiz · " + str(idea.title);
  headerMeta(document.getElementById("doc-head"));

  var toc = document.getElementById("toc");
  var box = document.getElementById("sections");

  function addToc(label, anchor) {
    var li = el("li");
    // In-page anchor built from a sanitized id; not a data URL, so it skips safeHref.
    var a = el("a", null, label);
    a.setAttribute("href", "#" + anchor);
    li.appendChild(a);
    toc.appendChild(li);
  }

  SECTION_MAP.concat(extra).forEach(function (slot) {
    var s = hasOwn.call(byId, slot.id) ? byId[slot.id] : null;
    if (!s && !slot.required) return;
    // seriesPeriod: series values name their period in place (UI round 8, tech KPI and slope).
    var ctx = { refs: [], role: "doc", seriesPeriod: true, section: slot.id };
    // A known section takes its label in the page's language, never the data's heading (decision D9).
    var heading = slot.label && (isVi || !(s && s.heading)) ? t(slot.label) : (s && s.heading ? str(s.heading) : slot.id);
    var anchor = "sec-" + slot.id.replace(/[^A-Za-z0-9_-]/g, "-");

    var sec = el("section", "doc-section");
    sec.setAttribute("id", anchor);
    sec.appendChild(el("h2", null, heading));

    var content = s ? s.content : null;
    var blocks = typeof content === "string" ? (content ? [{ type: "text", text: content }] : []) : arr(content);
    var gaps = gapsFor("section", slot.id);
    if (!blocks.length || gaps.length) {
      var gbox = el("div", "section-gaps");
      if (!blocks.length && !gaps.length) gbox.appendChild(gapBadge());
      gaps.forEach(function (g) { gbox.appendChild(gapBadge(str(g.field))); });
      sec.appendChild(gbox);
    }
    sec.appendChild(renderBlocks(blocks, ctx));
    var diagram = s ? diagramSlot(s.diagram, ctx) : null;
    if (diagram) sec.appendChild(diagram);

    var meta = el("div", "section-meta");
    var fw = s ? frameworksLine(s.frameworks, ctx) : null;
    if (fw) meta.appendChild(fw);
    var src = sourcesLine(ctx);
    if (src) meta.appendChild(src);
    var based = s ? basedOn(s.source_fields) : null;
    if (based) meta.appendChild(based);
    if (meta.childNodes.length) sec.appendChild(meta);
    box.appendChild(sec);
    addToc(heading, anchor);
  });

  addToc(t("snapshot"), "sec-snapshot");

  var figSec = document.getElementById("sec-figures");
  figSec.appendChild(el("h2", null, t("figuresTable")));
  if (FIG_ORDER.length) figSec.appendChild(figureTable(FIG_ORDER));
  else figSec.appendChild(gapBadge());
  addToc(t("figuresTable"), "sec-figures");

  var gapSec = document.getElementById("gaps");
  var gl = gapsList();
  var gh = gl.querySelector("h3");
  gapSec.appendChild(el("h2", null, gh ? gh.textContent : t("gapsTitle")));
  if (gh) gl.removeChild(gh);
  gapSec.appendChild(gl);
  addToc(t("gapsTitle"), "gaps");

  // Handover (FR-017): the file name as code and where it sits, with no relative link (mock tech-prd v4 A).
  var snap = document.getElementById("snapshot-link");
  var parts = t("snapshotNote").split("{file}");
  snap.appendChild(document.createTextNode(parts[0]));
  if (parts.length > 1) {
    snap.appendChild(el("code", null, "spec.md"));
    snap.appendChild(document.createTextNode(parts[1]));
  }

  // Narrow screens show each table row as a labelled record.
  labelTableCells(document.body);
  // Radar and slope tables say a source or period every row shares once, in the note below (UI round 5), when
  // the note shows that same value (code review round 10 N3).
  Array.prototype.forEach.call(document.querySelectorAll(".vb-radar-doc, .vb-slope-doc"), markSharedProvenance);

  // Mark the section in view in the nav.
  if (typeof IntersectionObserver !== "undefined") {
    var links = Array.prototype.slice.call(toc.querySelectorAll("a"));
    var current = null;
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var id = entry.target.getAttribute("id");
        if (id === current) return;
        current = id;
        links.forEach(function (a) {
          if (a.getAttribute("href") === "#" + id) a.setAttribute("aria-current", "true");
          else a.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-10% 0px -75% 0px" });
    Array.prototype.slice.call(document.querySelectorAll(".doc-section[id]")).forEach(function (sec) { observer.observe(sec); });
  }
