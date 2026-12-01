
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

  var ideaTitle = resolveTokens(idea.title);
  document.getElementById("idea-title").textContent = ideaTitle;
  if (idea.title) document.title = "vibebiz · " + ideaTitle;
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
    var heading = s && s.heading ? resolveTokens(s.heading, ctx) : (slot.label ? t(slot.label) : slot.id);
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
      gaps.forEach(function (g) { gbox.appendChild(gapBadge(str(g.field), ctx)); });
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
})();
