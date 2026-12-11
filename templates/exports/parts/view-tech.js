  // vibebiz part: view-tech

  function figureTable(ids) {
    var wrap = el("div", "table-wrap");
    var tbl = el("table", "figures-table");
    var head = el("tr");
    // A figure with a short name shows it in place of the bare code; the code stays under it (spec 009 US7).
    var named = ids.some(function (id) { return hasOwn.call(FIG, id) && str(FIG[id].name).trim(); });
    [t(named ? "colName" : "colId"), t("colValue"), t("source"), t("period"), t("colKind")].forEach(function (c) { head.appendChild(el("th", null, c)); });
    var thead = el("thead");
    thead.appendChild(head);
    tbl.appendChild(thead);
    // Consecutive figures with the same source form one tbody; on a phone the group is one card whose shared
    // provenance is said once, in its first line, above the figures it covers (UI round 6, moved up in UI round
    // 9), while each ID, value and badge stays. A period or kind that differs inside the group stays on each row
    // (UI round 8).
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
        var f = hasOwn.call(FIG, id) ? FIG[id] : null;
        var tr = el("tr");
        if (f && str(f.name).trim()) {
          var nc = el("td", "fig-name", str(f.name));
          nc.appendChild(el("span", "item-id fig-code", id));
          tr.appendChild(nc);
        } else tr.appendChild(el("td", "item-id", id));
        if (!f) {
          var miss = el("td", "missing", t("missingFigure", { id: id }));
          miss.setAttribute("colspan", "4");
          tr.appendChild(miss);
          tbody.appendChild(tr);
          return;
        }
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

  function renderBlocks(blocks, ctx) {
    var frag = document.createDocumentFragment();
    validBlocks(blocks).forEach(function (b) {
      var node = renderBlock(b, ctx);
      if (node) frag.appendChild(node);
    });
    return frag;
  }

  function basedOn(fields) {
    var list = arr(fields).map(str).filter(Boolean);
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
    gapGroups().forEach(function (grp) {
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
    var ctx = { refs: [], role: "doc", seriesPeriod: true };
    var heading = s && s.heading ? str(s.heading) : (slot.label ? t(slot.label) : slot.id);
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

  var snap = document.getElementById("snapshot-link");
  snap.appendChild(link("spec.md", "spec.md"));
  snap.appendChild(el("span", "muted", ". " + t("snapshotNote")));
  addToc(t("snapshot"), "sec-snapshot");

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
