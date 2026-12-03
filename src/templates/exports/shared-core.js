(function () {
  "use strict";

  // ---- Shared renderer (identical in board-deck.html and tech-prd.html) ----

  // Labels. Vietnamese is the default and matches the static text in the page.
  // When the idea's language is not Vietnamese, the renderer starts from the
  // built-in English labels and overrides any key that data.json supplies in an
  // optional top-level "labels" object ({ "<key>": "<text>" }, same keys as
  // below), then rewrites every static element marked data-label="<key>".
  // For Vietnamese ideas "labels" is ignored, so the static text never drifts.
  var LABELS = {
    vi: {
      readError: "Không đọc được dữ liệu của tài liệu này. Gõ /vibebiz:package để vibebiz đóng gói lại.",
      version: "Phiên bản {date}",
      draft: "Bản nháp: một số mục chưa làm rõ và được đánh dấu ngay tại chỗ.",
      draftShort: "Bản nháp",
      estimatePending: "Các con số ước tính chưa qua đội kỹ thuật xem lại.",
      estimateDone: "Các con số ước tính đã qua đội kỹ thuật xem lại.",
      gap: "Chưa làm rõ",
      gapField: "Chưa làm rõ: {field}",
      notTechReviewed: "Chưa qua đội kỹ thuật",
      measured: "Số đo thực tế",
      assumed: "Giả định",
      kindMeasured: "đo thực tế",
      kindAssumed: "giả định",
      source: "Nguồn",
      period: "Kỳ",
      periodLower: "kỳ",
      noSource: "chưa ghi nguồn",
      noPeriod: "chưa ghi kỳ",
      noLabel: "chưa ghi đo thực tế hay giả định",
      missingFigure: "thiếu số liệu {id}",
      figures: "Số liệu dùng ở đây",
      condAnd: "và",
      figuresTable: "Bảng số liệu",
      colId: "Mã",
      colValue: "Giá trị",
      colKind: "Loại",
      colText: "Nội dung",
      chartNoSource: "Biểu đồ này chưa ghi nguồn.",
      noDiagram: "Không có sơ đồ. Nội dung được trình bày dạng bảng.",
      frameworks: "Khung phân tích đã dùng",
      basedOn: "Dựa trên",
      notes: "Ghi chú",
      chosen: "Phương án chọn",
      noMeasure: "Không có số đo",
      given: "Cho trước",
      when: "Khi",
      then: "Thì",
      blocking: "Câu hỏi chặn tiến độ",
      nonBlocking: "Câu hỏi không chặn tiến độ",
      owner: "Người trả lời",
      noneBlocking: "Không có.",
      links: "Liên kết",
      link_board_artifact: "Bản trình bày cho ban lãnh đạo (Artifact)",
      link_tech_artifact: "Tài liệu cho đội kỹ thuật (Artifact)",
      link_slides: "Bản trình bày trên Google Slides",
      link_docs: "Tài liệu trên Google Docs",
      gapsTitle: "Các mục chưa làm rõ",
      noGaps: "Không còn mục nào chưa làm rõ.",
      page: "Trang {n}",
      slideOf: "{n}/{total}",
      appendix: "Phụ lục",
      slide1: "Quyết định cần duyệt",
      slide2: "Vấn đề và chi phí hiện nay",
      slide3: "Kết quả mong đợi",
      slide4: "Các phương án đã cân nhắc",
      slide5: "Giải pháp đề xuất",
      slide6: "Phạm vi bản đầu tiên",
      slide7: "Chi phí, nguồn lực và lợi ích",
      slide8: "Rủi ro và điều kiện dừng",
      slide9: "Lộ trình thí điểm",
      slideAppendix: "Giả định và câu hỏi mở",
      traceTitle: "Nguồn của từng trang",
      traceHeadline: "Mọi trang và mọi con số đều truy được về hồ sơ ý tưởng",
      traceSlide: "Trang",
      deckTitle: "Trình ban lãnh đạo",
      prdTitle: "Tài liệu yêu cầu cho đội kỹ thuật",
      contents: "Mục lục",
      snapshot: "Bản yêu cầu dùng được với Spec Kit",
      snapshotNote: "Tệp spec.md nằm cùng thư mục với tài liệu này.",
      sec_business_context: "Bối cảnh kinh doanh",
      sec_user_stories: "Câu chuyện người dùng",
      sec_requirements: "Yêu cầu",
      sec_key_entities: "Dữ liệu chính",
      sec_success_criteria: "Tiêu chí thành công",
      sec_ai_fit: "Mức phù hợp của AI",
      sec_non_functional: "Yêu cầu vận hành",
      sec_glossary: "Thuật ngữ",
      sec_open_questions: "Câu hỏi mở",
      sec_assumptions: "Giả định",
      million: "triệu",
      billion: "tỷ",
      kindEstimate: "ước tính",
      estimatesPending: "{n} ước tính chưa qua đội kỹ thuật",
      frameworksShort: "Khung",
      target: "Mục tiêu",
      aboveTarget: "Vượt {label}",
      belowTarget: "Chưa tới {label}",
      threshold: "Ngưỡng",
      pctPoints: "điểm %",
      truncated: "Chỉ hiện {n} mục đầu; phần còn lại nằm trong tệp dữ liệu.",
      invalidRange: "Khoảng không hợp lệ: mức thấp lớn hơn mức cao",
      ratioOf: "{n} trên {total}",
      optName: "Phương án",
      optPros: "Được",
      optCons: "Mất",
      assumptionsTitle: "Giả định cần kiểm chứng",
      openQuestions: "Câu hỏi còn mở",
      blockingShort: "Chặn tiến độ",
      colGroup: "Nhóm",
      colWork: "Việc",
      colWhen: "Thời gian",
      hmStrong: "Mạnh",
      hmMedium: "Vừa",
      hmLow: "Yếu",
      hmRisk: "Rủi ro",
      traceHeadlineCount: "{n} con số, mỗi số truy được về một nguồn",
      traceCorner: "Nguồn \\ Trang",
      appendixShort: "PL",
      traceNote: "Bảng số liệu đầy đủ nằm trong tài liệu cho đội kỹ thuật.",
      footer: "Tài liệu do vibebiz dựng từ hồ sơ ý tưởng. Mọi số liệu lấy từ một bảng số liệu chung."
    },
    en: {
      readError: "This document's data could not be read. Type /vibebiz:package to package it again.",
      version: "Version {date}",
      draft: "Draft: some items are not yet clarified and are marked where they belong.",
      draftShort: "Draft",
      estimatePending: "Estimates have not been reviewed by the tech team.",
      estimateDone: "Estimates have been reviewed by the tech team.",
      gap: "Not yet clarified",
      gapField: "Not yet clarified: {field}",
      notTechReviewed: "Not tech-reviewed",
      measured: "Measured",
      assumed: "Assumed",
      kindMeasured: "measured",
      kindAssumed: "assumed",
      source: "Source",
      period: "Period",
      periodLower: "period",
      noSource: "no source recorded",
      noPeriod: "no period recorded",
      noLabel: "not marked measured or assumed",
      missingFigure: "missing figure {id}",
      figures: "Figures used here",
      condAnd: "and",
      figuresTable: "Figures table",
      colId: "ID",
      colValue: "Value",
      colKind: "Type",
      colText: "Text",
      chartNoSource: "This chart has no source recorded.",
      noDiagram: "No diagram. The content is shown as a table.",
      frameworks: "Frameworks applied",
      basedOn: "Based on",
      notes: "Notes",
      chosen: "Chosen",
      noMeasure: "No measure",
      given: "Given",
      when: "When",
      then: "Then",
      blocking: "Blocking questions",
      nonBlocking: "Non-blocking questions",
      owner: "Owner",
      noneBlocking: "None.",
      links: "Links",
      link_board_artifact: "Board deck (Artifact)",
      link_tech_artifact: "Tech document (Artifact)",
      link_slides: "Google Slides deck",
      link_docs: "Google Docs document",
      gapsTitle: "Items not yet clarified",
      noGaps: "Nothing is left unclarified.",
      page: "Slide {n}",
      slideOf: "{n}/{total}",
      appendix: "Appendix",
      slide1: "Decision requested",
      slide2: "The problem and what it costs today",
      slide3: "Expected outcome",
      slide4: "Alternatives considered",
      slide5: "Proposed solution",
      slide6: "First-release scope",
      slide7: "Cost, resources and return",
      slide8: "Risks and kill criteria",
      slide9: "Pilot roadmap",
      slideAppendix: "Assumptions and open questions",
      traceTitle: "Where each slide comes from",
      traceHeadline: "Every slide and every figure traces back to the idea folder",
      traceSlide: "Slide",
      deckTitle: "Board presentation",
      prdTitle: "Requirements for the tech team",
      contents: "Contents",
      snapshot: "Spec Kit-compatible requirement file",
      snapshotNote: "The file spec.md sits in the same folder as this document.",
      sec_business_context: "Business context",
      sec_user_stories: "User stories",
      sec_requirements: "Requirements",
      sec_key_entities: "Key entities",
      sec_success_criteria: "Success criteria",
      sec_ai_fit: "AI fit",
      sec_non_functional: "Non-functional needs",
      sec_glossary: "Glossary",
      sec_open_questions: "Open questions",
      sec_assumptions: "Assumptions",
      million: "million",
      billion: "billion",
      kindEstimate: "estimate",
      estimatesPending: "{n} estimates not tech-reviewed",
      frameworksShort: "Frameworks",
      target: "Target",
      aboveTarget: "Above {label}",
      belowTarget: "Below {label}",
      threshold: "Threshold",
      pctPoints: "pp",
      truncated: "Only the first {n} items are shown; the rest are in the data file.",
      invalidRange: "Invalid range: the low figure is above the high one",
      ratioOf: "{n} of {total}",
      optName: "Option",
      optPros: "Gains",
      optCons: "Costs",
      assumptionsTitle: "Assumptions to test",
      openQuestions: "Open questions",
      blockingShort: "Blocking",
      colGroup: "Group",
      colWork: "Work",
      colWhen: "When",
      hmStrong: "Strong",
      hmMedium: "Medium",
      hmLow: "Low",
      hmRisk: "Risk",
      traceHeadlineCount: "{n} figures, each traced to a source",
      traceCorner: "Source \\ Slide",
      appendixShort: "App.",
      traceNote: "The full figures table is in the tech document.",
      footer: "Built by vibebiz from the idea folder. Every figure comes from one shared figures table."
    }
  };

  var SVG_NS = "http://www.w3.org/2000/svg";
  var hasOwn = Object.prototype.hasOwnProperty;

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  function svgEl(tag, attrs) {
    var node = document.createElementNS(SVG_NS, tag);
    for (var k in attrs) if (hasOwn.call(attrs, k)) node.setAttribute(k, String(attrs[k]));
    return node;
  }

  // The ramp step (1 lightest to 5 darkest) of series i of n, spaced as far apart as n allows; 0 is the
  // accent itself, for a lone series.
  function seriesTone(i, n) {
    var steps = [[0], [0], [1, 5], [1, 3, 5], [1, 2, 4, 5]][n] || [1, 2, 3, 4, 5];
    return steps[i % steps.length];
  }

  // Wrap Vietnamese/English SVG labels to at most 2 lines with clean ellipsis fallback.
  function svgWrapText(parent, text, x, y, maxChars, lineHeight, attrs) {
    var s = str(text).trim();
    var max = maxChars || 18;
    var lh = lineHeight || 14;
    var words = s ? s.split(/\s+/) : [];
    // A number and the word after it ("30 phút") wrap as one unit (UI round 9).
    words = words.reduce(function (acc, w) {
      var prev = acc[acc.length - 1];
      if (prev !== undefined && /^[(\[]?[+\-\u2212]?\d[\d.,]*%?$/.test(prev) && !/^\d/.test(w)) acc[acc.length - 1] = prev + " " + w;
      else acc.push(w);
      return acc;
    }, []);
    var lines = [];
    var cur = "";
    for (var i = 0; i < words.length; i++) {
      var w = words[i];
      var next = cur ? cur + " " + w : w;
      if (next.length <= max || !cur) {
        cur = next;
      } else {
        // A first word longer than the line is cut too, not only the last line (code review R11-1, S11-1).
        lines.push(cur.length > max ? cur.slice(0, Math.max(1, max - 1)) + "…" : cur);
        cur = w;
        if (lines.length === 1) {
          var rest = words.slice(i).join(" ");
          lines.push(rest.length > max ? rest.slice(0, Math.max(1, max - 1)) + "…" : rest);
          cur = "";
          break;
        }
      }
    }
    if (cur) lines.push(cur.length > max ? cur.slice(0, Math.max(1, max - 1)) + "…" : cur);
    if (!lines.length) lines = [""];
    var baseAttrs = { x: x, y: y };
    if (isObj(attrs)) for (var k in attrs) if (hasOwn.call(attrs, k)) baseAttrs[k] = attrs[k];
    var node = svgEl("text", baseAttrs);
    if (lines.length === 1) {
      node.textContent = lines[0];
    } else {
      lines.forEach(function (ln, idx) {
        var ts = svgEl("tspan", { x: x, dy: idx === 0 ? 0 : lh });
        ts.textContent = ln;
        node.appendChild(ts);
      });
    }
    if (parent) parent.appendChild(node);
    return node;
  }

  // The readable fallback for an unknown block type, form or kind (FR-014): the
  // block's text fields, its figures (value and estimate badge) and its gap
  // markers, then every list or object inside it as a nested list.
  var FB_TEXT = ["label", "text", "name", "title", "category", "summary", "symptom", "problem", "change", "root",
    "supplier", "input", "process", "output", "customer", "note", "condition", "kill_rule"];
  var FB_REF = /^(?:ref|figure_id|ref_high|[a-z]+(?:_[a-z]+)*_ref)$/;
  var FB_REF_LISTS = { refs: 1, figure_ids: 1, band_refs: 1 };

  function fbParts(o, ctx, parent, isBlock) {
    var any = false;
    var sep = function () { if (any) parent.appendChild(document.createTextNode(" · ")); any = true; };
    FB_TEXT.forEach(function (k) {
      if (isBlock && k === "title") return;
      if (str(o[k])) { sep(); parent.appendChild(richText(str(o[k]), ctx)); }
    });
    for (var k in o) {
      if (!hasOwn.call(o, k)) continue;
      var ids = FB_REF.test(k) && str(o[k]) ? [str(o[k])] : (hasOwn.call(FB_REF_LISTS, k) ? arr(o[k]).map(str) : []);
      ids.forEach(function (id) { if (id) { sep(); parent.appendChild(inlineFigure(id, ctx)); } });
    }
    if (o.gap) {
      var field = typeof o.gap === "string" ? o.gap : "";
      if (field && ctx.shownGaps && ctx.shownGaps.indexOf(field) < 0) ctx.shownGaps.push(field);
      sep();
      parent.appendChild(gapBadge(field));
    }
    return any;
  }

  function fbLists(o, ctx, depth) {
    if (depth > 3) return null;
    var ul = null;
    for (var k in o) {
      if (!hasOwn.call(o, k) || hasOwn.call(FB_REF_LISTS, k)) continue;
      var entries = Array.isArray(o[k]) ? o[k] : (isObj(o[k]) ? [o[k]] : []);
      entries.forEach(function (it) {
        if (!ul) ul = el("ul", "list");
        var li = el("li");
        if (typeof it === "string" || typeof it === "number") {
          if (str(it)) li.appendChild(richText(str(it), ctx)); else li.appendChild(gapBadge());
        } else if (!isObj(it) || !fbParts(it, ctx, li, false)) {
          li.appendChild(gapBadge());
        }
        var sub = isObj(it) ? fbLists(it, ctx, depth + 1) : null;
        if (sub) li.appendChild(sub);
        ul.appendChild(li);
      });
    }
    return ul;
  }

  function fallbackBlock(b, ctx) {
    var box = el("div", "vb-fallback");
    if (!isObj(b)) { box.appendChild(gapBadge()); return box; }
    var title = blockTitle(b);
    if (title) box.appendChild(title);
    var p = el("p", "text");
    var any = fbParts(b, ctx, p, true);
    if (any) box.appendChild(p);
    var lists = fbLists(b, ctx, 1);
    if (lists) box.appendChild(lists);
    if (!any && !lists) box.appendChild(gapBadge(str(b.type || "")));
    return box;
  }

  // Smallest and largest of a list of numbers, without spreading the list into arguments.
  function minOf(list) { var m = Infinity; for (var i = 0; i < list.length; i++) if (list[i] < m) m = list[i]; return m; }
  function maxOf(list) { var m = -Infinity; for (var i = 0; i < list.length; i++) if (list[i] > m) m = list[i]; return m; }

  function arr(value) { return Array.isArray(value) ? value : []; }
  function str(value) { return typeof value === "string" ? value : (typeof value === "number" ? String(value) : ""); }
  function isObj(value) { return !!value && typeof value === "object" && !Array.isArray(value); }

  // Only relative workspace paths and https links are rendered as links.
  function safeHref(href) {
    if (typeof href !== "string" || href === "") return null;
    // Reject whitespace and control characters, which browsers strip before reading the scheme.
    if (/[\u0000- \u007f\\]/.test(href)) return null;
    if (/^https:\/\/[^\/]/i.test(href)) return href;
    // Otherwise only a relative workspace path: no scheme, not protocol-relative, not absolute.
    if (/^[A-Za-z0-9._-][A-Za-z0-9._\/-]*$/.test(href) && !/^[a-z][a-z0-9+.-]*:/i.test(href)) return href;
    return null;
  }

  function link(label, href) {
    var safe = safeHref(href);
    if (!safe) return el("span", null, label);
    var a = el("a", null, label);
    a.setAttribute("href", safe);
    if (/^https:/i.test(safe)) { a.setAttribute("target", "_blank"); a.setAttribute("rel", "noopener noreferrer"); }
    return a;
  }

  function formatDate(iso) {
    var m = /^(\d{4})-(\d{2})-(\d{2})(-\d+)?$/.exec(iso || "");
    return m ? m[3] + "/" + m[2] + "/" + m[1] + (m[4] || "") : (iso || "");
  }

  // ---- Data ----
  var data = null;
  var readError = false;
  try {
    data = JSON.parse(document.getElementById("vibebiz-data").textContent);
  } catch (e) {
    readError = true;
  }
  if (!isObj(data)) { data = {}; readError = true; }

  var idea = isObj(data.idea) ? data.idea : {};
  var lang = /^[A-Za-z]{2,3}(-[A-Za-z0-9]{1,8})*$/.test(str(idea.language)) ? idea.language : "vi";
  var isVi = lang.toLowerCase() === "vi" || lang.toLowerCase().indexOf("vi-") === 0;
  var L = {};
  (function () {
    var base = isVi ? LABELS.vi : LABELS.en;
    var k;
    for (k in base) if (hasOwn.call(base, k)) L[k] = base[k];
    if (!isVi && isObj(data.labels)) {
      for (k in data.labels) {
        if (hasOwn.call(data.labels, k) && hasOwn.call(base, k) && typeof data.labels[k] === "string") L[k] = data.labels[k];
      }
    }
  })();
  document.documentElement.setAttribute("lang", lang);
  if (!isVi) {
    Array.prototype.slice.call(document.querySelectorAll("[data-label]")).forEach(function (node) {
      var key = node.getAttribute("data-label");
      if (hasOwn.call(L, key)) node.textContent = L[key];
    });
  }

  function t(key, vars) {
    var s = hasOwn.call(L, key) ? L[key] : key;
    return s.replace(/\{(\w+)\}/g, function (m, k) {
      return vars && vars[k] !== undefined && vars[k] !== null ? String(vars[k]) : m;
    });
  }

  // ---- Theme: brand tokens from data.json "theme" (see the token comment) ----
  // Accepts only #hex colours and plain font names. Derives a missing
  // accent_soft and accent_2 from accent, then moves each brand text colour
  // darker (light) or lighter (dark) until it reaches WCAG AA (4.5:1) on the
  // surface, the tint and the accent soft (spec 007, contracts/theme.md).
  var THEME_COLORS = ["accent", "accent_soft", "accent_2", "ink", "quiet", "canvas", "surface", "rule", "mark"];
  var THEME_BASE = {
    light: { surface: "#ffffff", tint: "#f7f7fb", onDark: "#0a090f" },
    dark: { surface: "#15141a", tint: "#1f1e24", onDark: "#0a090f" }
  };
  // Default text tokens of shared.css per mode: a profile background is kept
  // only when these stay readable on it, so a readable foreground always exists.
  var THEME_TEXT = {
    light: { body: ["#0b0b17", "#3d3d55", "#5b5b79"], status: ["#835d16", "#8b1e3b", "#a92c4b"] },
    dark: { body: ["#f7f7fb", "#dcdce8", "#bcbcd0"], status: ["#f0c57c", "#fda3b4", "#f17a90"] }
  };
  // The view's default accent soft, which a partial profile keeps (shared.css).
  var THEME_SOFT = {
    board: { light: "#f0e1fd", dark: "#2a1e3a" },
    tech: { light: "#d9f6ee", dark: "#263537" }
  };
  var FONT_STACK = 'system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif';
  var HEX_RE = /^#(?:[0-9A-Fa-f]{3,4}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})$/;
  function hexRgb(h) {
    h = h.slice(1);
    if (h.length < 6) h = h.charAt(0) + h.charAt(0) + h.charAt(1) + h.charAt(1) + h.charAt(2) + h.charAt(2);
    return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)];
  }
  function rgbHex(c) {
    return "#" + c.map(function (v) {
      var x = Math.max(0, Math.min(255, Math.round(v))).toString(16);
      return x.length < 2 ? "0" + x : x;
    }).join("");
  }
  function lum(h) {
    var c = hexRgb(h).map(function (v) {
      v = v / 255;
      return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
  }
  function ratio(a, b) {
    var x = lum(a), y = lum(b);
    return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
  }
  function toHsl(h) {
    var c = hexRgb(h).map(function (v) { return v / 255; });
    var max = Math.max(c[0], c[1], c[2]), min = Math.min(c[0], c[1], c[2]);
    var l = (max + min) / 2, d = max - min, hue = 0, sat = 0;
    if (d) {
      sat = d / (1 - Math.abs(2 * l - 1));
      if (max === c[0]) hue = ((c[1] - c[2]) / d) % 6;
      else if (max === c[1]) hue = (c[2] - c[0]) / d + 2;
      else hue = (c[0] - c[1]) / d + 4;
      hue = hue * 60;
      if (hue < 0) hue += 360;
    }
    return [hue, Math.min(1, sat), l];
  }
  function fromHsl(hue, sat, l) {
    l = Math.max(0, Math.min(1, l));
    var k = (1 - Math.abs(2 * l - 1)) * sat, x = k * (1 - Math.abs((hue / 60) % 2 - 1)), m = l - k / 2, c;
    if (hue < 60) c = [k, x, 0];
    else if (hue < 120) c = [x, k, 0];
    else if (hue < 180) c = [0, k, x];
    else if (hue < 240) c = [0, x, k];
    else if (hue < 300) c = [x, 0, k];
    else c = [k, 0, x];
    return rgbHex(c.map(function (v) { return (v + m) * 255; }));
  }
  function mixHex(a, b, t) {
    var x = hexRgb(a), y = hexRgb(b);
    return rgbHex([0, 1, 2].map(function (i) { return x[i] + (y[i] - x[i]) * t; }));
  }
  // Move `fg` darker (light mode) or lighter (dark mode) until it reaches AA on every background.
  function readable(fg, bgs, mode) {
    var hsl = toHsl(fg), step = mode === "dark" ? 0.02 : -0.02, c = fg;
    function ok(v) { return bgs.every(function (b) { return ratio(v, b) >= 4.5; }); }
    for (var i = 0; i < 50 && !ok(c); i++) c = fromHsl(hsl[0], hsl[1], hsl[2] + step * (i + 1));
    return ok(c) ? c : (mode === "dark" ? "#ffffff" : "#000000");
  }
  // Five tones of a brand accent, lightest first: its hue and saturation at the contrast the default
  // ramp in shared.css has on its surface, each with the label colour that reaches AA on it.
  var TONE_STEPS = { light: [3.5, 4.9, 7, 9.5, 15.5], dark: [12.2, 8.9, 7, 5.3, 3.7] };
  function seriesTones(accent, surface, mode) {
    var hsl = toHsl(accent), out = {};
    TONE_STEPS[mode].forEach(function (want, i) {
      var near = mode === "dark" ? 0 : 1, far = 1 - near, l, c;
      for (var n = 0; n < 24; n++) {
        l = (near + far) / 2;
        if (ratio(fromHsl(hsl[0], hsl[1], l), surface) >= want) far = l; else near = l;
      }
      c = fromHsl(hsl[0], hsl[1], far);
      out["tone_" + (i + 1)] = c;
      var on = ratio("#ffffff", c) >= ratio("#0a090f", c) ? "#ffffff" : "#0a090f";
      // On a mid tone both can miss AA by a little; pure black reaches it wherever white does not.
      out["on_tone_" + (i + 1)] = ratio(on, c) >= 4.5 ? on : "#000000";
    });
    return out;
  }
  function themeMode(set, mode, view) {
    var base = THEME_BASE[mode], text = THEME_TEXT[mode], out = {};
    THEME_COLORS.forEach(function (key) {
      var v = set[key];
      if (typeof v === "string" && HEX_RE.test(v)) out[key] = rgbHex(hexRgb(v));
    });
    function holds(bg, fgs) { return fgs.every(function (f) { return ratio(f, bg) >= 4.5; }); }
    // Drop a background the mode's default text cannot be read on (a dark surface in light mode).
    if (out.surface && !holds(out.surface, text.body.concat(text.status))) delete out.surface;
    if (out.canvas && !holds(out.canvas, text.body)) delete out.canvas;
    if (out.accent_soft && !holds(out.accent_soft, text.body)) delete out.accent_soft;
    var surface = out.surface || base.surface, tint = base.tint;
    if (out.accent && !out.accent_soft) {
      var hsl = toHsl(out.accent);
      out.accent_soft = fromHsl(hsl[0], Math.min(hsl[1], 0.55), mode === "dark" ? 0.17 : 0.94);
    }
    var soft = out.accent_soft || (THEME_SOFT[view] || THEME_SOFT.board)[mode];
    var bgs = [surface, tint, soft].concat(out.canvas ? [out.canvas] : []);
    ["accent", "ink", "quiet"].forEach(function (key) {
      if (out[key]) out[key] = readable(out[key], bgs, mode);
    });
    if (out.accent && !out.accent_2) {
      // The second shade sits a clear step away from the readable accent.
      var ah = toHsl(out.accent);
      if (mode === "dark") out.accent_2 = ratio(out.accent, surface) >= 9 ? mixHex(out.accent, surface, 0.35) : mixHex(out.accent, "#ffffff", 0.45);
      else out.accent_2 = ah[2] > 0.18 ? fromHsl(ah[0], ah[1], ah[2] * 0.62) : fromHsl(ah[0], ah[1], ah[2] + 0.3);
    }
    if (out.accent_2) out.accent_2 = readable(out.accent_2, bgs, mode);
    if (out.accent) {
      // Text on the accent shades: white or the dark canvas, whichever reaches AA on both.
      var on = ["#ffffff", base.onDark], pick = null;
      for (var n = 0; n < 60 && !pick; n++) {
        for (var j = 0; j < on.length && !pick; j++) {
          // Also the accent at 85% on the surface (the second funnel stage).
          if (ratio(on[j], out.accent) >= 4.5 && ratio(on[j], out.accent_2) >= 4.5 &&
              ratio(on[j], mixHex(out.accent, surface, 0.15)) >= 4.5) pick = on[j];
        }
        if (!pick) {
          // Neither reaches AA: push both shades one step further from the surface.
          var a = toHsl(out.accent), b = toHsl(out.accent_2), st = mode === "dark" ? 0.02 : -0.02;
          out.accent = fromHsl(a[0], a[1], a[2] + st);
          out.accent_2 = fromHsl(b[0], b[1], b[2] + st);
        }
      }
      if (!pick) return {};
      out.on_accent = pick;
      var tones = seriesTones(out.accent, surface, mode);
      Object.keys(tones).forEach(function (k) { out[k] = tones[k]; });
    }
    // Final check on the values as applied: any pair below AA drops the whole mode to the default.
    var fgs = ["accent", "accent_2", "ink", "quiet"].filter(function (k) { return out[k]; });
    var bad = bgs.some(function (bg) { return !holds(bg, fgs.map(function (k) { return out[k]; })); });
    return bad ? {} : out;
  }
  (function applyTheme(theme) {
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
        // A family list of plain names; the system stack follows for a viewer without the font.
        // Commas separate families only outside quotes; a quoted name may hold one.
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
  })(data.theme);

  var estimatePending = idea.estimate_status !== "tech-reviewed";

  var FIG = {};
  var FIG_ORDER = [];
  arr(data.numbers).forEach(function (f) {
    if (isObj(f) && typeof f.id === "string" && !hasOwn.call(FIG, f.id)) { FIG[f.id] = f; FIG_ORDER.push(f.id); }
  });

  var DIAG = {};
  arr(data.diagrams).forEach(function (d) {
    if (isObj(d) && typeof d.id === "string") DIAG[d.id] = d;
  });

  // gaps[]: strings (the field) or { field, slide, section }.
  var GAPS = arr(data.gaps).map(function (g) {
    return typeof g === "string" ? { field: g } : (isObj(g) ? g : null);
  }).filter(Boolean);

  function gapsFor(key, value) {
    return GAPS.filter(function (g) { return g[key] !== undefined && String(g[key]) === String(value); });
  }

  // ---- Icons: 24x24 stroke paths ----
  var ICONS = {
    target: "M3 12a9 9 0 1 0 18 0a9 9 0 1 0-18 0M7 12a5 5 0 1 0 10 0a5 5 0 1 0-10 0M11 12a1 1 0 1 0 2 0a1 1 0 1 0-2 0",
    coin: "M4 7c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3zM4 7v5c0 1.7 3.6 3 8 3s8-1.3 8-3V7M4 12v5c0 1.7 3.6 3 8 3s8-1.3 8-3v-5",
    clock: "M3 12a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3.5 2",
    store: "M3.5 9 5 4h14l1.5 5M3.5 9h17M3.5 9c0 1.7 1.3 3 2.8 3s2.9-1.3 2.9-3c0 1.7 1.3 3 2.8 3s2.8-1.3 2.8-3c0 1.7 1.3 3 2.9 3s2.8-1.3 2.8-3M5 12v8h14v-8M10 20v-5h4v5",
    people: "M9 11a3.5 3.5 0 1 0 0-7a3.5 3.5 0 1 0 0 7M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6M16 4.3a3.5 3.5 0 0 1 0 6.4M18 14.4c2 .8 3.5 2.8 3.5 5.6",
    chat: "M4 5h16v11H10l-5 4v-4H4z",
    alert: "M12 3.5 21.5 20h-19zM12 10v4.5M12 17.2v.1",
    stop: "M8.3 3h7.4L21 8.3v7.4L15.7 21H8.3L3 15.7V8.3zM9.5 9.5l5 5M14.5 9.5l-5 5",
    check: "M5 12.5 9.5 17 19 7.5",
    plus: "M12 6v12M6 12h12",
    minus: "M6 12h12",
    flag: "M5.5 21V4M5.5 4H17l-2.2 4 2.2 4H5.5",
    calendar: "M4 6h16v14H4zM4 10.5h16M8.5 3.5v4M15.5 3.5v4",
    chart: "M4 4v16h16M8 16v-4M12 16V8M16 16v-6",
    bulb: "M9.5 18h5M10.5 21h3M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.2h5c0-.9.4-1.6 1.1-2.2A6 6 0 0 0 12 3z",
    box: "M3.5 7.5 12 3.5l8.5 4-8.5 4zM3.5 7.5v9l8.5 4 8.5-4v-9M12 11.5v9",
    question: "M3 12a9 9 0 1 0 18 0a9 9 0 1 0-18 0M9.5 9.2a2.6 2.6 0 1 1 3.7 2.4c-.7.3-1.2 1-1.2 1.8v.4M12 17.2v.1",
    arrow: "M4 12h15M14 7l5 5-5 5",
    dot: "M10 12a2 2 0 1 0 4 0a2 2 0 1 0-4 0",
    trend: "M4 17l6-6 4 4 6-7M15 8h5v5",
    bag: "M5 8h14l-1 13H6zM9 8V6a3 3 0 0 1 6 0v2",
    bagcheck: "M5 8h14l-1 13H6zM9 8V6a3 3 0 0 1 6 0v2M9 13.5l2.5 2.5L16 11.5",
    peoplecheck: "M9 11a3.5 3.5 0 1 0 0-7a3.5 3.5 0 1 0 0 7M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6M16 11l2 2 4-4",
    tag: "M20 12l-8 8-9-9V3h8zM7.5 6a1.5 1.5 0 1 0 0 3a1.5 1.5 0 1 0 0-3",
    list: "M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01",
    gift: "M3 10h18v11H3zM12 10v11M3 14h18M12 10c-2-4-6-4-6-1s6 1 6 1M12 10c2-4 6-4 6-1s-6 1-6 1",
    sun: "M8 12a4 4 0 1 0 8 0a4 4 0 1 0-8 0M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4",
    phone: "M8 2h8a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2zM11 18h2",
    shield: "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM9 12l2 2 4-4",
    close: "M6 6l12 12M18 6L6 18"
  };

  function icon(name, cls) {
    var key = hasOwn.call(ICONS, name) ? name : "dot";
    var s = svgEl("svg", { viewBox: "0 0 24 24", "aria-hidden": "true", focusable: "false", "class": "ico" + (cls ? " " + cls : "") });
    s.appendChild(svgEl("path", { d: ICONS[key] }));
    return s;
  }

  // ---- Figures: always looked up by id in numbers[] ----
  function formatPlain(f) {
    var v = f.value;
    if (typeof v === "number" && isFinite(v)) {
      try { return v.toLocaleString(isVi ? "vi-VN" : lang); } catch (e) { return String(v); }
    }
    return str(v);
  }

  function formatValue(f) {
    var text = formatPlain(f);
    var unit = str(f.unit);
    if (!unit) return text;
    return unit === "%" ? text + unit : text + " " + unit;
  }

  function isEstimate(f) { return !!f && f.estimate === true && estimatePending; }

  function figOf(id) { return hasOwn.call(FIG, id) ? FIG[id] : null; }
  function isNum(f) { return !!f && typeof f.value === "number" && isFinite(f.value); }

  function useFig(ctx, id) {
    if (ctx.refs.indexOf(id) < 0) ctx.refs.push(id);
    return figOf(id);
  }

  // A figure split for display: the number (with "%" attached) and the rest
  // (scale word and unit). The short form scales a large non-% value
  // ("180 triệu đ"); the value itself never changes.
  function figParts(f, short) {
    var v = f.value;
    var unit = str(f.unit);
    var num = formatPlain(f);
    var scale = "";
    if (short && isNum(f) && Math.abs(v) >= 1e6 && unit !== "%") {
      var big = Math.abs(v) >= 1e9;
      var n = v / (big ? 1e9 : 1e6);
      try { num = n.toLocaleString(isVi ? "vi-VN" : lang, { maximumFractionDigits: 1 }); } catch (e) { num = String(Math.round(n * 10) / 10); }
      scale = t(big ? "billion" : "million");
    }
    if (unit === "%") return { num: num + "%", rest: scale };
    return { num: num, rest: [scale, unit].filter(Boolean).join(" ") };
  }
  function figText(f, short) { var p = figParts(f, short); return p.rest ? p.num + " " + p.rest : p.num; }

  // "18→24%" when both figures share a unit, otherwise "a → b".
  function rangeText(a, b, short) {
    if (str(a.unit) === str(b.unit)) {
      var pa = figParts(a, short);
      var pb = figParts(b, short);
      if (str(a.unit) === "%") return formatPlain(a) + "→" + figText(b, short);
      if (pa.rest === pb.rest) return pa.num + "→" + figText(b, short);
    }
    return figText(a, short) + " → " + figText(b, short);
  }

  // A figure as a display value: the number, then the unit in a smaller span.
  function figNode(ctx, id, cls, short) {
    var f = useFig(ctx, id);
    if (!f) return el("span", (cls ? cls + " " : "") + "missing", t("missingFigure", { id: id }));
    var p = figParts(f, short);
    var node = el("span", cls, p.num);
    if (p.rest) node.appendChild(el("span", "unit", " " + p.rest));
    node.setAttribute("data-figure", id);
    return node;
  }

  // Two figures as one range ("18→24%").
  function rangeNode(ctx, id, toId, cls, short) {
    var a = useFig(ctx, id);
    var b = useFig(ctx, toId);
    if (!a || !b) return el("span", (cls ? cls + " " : "") + "missing", t("missingFigure", { id: a ? toId : id }));
    var node = el("span", cls, rangeText(a, b, short));
    node.setAttribute("data-figure", id + " " + toId);
    return node;
  }

  // The value of an item that may name a range: { ref, to_ref }.
  function itemValue(it, ctx, cls, short) {
    var id = str(it.ref);
    return it.to_ref ? rangeNode(ctx, id, str(it.to_ref), cls, short) : figNode(ctx, id, cls, short);
  }
  function itemEstimate(it) { return isEstimate(figOf(str(it.ref))) || (!!it.to_ref && isEstimate(figOf(str(it.to_ref)))); }

  // Where a block's own source goes: under it in the tech document; on a
  // slide, into the footer source line (the slide footer already lists the
  // source, period and kind of every figure shown).
  function sourceNote(source, figs, ctx) {
    if (ctx.role === "doc") return chartCaption(source, figs);
    if (ctx.sources && str(source) && ctx.sources.indexOf(str(source)) < 0) ctx.sources.push(str(source));
    return null;
  }
  function addNote(parent, node) { if (node) parent.appendChild(node); }

  function lowerFirst(s) {
    if (!s) return s;
    try { return s.charAt(0).toLocaleLowerCase(lang) + s.slice(1); } catch (e) { return s.charAt(0).toLowerCase() + s.slice(1); }
  }

  function estimateBadge() { return el("span", "badge-est", t("notTechReviewed")); }

  function kindText(f) {
    if (f.label === "measured") return el("span", null, t("kindMeasured"));
    if (f.label === "assumed") return el("span", null, t("kindAssumed"));
    return el("span", "missing", t("noLabel"));
  }

  function inlineFigure(id, ctx) {
    var f = useFig(ctx, id);
    if (!f) return el("span", "missing", t("missingFigure", { id: id }));
    var span = el("span", "fig-inline", formatValue(f));
    span.setAttribute("data-figure", id);
    var wrap = document.createDocumentFragment();
    wrap.appendChild(span);
    if (isEstimate(f)) wrap.appendChild(estimateBadge());
    return wrap;
  }

  // Text with figure references written as {{N-01}}; everything else stays plain text.
  function richText(text, ctx) {
    var frag = document.createDocumentFragment();
    var s = str(text);
    var re = /\{\{([A-Za-z0-9._-]+)\}\}/g;
    var last = 0;
    var m;
    while ((m = re.exec(s)) !== null) {
      if (m.index > last) frag.appendChild(document.createTextNode(s.slice(last, m.index)));
      frag.appendChild(inlineFigure(m[1], ctx));
      last = re.lastIndex;
    }
    if (last < s.length) frag.appendChild(document.createTextNode(s.slice(last)));
    return frag;
  }

  // Plain text for SVG labels: each {{id}} becomes its short value, the figure
  // is recorded for the footer sources and pushed to figs for the estimate badge.
  function resolveTokens(text, ctx, figs, full) {
    return str(text).replace(/\{\{([A-Za-z0-9._-]+)\}\}/g, function (m, id) {
      var f = useFig(ctx, id);
      if (figs) figs.push(f);
      return f ? figText(f, !full) : t("missingFigure", { id: id });
    });
  }

  // The tech view shows exact amounts, like its figures register; the board
  // keeps the short form.
  function journeyStepLabel(text, ctx) {
    var figs = [];
    var label = document.createDocumentFragment();
    label.appendChild(document.createTextNode(resolveTokens(text, ctx, figs, ctx && ctx.role === "doc")));
    if (figs.some(isEstimate)) {
      label.appendChild(document.createTextNode(" "));
      label.appendChild(estimateBadge());
    }
    return label;
  }

  // A signed change for display: "+18 điểm %" between two % figures (percentage
  // points, never "%"), otherwise "-340 triệu đ".
  function deltaText(v, unit, short) {
    var u = str(unit);
    var p = figParts({ value: Math.abs(v), unit: u === "%" ? "" : u }, short);
    var body = (p.rest ? p.num + " " + p.rest : p.num) + (u === "%" ? " " + t("pctPoints") : "");
    return (v > 0 ? "+" : (v < 0 ? "-" : "")) + body;
  }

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

  // The board reads plain words: drop a "file.Section: " prefix from a gap field.
  function gapText(field) {
    var s = str(field);
    // A number keeps its unit ("12 tuần") when the badge wraps (UI round 9).
    return (PLAIN_GAPS ? s.replace(/^[A-Za-z_-]+\.[^:]{1,80}:\s+/, "") : s).replace(/(\d) (?=[^\s\d])/g, "$1\u00a0");
  }
  function gapBadge(field) {
    return el("span", "tag-gap", field ? t("gapField", { field: gapText(field) }) : t("gap"));
  }

  // One compact line: every figure used, grouped by source, period and kind.
  function sourcesLine(ctx) {
    var extra = arr(ctx.sources).filter(function (src) {
      return !ctx.refs.some(function (id) { var f = figOf(id); return f && str(f.source) === src; });
    });
    if (!ctx.refs.length && !extra.length) return null;
    var groups = [];
    var byKey = {};
    var missing = [];
    ctx.refs.forEach(function (id) {
      var f = hasOwn.call(FIG, id) ? FIG[id] : null;
      if (!f) { missing.push(id); return; }
      // One entry per source and kind; the periods of its figures are listed together.
      var key = str(f.source) + "\u0001" + str(f.label);
      if (!hasOwn.call(byKey, key)) { byKey[key] = { f: f, periods: [] }; groups.push(byKey[key]); }
      var per = str(f.period);
      if (byKey[key].periods.indexOf(per) < 0) byKey[key].periods.push(per);
    });
    var p = el("p", "sources");
    p.appendChild(el("span", "line-label", t("source") + ": "));
    groups.forEach(function (g, i) {
      var f = g.f;
      if (i) p.appendChild(document.createTextNode("; "));
      p.appendChild(f.source ? document.createTextNode(str(f.source)) : el("span", "missing", t("noSource")));
      p.appendChild(document.createTextNode(", "));
      g.periods.forEach(function (per, j) {
        if (j) p.appendChild(document.createTextNode(", "));
        p.appendChild(per ? document.createTextNode(per) : el("span", "missing", t("noPeriod")));
      });
      p.appendChild(document.createTextNode(", "));
      p.appendChild(kindText(f));
    });
    missing.forEach(function (id, i) {
      if (groups.length || i) p.appendChild(document.createTextNode("; "));
      p.appendChild(el("span", "missing", t("missingFigure", { id: id })));
    });
    extra.forEach(function (src, i) {
      if (groups.length || missing.length || i) p.appendChild(document.createTextNode("; "));
      p.appendChild(document.createTextNode(src));
    });
    return p;
  }

  // Source and period under every chart.
  function chartCaption(source, figs) {
    var cap = el("figcaption", "cap");
    var src = str(source);
    if (!src) {
      var seen = [];
      figs.forEach(function (f) { if (f && f.source && seen.indexOf(str(f.source)) < 0) seen.push(str(f.source)); });
      src = seen.join("; ");
    }
    if (src) cap.appendChild(document.createTextNode(t("source") + ": " + src));
    else cap.appendChild(el("span", "missing", t("chartNoSource")));
    var periods = [];
    figs.forEach(function (f) { if (f && f.period && periods.indexOf(str(f.period)) < 0) periods.push(str(f.period)); });
    if (periods.length) cap.appendChild(document.createTextNode("; " + t("periodLower") + ": " + periods.join(", ")));
    return cap;
  }

  function figureTable(ids) {
    var wrap = el("div", "table-wrap");
    var tbl = el("table", "figures-table");
    var head = el("tr");
    [t("colId"), t("colValue"), t("source"), t("period"), t("colKind")].forEach(function (c) { head.appendChild(el("th", null, c)); });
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
        tr.appendChild(el("td", "item-id", id));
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

  // ---- Inline SVG ----
  // Inline SVG is the one exception to text-only insertion. It is taken only
  // from the dedicated field diagrams[].svg, parsed with DOMParser as
  // image/svg+xml (never as HTML), and before insertion loses: <script>,
  // <foreignObject>, animation elements (they can rewrite attributes later),
  // embedding elements, any element outside the SVG namespace, every event
  // handler attribute (on*), and every href / xlink:href / src that does not
  // point inside the same SVG ("#id"). Markup that fails to parse, or whose
  // root is not <svg>, is dropped and the "no diagram" table shows instead.
  // Every id is prefixed per diagram (prefix + id) and every local reference
  // (href="#id", url(#id), aria-labelledby) is rewritten to match, so a
  // diagram can neither reuse an id of the page nor point at one. Inline
  // style keeps only SVG presentation properties (SVG_STYLE_OK) whose value
  // holds no url() other than url(#id); any other attribute holding a url()
  // other than url(#id) is dropped, class is dropped on every element, and
  // the root loses overflow, clip-path, transform and style.
  // The Content Security Policy above blocks any load regardless.
  var SVG_DROP = {
    script: 1, foreignobject: 1, animate: 1, animatemotion: 1, animatetransform: 1,
    set: 1, discard: 1, handler: 1, listener: 1, iframe: 1, embed: 1, object: 1,
    audio: 1, video: 1, style: 1
  };
  var SVG_STYLE_OK = {
    fill: 1, stroke: 1, "stroke-width": 1, "stroke-dasharray": 1, "stroke-linecap": 1, "stroke-linejoin": 1,
    opacity: 1, "fill-opacity": 1, "stroke-opacity": 1, "font-family": 1, "font-size": 1, "font-weight": 1,
    "font-style": 1, "text-anchor": 1, "dominant-baseline": 1, "letter-spacing": 1, color: 1, display: 1, visibility: 1
  };
  // The root <svg> also loses these, so it cannot paint outside its figure.
  var SVG_ROOT_DROP = { overflow: 1, "clip-path": 1, transform: 1, style: 1 };
  // aria-* attributes whose value is one or more element ids.
  var SVG_ARIA_IDREFS = { "aria-labelledby": 1, "aria-describedby": 1, "aria-owns": 1, "aria-controls": 1,
    "aria-activedescendant": 1, "aria-details": 1, "aria-errormessage": 1, "aria-flowto": 1, "aria-actions": 1 };
  var DIAG_SEQ = 0;

  function svgLocalRefs(value, prefix) {
    return value.replace(/url\(\s*(["']?)#([A-Za-z0-9_.:-]+)\1\s*\)/gi, function (m, q, id) { return "url(#" + prefix + id + ")"; });
  }

  // A value holding url() keeps it only when every url() is a local #id,
  // rewritten with the prefix; otherwise the value is dropped ("").
  function svgUrlValue(value, prefix) {
    var local = svgLocalRefs(value, prefix);
    return /url\(/i.test(local.replace(/url\(#[A-Za-z0-9_.:-]+\)/g, "")) ? "" : local;
  }

  // CSS reads "\75 rl(" and "u\rl(" as url(: decode escapes (hex with one
  // optional trailing space, or a backslash and any character) before testing.
  function cssUnescape(value) {
    return value.replace(/\\(?:([0-9a-fA-F]{1,6})(?:\r\n|[ \t\n\r\f])?|([\s\S]))/g, function (m, hex, ch) {
      if (!hex) return ch;
      var cp = parseInt(hex, 16);
      return cp === 0 || cp > 0x10FFFF || (cp >= 0xD800 && cp <= 0xDFFF) ? "\uFFFD" : String.fromCodePoint(cp);
    });
  }

  function svgStyle(value, prefix) {
    return value.split(";").map(function (decl) {
      var i = decl.indexOf(":");
      if (i < 0) return "";
      var prop = decl.slice(0, i).trim().toLowerCase();
      var val = decl.slice(i + 1).trim();
      if (!hasOwn.call(SVG_STYLE_OK, prop) || !val || /[\\<>{}@]|expression|attr\(/i.test(val)) return "";
      var local = svgUrlValue(val, prefix);
      return local ? prop + ": " + local : "";
    }).filter(Boolean).join("; ");
  }

  function sanitizeSvg(markup, prefix) {
    prefix = prefix || "vbd-";
    if (typeof markup !== "string" || markup === "" || typeof DOMParser === "undefined") return null;
    var doc;
    try { doc = new DOMParser().parseFromString(markup, "image/svg+xml"); } catch (e) { return null; }
    var root = doc && doc.documentElement;
    if (!root || root.namespaceURI !== SVG_NS || String(root.localName).toLowerCase() !== "svg") return null;
    if (doc.getElementsByTagName("parsererror").length) return null;
    var nodes = [root].concat(Array.prototype.slice.call(root.getElementsByTagName("*")));
    for (var i = 0; i < nodes.length; i++) {
      var node = nodes[i];
      var name = String(node.localName).toLowerCase();
      if (node !== root && (node.namespaceURI !== SVG_NS || SVG_DROP[name])) {
        if (node.parentNode) node.parentNode.removeChild(node);
        continue;
      }
      for (var j = node.attributes.length - 1; j >= 0; j--) {
        var attr = node.attributes[j];
        var local = String(attr.localName).toLowerCase();
        var value = String(attr.value).replace(/[\u0000- ]+/g, "");
        var decoded = cssUnescape(String(attr.value));
        // image-set() and src() take a URL as a quoted string, outside the url() rule;
        // element() and -moz-element() paint a live copy of a page element.
        var drop = local.indexOf("on") === 0 || local === "class" ||
          (node === root && hasOwn.call(SVG_ROOT_DROP, local)) ||
          ((local === "href" || local === "src") && !/^#[A-Za-z0-9_.:-]*$/.test(value)) ||
          /javascript:|vbscript:/i.test(value) || /image-set\(|src\(|element\(/i.test(decoded);
        if (drop) { node.removeAttributeNode(attr); continue; }
        var aname = attr.name;
        var next = null;
        if (local === "id") next = prefix + String(attr.value).trim();
        else if (local === "href") next = "#" + prefix + value.slice(1);
        else if (local === "style") next = svgStyle(String(attr.value), prefix);
        else if (hasOwn.call(SVG_ARIA_IDREFS, local)) {
          next = String(attr.value).trim().split(/\s+/).map(function (id) { return prefix + id; }).join(" ");
        } else if (/url\(/i.test(decoded)) {
          // The decoded value is written back; a backslash left after decoding could hide another url(.
          next = svgUrlValue(decoded, prefix);
          if (next.indexOf("\\") >= 0) next = "";
        }
        if (next === null) continue;
        if (!next && (local === "style" || /url\(/i.test(decoded))) { node.removeAttributeNode(attr); continue; }
        if (attr.namespaceURI) node.setAttributeNS(attr.namespaceURI, aname, next);
        else node.setAttribute(aname, next);
      }
    }
    return document.importNode(root, true);
  }

  // A board figure plus its tech-view rendering of the same block, shown only on a phone-width slide.
  // replace: the list stands in for the figure there; otherwise it follows the figure.
  function withPhoneList(node, b, ctx, render, replace) {
    if (/\bvb-fallback\b/.test(str(node.className))) return node;
    var wrap = el("div", "vb-phone-pair");
    if (replace) node.className = str(node.className) + " vb-wide-only";
    wrap.appendChild(node);
    // phone: the list stands beside its plot, so it follows the plot's order; seriesPeriod: a series value
    // names its period, as on the tech page (UI round 9).
    var list = render(b, { refs: ctx.refs, role: "doc", sources: ctx.sources, shownGaps: ctx.shownGaps, phone: true, seriesPeriod: true });
    list.className = str(list.className) + " vb-phone-only" + (replace ? "" : " is-extra");
    markSharedProvenance(list);
    nameHiddenSource(list);
    wrap.appendChild(list);
    return wrap;
  }

  // A phone list hides a source column every row shares; when its note names another source (the block's own),
  // the figures' source is added to the note, so it is said once rather than lost (code review R11-2, S11-2).
  function nameHiddenSource(root) {
    var cap = null;
    Array.prototype.forEach.call(root.children, function (k) { if (/(^|\s)cap(\s|$)/.test(str(k.className))) cap = k; });
    Array.prototype.forEach.call(root.querySelectorAll("table"), function (tbl) {
      var heads = tbl.querySelectorAll("thead tr");
      if (!heads.length) return;
      var col = 0;
      Array.prototype.forEach.call(heads[heads.length - 1].children, function (th) {
        var ci = col;
        col += Math.max(1, parseInt(th.getAttribute("colspan"), 10) || 1);
        if (!/\bvb-shared-prov\b/.test(str(th.className)) || str(th.textContent).trim() !== t("source")) return;
        var row = tbl.querySelector("tbody tr");
        var cell = row ? cellAtColumn(row, ci) : null;
        var value = cell ? str(cell.textContent).trim() : "";
        // The note's sources are compared as exact entries of its "; " list, not as substrings, so "Kho POS"
        // is not taken as named by "Kho POS miền Bắc" (code review N12-2, security S12-2).
        // Literal prefixes, never a RegExp: a localised source label may hold regex metacharacters (S-FINAL-4).
        var prefixes = [t("source") + ": ", (isVi ? "số liệu theo" : "figures from") + ": "];
        var named = cap ? str(cap.textContent).split("; ").map(function (s) {
          for (var pi = 0; pi < prefixes.length; pi++) {
            if (s.indexOf(prefixes[pi]) === 0) return s.slice(prefixes[pi].length).trim();
          }
          return s.trim();
        }) : [];
        if (!value || named.indexOf(value) >= 0) return;
        if (!cap) { cap = el("p", "cap"); root.appendChild(cap); }
        else cap.appendChild(document.createTextNode("; "));
        cap.appendChild(document.createTextNode((isVi ? "số liệu theo" : "figures from") + ": " + value));
      });
    });
  }

  // A source or period column that every row shares is shown once, in the block's source note, not on each
  // phone record: its cells get vb-shared-prov, which the phone layout hides.
  // Columns are counted by summing colspans, as labelTableCells does; a cell that starts before the
  // column and spans across it does not count as that column's cell.
  function cellAtColumn(tr, col) {
    var at = 0;
    for (var i = 0; i < tr.children.length; i++) {
      if (at === col) return tr.children[i];
      at += Math.max(1, parseInt(tr.children[i].getAttribute("colspan"), 10) || 1);
      if (at > col) return null;
    }
    return null;
  }

  // The single source and single period a list's own note names ("Nguồn: X; kỳ: Y"); a list of several is none.
  function captionProv(root) {
    var cap = null;
    Array.prototype.forEach.call(root.children, function (k) { if (/(^|\s)cap(\s|$)/.test(str(k.className))) cap = k; });
    var text = cap ? str(cap.textContent).trim() : "";
    var head = t("source") + ": ";
    if (text.indexOf(head) !== 0) return null;
    var parts = text.slice(head.length).split("; " + t("periodLower") + ": ");
    var source = parts[0].indexOf("; ") < 0 ? parts[0] : "";
    var period = parts.length === 2 && parts[1].indexOf(", ") < 0 ? parts[1] : "";
    return { source: source, period: period };
  }

  // A block that knows the source and period its note shows sets root.vbNoteProv; a shared column is then
  // hidden only when it says exactly that, so the figures' own provenance is never lost (code review round 10
  // N3, security S10-1).
  function markSharedProvenance(root) {
    var shown = root.vbNoteProv;
    var noted = shown || captionProv(root);
    Array.prototype.forEach.call(root.querySelectorAll("table"), function (tbl) {
      var headRows = tbl.querySelectorAll("thead tr");
      var rows = tbl.querySelectorAll("tbody tr");
      if (rows.length < 2 || !headRows.length) return;
      var col = 0;
      Array.prototype.forEach.call(headRows[headRows.length - 1].children, function (th) {
        var ci = col;
        col += Math.max(1, parseInt(th.getAttribute("colspan"), 10) || 1);
        var name = str(th.textContent).trim();
        if (name !== t("source") && name !== t("period")) return;
        var cells = Array.prototype.map.call(rows, function (tr) { return cellAtColumn(tr, ci); });
        var first = cells[0] ? str(cells[0].textContent) : null;
        if (first === null) return;
        if (cells.some(function (c) { return !c || str(c.textContent) !== first; })) {
          // Mixed rows (UI round 9): the rows that say exactly what the block's note says leave it to the note;
          // each exception keeps its own source or period beside its figures.
          var said = noted ? str(name === t("source") ? noted.source : noted.period) : "";
          if (!said) return;
          cells.forEach(function (c) { if (c && str(c.textContent) === said) c.className = (str(c.className) + " vb-shared-prov").trim(); });
          return;
        }
        if (shown && first !== str(name === t("source") ? shown.source : shown.period)) return;
        // The header is marked too, so a wide layout that hides the cells leaves no empty column (UI round 5).
        cells.concat([th]).forEach(function (c) { c.className = (str(c.className) + " vb-shared-prov").trim(); });
      });
    });
  }

  // Copy each column header onto its body cells as data-label, so a narrow screen can show every row as a
  // stacked record with its labels (CSS reads attr(data-label)). Header text only; no markup is copied.
  function labelTableCells(root, selector) {
    Array.prototype.forEach.call(root.querySelectorAll(selector || "table"), function (tbl) {
      var rows = tbl.querySelectorAll("thead tr");
      if (!rows.length) return;
      var names = [];
      Array.prototype.forEach.call(rows[rows.length - 1].children, function (th) {
        var span = Math.max(1, parseInt(th.getAttribute("colspan"), 10) || 1);
        for (var s = 0; s < span; s++) names.push(str(th.textContent).trim());
      });
      Array.prototype.forEach.call(tbl.querySelectorAll("tbody tr"), function (tr) {
        var col = 0;
        Array.prototype.forEach.call(tr.children, function (cell) {
          var span = Math.max(1, parseInt(cell.getAttribute("colspan"), 10) || 1);
          // A cell that names itself (a value spanning several columns) keeps its own label.
          if (cell.localName === "td" && names[col] && !cell.getAttribute("data-label")) cell.setAttribute("data-label", names[col]);
          col += span;
        });
      });
    });
  }

  function table(columns, rows, ctx, renderHeading) {
    var wrap = el("div", "table-wrap");
    var tbl = el("table");
    var cols = arr(columns);
    if (cols.length) {
      var thead = el("thead");
      var tr = el("tr");
      cols.forEach(function (c) {
        var th = el("th", null, renderHeading ? null : str(c));
        if (renderHeading) th.appendChild(renderHeading(c, ctx));
        tr.appendChild(th);
      });
      thead.appendChild(tr);
      tbl.appendChild(thead);
    }
    var tbody = el("tbody");
    arr(rows).forEach(function (row) {
      var r = el("tr");
      arr(row).forEach(function (cell) {
        var td = el("td");
        td.appendChild(richText(cell, ctx));
        r.appendChild(td);
      });
      tbody.appendChild(r);
    });
    tbl.appendChild(tbody);
    wrap.appendChild(tbl);
    return wrap;
  }

  function diagramSlot(id, ctx) {
    if (!id) return null;
    var d = hasOwn.call(DIAG, id) ? DIAG[id] : null;
    var fig = el("figure", "diagram");
    var svg = d ? sanitizeSvg(d.svg, "vbd" + (++DIAG_SEQ) + "-") : null;
    if (svg) {
      svg.setAttribute("role", "img");
      if (d.message) svg.setAttribute("aria-label", str(d.message));
      var paper = el("div", "diagram-svg");
      paper.appendChild(svg);
      fig.appendChild(paper);
      if (d.message) fig.appendChild(el("figcaption", null, str(d.message)));
      return fig;
    }
    fig.className = "diagram none";
    var note = el("p", "no-diagram");
    note.appendChild(icon("chart"));
    note.appendChild(document.createTextNode(t("noDiagram")));
    fig.appendChild(note);
    if (d && d.fallback && isObj(d.fallback)) fig.appendChild(table(d.fallback.columns, d.fallback.rows, ctx));
    if (d && d.message) fig.appendChild(el("figcaption", null, str(d.message)));
    return fig;
  }

  // ---- Blocks (board slides and tech sections share them) ----
  // ctx.role: "hero" (the slide's main element), "aside" (supporting blocks
  // on a slide), "cards" (appendix lists and questions as cards), "doc" (tech
  // document: new graphic blocks render as tables or lists there), "title"
  // (headline text). ctx.sources collects block sources for the slide
  // footer; ctx.shownGaps lists gap fields a block already shows in place.
  function figItems(block) {
    return arr(block.items || block.refs).map(function (it) {
      return typeof it === "string" ? { ref: it } : (isObj(it) ? it : null);
    }).filter(Boolean);
  }

  function blockTitle(b, cls) { return b.title ? el("div", cls || "chart-title", str(b.title)) : null; }

  // Tech document: a figure tile (value, caption).
  function numTile(it, ctx, size) {
    var f = useFig(ctx, str(it.ref));
    var tile = el("div", "num num-" + size);
    if (it.icon && size !== "hero") tile.appendChild(icon(str(it.icon), "num-ico"));
    var body = el("div", "num-body");
    var v = el("div", "num-value");
    if (f) {
      var to = it.to_ref ? useFig(ctx, str(it.to_ref)) : null;
      var txt = to ? rangeText(f, to, false) : formatValue(f);
      v.textContent = txt;
      if (txt.length > 9) v.className += " is-long";
      v.setAttribute("data-figure", str(it.ref));
      if (it.to_ref && !to) body.appendChild(el("span", "missing", t("missingFigure", { id: str(it.to_ref) })));
    } else {
      v.className += " missing";
      v.textContent = t("missingFigure", { id: str(it.ref) });
    }
    body.insertBefore(v, body.firstChild);
    if (it.caption) { var c = el("div", "num-caption"); c.appendChild(richText(it.caption, ctx)); body.appendChild(c); }
    if (itemEstimate(it)) body.appendChild(estimateBadge());
    tile.appendChild(body);
    return tile;
  }

  // Slides: the hero number, label above, unit smaller.
  function heroNumber(it, ctx) {
    var box = el("div", "num-hero");
    if (it.caption) { var c = el("div", "num-label"); c.appendChild(richText(it.caption, ctx)); box.appendChild(c); }
    box.appendChild(itemValue(it, ctx, "num-value", true));
    if (itemEstimate(it)) box.appendChild(estimateBadge());
    return box;
  }

  // Slides: a metric tile with an optional icon.
  function metricTile(it, ctx) {
    var box = el("div", "tile" + (it.highlight === true ? " is-hl" : ""));
    if (it.icon) box.appendChild(icon(str(it.icon), "tile-ico"));
    box.appendChild(itemValue(it, ctx, "tile-value", true));
    if (it.caption) { var c = el("div", "tile-caption"); c.appendChild(richText(it.caption, ctx)); box.appendChild(c); }
    if (itemEstimate(it)) box.appendChild(estimateBadge());
    return box;
  }

  // figures form "all" on a slide (UI round 7): every item is required, so the items are one gate of equal
  // conditions joined by "và"; the slide's one estimate badge sits in its kicker row as on every slide.
  function allConditions(items, ctx) {
    var gate = el("div", "nums nums-all");
    var row = el("div", "nums-all-row");
    items.forEach(function (it, i) {
      if (i) row.appendChild(el("span", "nums-and", t("condAnd")));
      var cond = el("div", "nums-cond");
      if (it.caption) { var c = el("div", "nums-cond-caption"); c.appendChild(richText(it.caption, ctx)); cond.appendChild(c); }
      cond.appendChild(itemValue(it, ctx, "nums-cond-value", true));
      if (itemEstimate(it)) cond.appendChild(estimateBadge());
      row.appendChild(cond);
    });
    gate.appendChild(row);
    return gate;
  }

  // target: { ref, label } on a chart: a reference line (a goal, a cost).
  function targetOf(b, ctx) {
    if (!isObj(b.target) || !b.target.ref) return null;
    var id = str(b.target.ref);
    return { id: id, f: useFig(ctx, id), label: str(b.target.label) };
  }
  function targetText(tg) {
    var lead = tg.label ? tg.label + " " : "";
    return tg.f ? lead + figText(tg.f, true) : lead + t("missingFigure", { id: tg.id });
  }

  function barChart(b, ctx) {
    var fig = el("figure", "chart");
    addNote(fig, blockTitle(b));
    var items = figItems(b);
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var max = tv !== null && tv > 0 ? tv : 0;
    items.forEach(function (it) {
      var f = figOf(str(it.ref));
      if (isNum(f) && f.value > max) max = f.value;
    });
    // With a target the values sit in their own lane after the track, so the guide never crosses one
    // (UI round 6); without one they follow their bar, which needs room after the longest.
    var scale = max > 0 ? max * (tg ? 1.06 : 1.25) : 0;
    var anyHl = items.some(function (it) { return it.highlight === true; });
    var box = el("div", "bars" + (tg ? " has-target" : ""));
    var figs = [];
    var above = { hl: 0, rest: 0 };  // the two fills of an above-target bar; the legend shows each one used
    var below = 0;
    items.forEach(function (it, i) {
      var f = useFig(ctx, str(it.ref));
      figs.push(f);
      var v = isNum(f) ? f.value : null;
      var cls = "";
      if (!anyHl || it.highlight === true) cls += " bar-row-hl";
      if (tv !== null && v !== null) {
        if (v >= tv) { cls += " bar-row-above"; above[!anyHl || it.highlight === true ? "hl" : "rest"]++; } else { cls += " bar-row-below"; below++; }
      }
      var label = el("div", "bar-label" + cls, str(it.caption || it.ref));
      label.style.gridRow = String(i + 1);
      label.style.gridColumn = "1";
      var track = el("div", "bar-track" + cls);
      track.style.gridRow = String(i + 1);
      track.style.gridColumn = "2";
      var bar = el("span", "bar-fill");
      var pct = v !== null && scale > 0 ? Math.max(0.6, (Math.max(0, v) / scale) * 100) : 0;
      bar.style.width = pct.toFixed(2) + "%";
      track.appendChild(bar);
      var val = el("span", "bar-value");
      if (f) {
        val.appendChild(document.createTextNode(figText(f, true)));
        if (isEstimate(f)) val.appendChild(estimateBadge());
      } else {
        val.appendChild(el("span", "missing", t("missingFigure", { id: str(it.ref) })));
      }
      box.appendChild(label);
      box.appendChild(track);
      if (tg) {
        val.className = "bar-value bar-lane" + cls;
        val.style.gridRow = String(i + 1);
        val.style.gridColumn = "3";
        box.appendChild(val);
      } else {
        track.appendChild(val);
      }
    });
    if (tg) {
      figs.push(tg.f);
      var zone = el("div", "bar-target" + (tv !== null && scale > 0 ? "" : " is-missing"));
      zone.style.gridRow = "1 / span " + Math.max(1, items.length);
      var line = el("div", "bar-target-line");
      if (tv !== null && scale > 0) line.style.left = ((tv / scale) * 100).toFixed(2) + "%";
      var lab = el("span", "bar-target-label", targetText(tg));
      if (isEstimate(tg.f)) lab.appendChild(estimateBadge());
      line.appendChild(lab);
      zone.appendChild(line);
      box.appendChild(zone);
    }
    fig.appendChild(box);
    if (tg && tv !== null && (above.hl || above.rest || below)) {
      var legend = el("div", "chips");
      var name = lowerFirst(tg.label) || lowerFirst(t("target"));
      [[(above.hl ? ["is-above is-hl"] : []).concat(above.rest ? ["is-above"] : []), "aboveTarget"],
        [below ? [""] : [], "belowTarget"]].forEach(function (k) {
        if (!k[0].length) return;
        var chip = el("span", "chip");
        k[0].forEach(function (c) { chip.appendChild(el("span", "chip-dot" + (c ? " " + c : ""))); });
        chip.appendChild(document.createTextNode(t(k[1], { label: name })));
        legend.appendChild(chip);
      });
      fig.appendChild(legend);
    }
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  function lineChart(b, ctx) {
    var fig = el("figure", "chart");
    addNote(fig, blockTitle(b));
    var items = figItems(b);
    var tg = targetOf(b, ctx);
    var tv = tg && isNum(tg.f) ? tg.f.value : null;
    var pts = [];
    var figs = [];
    var missing = [];
    items.forEach(function (it) {
      var f = useFig(ctx, str(it.ref));
      figs.push(f);
      if (isNum(f)) pts.push({ f: f, label: str(it.caption || it.ref) });
      else missing.push(str(it.ref));
    });
    var W = 480, H = 220, PADX = 30, TOP = 34, BOTTOM = 34;
    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "line-svg", role: "img" });
    svg.setAttribute("aria-label", (b.title ? str(b.title) + ": " : "") + pts.map(function (p) { return p.label + " " + formatValue(p.f); }).join(", ") + (tg ? "; " + targetText(tg) : ""));
    var ink = tg ? " is-ink" : "";
    if (pts.length) {
      var vals = pts.map(function (p) { return p.f.value; });
      if (tv !== null) vals.push(tv);
      var lo = minOf(vals);
      var hi = maxOf(vals);
      if (hi === lo) { hi += 1; lo -= 1; }
      var pad = (hi - lo) * 0.3;
      lo -= pad; hi += pad;
      var x = function (i) { return pts.length === 1 ? W / 2 : PADX + i * (W - 2 * PADX) / (pts.length - 1); };
      var y = function (v) { return TOP + (1 - (v - lo) / (hi - lo)) * (H - TOP - BOTTOM); };
      svg.appendChild(svgEl("line", { x1: 0, x2: W, y1: H - BOTTOM + 8, y2: H - BOTTOM + 8, "class": "line-base" }));
      if (tv !== null) {
        svg.appendChild(svgEl("line", { x1: 0, x2: W, y1: y(tv).toFixed(1), y2: y(tv).toFixed(1), "class": "line-target" }));
        // Inset from the right edge so the last glyph and its halo stay inside a narrow section (UI round 4).
        var tl = svgEl("text", { x: W - 6, y: (y(tv) - 8).toFixed(1), "text-anchor": "end", "font-size": 14, "class": "line-target-label" });
        tl.textContent = targetText(tg);
        svg.appendChild(tl);
      }
      var d = pts.map(function (p, i) { return (i ? "L" : "M") + x(i).toFixed(1) + " " + y(p.f.value).toFixed(1); }).join(" ");
      svg.appendChild(svgEl("path", { d: d, "class": "line-path" + ink }));
      pts.forEach(function (p, i) {
        svg.appendChild(svgEl("circle", { cx: x(i).toFixed(1), cy: y(p.f.value).toFixed(1), r: 4.5, "class": "line-dot" + ink }));
        // A label sits below its dot when every neighbour is higher, so the stroke never runs through it.
        var nb = [pts[i - 1], pts[i + 1]].filter(Boolean);
        var below = nb.length > 0 && nb.every(function (q) { return q.f.value > p.f.value; });
        var val = svgEl("text", { x: x(i).toFixed(1), y: (y(p.f.value) + (below ? 24 : -12)).toFixed(1), "text-anchor": "middle", "font-size": 15, "class": "line-val" });
        val.textContent = formatValue(p.f);
        svg.appendChild(val);
        var lab = svgEl("text", { x: x(i).toFixed(1), y: H - 6, "text-anchor": "middle", "font-size": 13, "class": "line-x" });
        lab.textContent = p.label;
        svg.appendChild(lab);
      });
    }
    fig.appendChild(svg);
    if (pts.some(function (p) { return isEstimate(p.f); }) || (tg && isEstimate(tg.f))) {
      var est = el("p", "chart-est");
      est.appendChild(estimateBadge());
      fig.appendChild(est);
    }
    missing.forEach(function (id) { fig.appendChild(el("p", "missing", t("missingFigure", { id: id }))); });
    if (tg && !tg.f) fig.appendChild(el("p", "missing", t("missingFigure", { id: tg.id })));
    if (tg) figs.push(tg.f);
    addNote(fig, sourceNote(b.source, figs, ctx));
    return fig;
  }

  // Compare, plain: two columns with an arrow (also the tech document form).
  function comparePlain(b, ctx, sides, emph) {
    var wrap = el("figure", "compare-wrap");
    addNote(wrap, blockTitle(b));
    var box = el("div", "compare");
    var figs = [];
    sides.forEach(function (sd, i) {
      if (i) box.appendChild(icon("arrow", "compare-arrow"));
      var col = el("div", "side" + (i === emph ? " is-emph" : ""));
      if (!isObj(sd)) { col.appendChild(gapBadge()); box.appendChild(col); return; }
      if (sd.label) col.appendChild(el("div", "side-label", str(sd.label)));
      if (sd.ref) {
        var f = useFig(ctx, str(sd.ref));
        figs.push(f);
        var v = el("div", "side-value");
        if (f) { v.textContent = formatValue(f); v.setAttribute("data-figure", str(sd.ref)); }
        else { v.className += " missing"; v.textContent = t("missingFigure", { id: str(sd.ref) }); }
        col.appendChild(v);
        if (isEstimate(f)) col.appendChild(estimateBadge());
      }
      if (sd.caption) { var c = el("div", "side-caption"); c.appendChild(richText(sd.caption, ctx)); col.appendChild(c); }
      var items = arr(sd.items);
      if (items.length) {
        var ul = el("ul", "side-list");
        items.forEach(function (it) {
          var o = isObj(it) ? it : { text: it };
          var li = el("li");
          li.appendChild(icon(i === emph ? "check" : "dot"));
          var span = el("span");
          if (o.ref) {
            span.appendChild(figNode(ctx, str(o.ref), "fig-inline", false));
            if (isEstimate(figOf(str(o.ref)))) span.appendChild(estimateBadge());
            span.appendChild(document.createTextNode(" · "));
          }
          span.appendChild(richText(o.text, ctx));
          li.appendChild(span);
          ul.appendChild(li);
        });
        col.appendChild(ul);
      }
      if (!sd.ref && !items.length && !sd.caption) col.appendChild(gapBadge());
      box.appendChild(col);
    });
    wrap.appendChild(box);
    if (figs.length || b.source) addNote(wrap, sourceNote(b.source, figs, ctx));
    return wrap;
  }

  // Compare as two vertical bars from zero (baseline to target).
  function compareBars(b, ctx, sides, emph) {
    var wrap = el("figure", "compare-wrap");
    addNote(wrap, blockTitle(b));
    var figs = sides.map(function (sd) { return isObj(sd) && sd.ref ? useFig(ctx, str(sd.ref)) : null; });
    var max = 0;
    figs.forEach(function (f) { if (isNum(f) && f.value > max) max = f.value; });
    var box = el("div", "cbars");
    var labels = el("div", "cbar-labels");
    sides.forEach(function (sd, i) {
      var col = el("div", "cbar" + (i === emph ? " is-emph" : ""));
      var f = figs[i];
      if (!isObj(sd) || !sd.ref) {
        col.appendChild(gapBadge());
      } else {
        col.appendChild(figNode(ctx, str(sd.ref), "cbar-value", true));
        if (isEstimate(f)) col.appendChild(estimateBadge());
        var bar = el("div", "cbar-bar");
        var pct = isNum(f) && max > 0 ? Math.max(2, (Math.max(0, f.value) / max) * 75) : 0;
        bar.style.height = pct.toFixed(1) + "%";
        col.appendChild(bar);
      }
      box.appendChild(col);
      var lab = el("div", i === emph ? "is-emph" : null);
      if (isObj(sd) && sd.label) lab.appendChild(richText(sd.label, ctx));
      labels.appendChild(lab);
    });
    wrap.appendChild(box);
    wrap.appendChild(labels);
    addNote(wrap, sourceNote(b.source, figs, ctx));
    return wrap;
  }

  // Compare as two groups of cards under a count (now and later).
  function compareCards(b, ctx, sides, emph) {
    var wrap = el("figure", "compare-wrap");
    addNote(wrap, blockTitle(b));
    var box = el("div", "ccards");
    sides.forEach(function (sd, i) {
      if (i) box.appendChild(icon("arrow", "compare-arrow"));
      var col = el("div", "cgroup" + (i === emph ? " is-emph" : ""));
      var items = isObj(sd) ? arr(sd.items) : [];
      col.style.flexGrow = String(Math.max(1, items.length));
      var head = el("div", "cgroup-head");
      if (items.length) head.appendChild(el("span", "cgroup-count", String(items.length)));
      if (isObj(sd) && sd.label) head.appendChild(el("span", "cgroup-label", str(sd.label)));
      col.appendChild(head);
      if (!items.length) { col.appendChild(gapBadge()); box.appendChild(col); return; }
      var grid = el("div", "ccard-grid");
      items.forEach(function (it) {
        var o = isObj(it) ? it : { text: it };
        var card = el("div", "ccard");
        card.appendChild(icon(str(o.icon || "dot"), "ccard-ico"));
        var body = el("div", "ccard-body");
        if (o.ref) {
          body.appendChild(figNode(ctx, str(o.ref), "ccard-value", true));
          if (isEstimate(figOf(str(o.ref)))) body.appendChild(estimateBadge());
        }
        var tx = el("div", "ccard-text");
        tx.appendChild(richText(o.text, ctx));
        body.appendChild(tx);
        card.appendChild(body);
        grid.appendChild(card);
      });
      col.appendChild(grid);
      box.appendChild(col);
    });
    wrap.appendChild(box);
    if (b.source) addNote(wrap, sourceNote(b.source, [], ctx));
    return wrap;
  }

  // Options as rows: name, the measure bar, gains, costs.
  function optionRows(b, ctx) {
    var items = arr(b.items).filter(isObj);
    var withMeasure = items.some(function (o) { return !!o.ref; });
    var max = 0;
    items.forEach(function (o) {
      [o.ref, o.ref_high].forEach(function (id) { var f = id ? figOf(str(id)) : null; if (isNum(f) && f.value > max) max = f.value; });
    });
    var box = el("div", "opt-rows" + (withMeasure ? " has-measure" : ""));
    var head = el("div", "opt-row opt-head");
    head.appendChild(el("div", null, t("optName")));
    if (withMeasure) head.appendChild(el("div", null, str(b.measure)));
    head.appendChild(el("div", null, t("optPros")));
    head.appendChild(el("div", null, t("optCons")));
    box.appendChild(head);
    items.forEach(function (o) {
      var chosen = o.chosen === true;
      var row = el("div", "opt-row" + (chosen ? " is-chosen" : ""));
      var nameCell = el("div", "opt-namecell");
      var name = el("div", "opt-name");
      name.appendChild(richText(o.name, ctx));
      nameCell.appendChild(name);
      if (chosen) {
        var tag = el("div", "opt-chosen");
        tag.appendChild(icon("check"));
        tag.appendChild(document.createTextNode(t("chosen")));
        nameCell.appendChild(tag);
      }
      // An option without a figure shows its own summary in the measure column instead of a placeholder.
      var summaryAsMeasure = withMeasure && !o.ref && !!o.summary;
      if (o.summary && !summaryAsMeasure) { var s = el("div", "opt-summary"); s.appendChild(richText(o.summary, ctx)); nameCell.appendChild(s); }
      row.appendChild(nameCell);
      if (summaryAsMeasure) {
        var sm = el("div", "opt-measure");
        var sml = el("span", "opt-measure-label");
        sml.appendChild(richText(o.summary, ctx));
        sm.appendChild(sml);
        row.appendChild(sm);
      } else if (withMeasure) row.appendChild(optionMeasure(o, ctx, max));
      [["pros", "plus", "opt-pro"], ["cons", "minus", "opt-con"]].forEach(function (k) {
        var cell = el("div", "opt-line " + k[2]);
        if (o[k[0]]) {
          cell.appendChild(icon(k[1]));
          var span = el("span");
          span.appendChild(richText(o[k[0]], ctx));
          cell.appendChild(span);
        }
        row.appendChild(cell);
      });
      box.appendChild(row);
    });
    return box;
  }

  function optionMeasure(o, ctx, max) {
    var cell = el("div", "opt-measure");
    // No figure for this option: say so instead of an empty track that reads as zero.
    if (!o.ref) { cell.appendChild(el("span", "opt-measure-label muted", t("noMeasure"))); return cell; }
    var track = el("div", "opt-track");
    cell.appendChild(track);
    var lo = useFig(ctx, str(o.ref));
    var hi = o.ref_high ? useFig(ctx, str(o.ref_high)) : null;
    var a = isNum(lo) && max > 0 ? Math.max(0, lo.value) / max * 100 : 0;
    var fill = el("span", "opt-fill");
    fill.style.width = a.toFixed(2) + "%";
    track.appendChild(fill);
    if (isNum(hi) && max > 0 && hi.value > (isNum(lo) ? lo.value : 0)) {
      var seg = el("span", "opt-fill-hi");
      seg.style.left = a.toFixed(2) + "%";
      seg.style.width = ((hi.value / max) * 100 - a).toFixed(2) + "%";
      track.appendChild(seg);
    }
    if (!lo) cell.appendChild(el("span", "missing", t("missingFigure", { id: str(o.ref) })));
    else if (o.ref_high && !hi) cell.appendChild(el("span", "missing", t("missingFigure", { id: str(o.ref_high) })));
    else cell.appendChild(el("span", "opt-measure-label", hi ? rangeText(lo, hi, true) : figText(lo, true)));
    if (isEstimate(lo) || isEstimate(hi)) cell.appendChild(estimateBadge());
    return cell;
  }

  // Options as cards (tech document), with the measure as a line.
  function optionCards(b, ctx) {
    var box = el("div", "options");
    arr(b.items).forEach(function (o) {
      if (!isObj(o)) return;
      var chosen = o.chosen === true;
      var col = el("div", "opt" + (chosen ? " is-chosen" : ""));
      var name = el("div", "opt-name");
      name.appendChild(richText(o.name, ctx));
      col.appendChild(name);
      if (chosen) {
        var tag = el("div", "opt-chosen");
        tag.appendChild(icon("check"));
        tag.appendChild(document.createTextNode(t("chosen")));
        col.appendChild(tag);
      }
      if (o.summary) { var s = el("div", "opt-summary"); s.appendChild(richText(o.summary, ctx)); col.appendChild(s); }
      [["pros", "plus", "opt-pro"], ["cons", "minus", "opt-con"]].forEach(function (k) {
        if (!o[k[0]]) return;
        var line = el("div", "opt-line " + k[2]);
        line.appendChild(icon(k[1]));
        var span = el("span");
        span.appendChild(richText(o[k[0]], ctx));
        line.appendChild(span);
        col.appendChild(line);
      });
      if (o.ref) {
        var m = el("div", "opt-line");
        m.appendChild(icon("clock"));
        var ms = el("span");
        if (b.measure) ms.appendChild(document.createTextNode(str(b.measure) + ": "));
        ms.appendChild(richText("{{" + str(o.ref) + "}}" + (o.ref_high ? " → {{" + str(o.ref_high) + "}}" : ""), ctx));
        m.appendChild(ms);
        col.appendChild(m);
      }
      box.appendChild(col);
    });
    return box;
  }

  function tlMark(kind) {
    var mark = svgEl("svg", { viewBox: "0 0 24 24", "aria-hidden": "true", focusable: "false", "class": "tl-mark" });
    if (kind === "decision") mark.appendChild(svgEl("path", { d: "M12 2.5 21.5 12 12 21.5 2.5 12z", "class": "tl-diamond" }));
    else mark.appendChild(svgEl("circle", { cx: 12, cy: 12, r: 7.5, "class": "tl-dot" + (kind === "first" ? " is-first" : "") }));
    return mark;
  }

  // Timeline, plain: horizontal points (also the tech document form).
  function timelinePlain(b, ctx) {
    var fig = el("figure", "timeline-wrap");
    addNote(fig, blockTitle(b));
    var ol = el("ol", "tl");
    arr(b.items).forEach(function (it) {
      if (!isObj(it)) return;
      var dec = !!it.decision;
      var li = el("li", "tl-item" + (dec ? " is-decision" : ""));
      li.appendChild(tlMark(dec ? "decision" : "dot"));
      var when = el("div", "tl-when");
      if (it.when) when.appendChild(richText(it.when, ctx)); else when.appendChild(gapBadge());
      li.appendChild(when);
      if (it.what) { var w = el("div", "tl-what"); w.appendChild(richText(it.what, ctx)); li.appendChild(w); }
      if (dec) {
        var d = el("div", "tl-decision");
        d.appendChild(icon("flag"));
        var span = el("span");
        // One line per "\n" (UI round 7): each metric stays with its threshold, and an operator before a
        // figure never wraps away from it.
        str(it.decision).split("\n").forEach(function (part) {
          var line = el("span", "tl-dec-line");
          line.appendChild(richText(part.trim().replace(/([≥≤<>=]) (?=\{\{)/g, "$1 "), ctx));
          span.appendChild(line);
        });
        d.appendChild(span);
        li.appendChild(d);
      }
      ol.appendChild(li);
    });
    fig.appendChild(ol);
    if (b.source) addNote(fig, sourceNote(b.source, [], ctx));
    return fig;
  }

  // Timeline as vertical steps (a slide's side column).
  function timelineSteps(b, ctx) {
    var fig = el("figure", "steps-wrap");
    addNote(fig, blockTitle(b));
    var ol = el("ol", "steps");
    arr(b.items).filter(isObj).forEach(function (it, i) {
      var dec = !!it.decision;
      var li = el("li", "step" + (dec ? " is-decision" : ""));
      li.appendChild(tlMark(dec ? "decision" : (i === 0 ? "first" : "dot")));
      var when = el("div", "step-when");
      if (it.when) when.appendChild(richText(it.when, ctx)); else when.appendChild(gapBadge());
      li.appendChild(when);
      if (it.what) { var w = el("div", "step-what"); w.appendChild(richText(it.what, ctx)); li.appendChild(w); }
      if (dec) { var d = el("div", "tl-decision"); d.appendChild(richText(it.decision, ctx)); li.appendChild(d); }
      ol.appendChild(li);
    });
    fig.appendChild(ol);
    if (b.source) addNote(fig, sourceNote(b.source, [], ctx));
    return fig;
  }

  function position(v) { var n = Number(v); return v !== null && v !== "" && isFinite(n) ? Math.round(n) : null; }
  function clamp(v, lo, hi) { return Math.min(hi, Math.max(lo, v)); }

  function ganttSpan(b, ctx) {
    var span = 0;
    if (b.span_ref) { var f = useFig(ctx, str(b.span_ref)); if (isNum(f)) span = Math.round(f.value); }
    if (!(span > 0)) {
      arr(b.lanes).forEach(function (ln) {
        if (isObj(ln)) arr(ln.bars).forEach(function (br) { if (isObj(br)) span = Math.max(span, position(br.to) || 0, position(br.from) || 0); });
      });
      arr(b.items).forEach(function (it) { if (isObj(it)) span = Math.max(span, position(it.at) || 0); });
    }
    return clamp(span || 1, 1, 60);
  }

  // Grid placement through custom properties, so the narrow layout can override it.
  function place(node, c1, c2, r1, r2) {
    node.style.setProperty("--c1", String(c1));
    node.style.setProperty("--c2", String(c2));
    node.style.setProperty("--r1", String(r1));
    node.style.setProperty("--r2", String(r2 || r1 + 1));
    return node;
  }

  function rangeLabel(axis, from, to) { return (axis ? axis + " " : "") + from + (to > from ? "–" + to : ""); }

  // Timeline as a Gantt chart: lanes of bars on an axis, decision diamonds.
  function timelineGantt(b, ctx) {
    var fig = el("figure", "gantt-wrap");
    addNote(fig, blockTitle(b));
    var lanes = arr(b.lanes).filter(isObj);
    var span = ganttSpan(b, ctx);
    var axis = str(b.axis_label);
    var grid = el("div", "gantt");
    grid.style.setProperty("--span", String(span));
    var marks = arr(b.items).filter(function (it) { return isObj(it) && position(it.at) !== null; });
    var msAt = marks.map(function (it) { return clamp(position(it.at), 1, span); });
    grid.appendChild(place(el("div", "g-axis-label", axis), 1, 2, 1));
    for (var i = 1; i <= span; i++) grid.appendChild(place(el("div", "g-tick", String(i)), i + 1, i + 2, 1));
    lanes.forEach(function (ln, li) {
      var row = li + 2;
      var emph = ln.emphasis === true;
      var lab = el("div", "g-lane" + (emph ? " is-emph" : ""));
      if (ln.ref) {
        var f = useFig(ctx, str(ln.ref));
        var n = f ? el("span", "g-lane-n", formatPlain(f)) : el("span", "g-lane-n missing", t("missingFigure", { id: str(ln.ref) }));
        if (f) n.setAttribute("data-figure", str(ln.ref));
        lab.appendChild(n);
        if (isEstimate(f)) lab.appendChild(estimateBadge());
      }
      if (ln.label) lab.appendChild(el("span", "g-lane-label", str(ln.label)));
      grid.appendChild(place(lab, 1, 2, row));
      arr(ln.bars).forEach(function (br) {
        if (!isObj(br)) return;
        var from = clamp(position(br.from) || 1, 1, span);
        var to = clamp(position(br.to) || from, from, span);
        var bar = el("div", "g-bar" + (br.emphasis === true ? " is-emph" : "") + (emph ? " in-emph" : ""));
        bar.appendChild(el("span", "g-range", rangeLabel(axis, from, to)));
        var tx = el("span", "g-text");
        if (br.text) tx.appendChild(richText(br.text, ctx)); else tx.appendChild(gapBadge());
        bar.appendChild(tx);
        if (br.gap) {
          bar.appendChild(gapBadge(str(br.gap)));
          if (ctx.shownGaps) ctx.shownGaps.push(str(br.gap));
        }
        // A decision line that falls inside the bar keeps clear of its copy: the copy starts after an early
        // line or ends before a late one (UI round 6).
        var cut = { left: 0, right: 0 };
        msAt.forEach(function (at) {
          if (at < from || at >= to) return;
          var frac = (at - from + 1) / (to - from + 1);
          if (frac <= 0.5) cut.left = Math.max(cut.left, frac);
          else cut.right = Math.max(cut.right, 1 - frac);
        });
        if (cut.left) { bar.className += " has-ms-left"; bar.style.setProperty("--ms-l", (cut.left * 100).toFixed(2) + "%"); }
        if (cut.right) { bar.className += " has-ms-right"; bar.style.setProperty("--ms-r", (cut.right * 100).toFixed(2) + "%"); }
        grid.appendChild(place(bar, from + 1, to + 2, row));
      });
    });
    var decRow = lanes.length + 2;
    marks.forEach(function (it, k) {
      var at = clamp(position(it.at), 1, span);
      var last = k === marks.length - 1;
      grid.appendChild(place(el("div", "g-mark"), at + 1, at + 2, 2, decRow));
      var line = at + 2; // the grid line at the end of position "at"
      var c1 = Math.max(2, line - 3);
      var c2 = Math.min(span + 2, line + 3);
      var dec = el("div", "g-dec" + (last ? " is-last" : "") + (c2 === line ? " at-end" : (line - 3 < 2 ? " at-start" : "")));
      var diamond = el("span", "g-diamond");
      diamond.style.left = (((line - c1) / (c2 - c1)) * 100).toFixed(2) + "%";
      dec.appendChild(diamond);
      var when = el("div", "g-when");
      if (it.when) when.appendChild(richText(it.when, ctx)); else when.appendChild(document.createTextNode(rangeLabel(axis, at, at)));
      dec.appendChild(when);
      if (it.what) { var w = el("div", "g-what"); w.appendChild(richText(it.what, ctx)); dec.appendChild(w); }
      if (it.decision) { var d = el("div", "g-decision"); d.appendChild(richText(it.decision, ctx)); dec.appendChild(d); }
      grid.appendChild(place(dec, c1, c2, decRow));
    });
    fig.appendChild(grid);
    addNote(fig, sourceNote(b.source, [], ctx));
    return fig;
  }

  // Gantt in the tech document: a table of lanes and periods, then the decision points.
  function timelineGanttDoc(b, ctx) {
    var box = el("div", "gantt-doc");
    var axis = str(b.axis_label);
    var span = ganttSpan(b, ctx);
    var rows = [];
    arr(b.lanes).filter(isObj).forEach(function (ln) {
      var who = str(ln.label) + (ln.ref ? " ({{" + str(ln.ref) + "}})" : "");
      arr(ln.bars).filter(isObj).forEach(function (br) {
        var from = clamp(position(br.from) || 1, 1, span);
        var to = clamp(position(br.to) || from, from, span);
        rows.push([who, rangeLabel("", from, to), str(br.text) + (br.gap ? " (" + t("gapField", { field: gapText(br.gap) }) + ")" : "")]);
      });
    });
    box.appendChild(table([t("colGroup"), axis || t("colWhen"), t("colWork")], rows, ctx));
    if (arr(b.items).length) box.appendChild(timelinePlain({ items: b.items, source: b.source }, ctx));
    return box;
  }

  // Gauge: a half dial split at a threshold (continue / stop).
  function meterGauge(b, ctx) {
    var fig = el("figure", "gauge");
    var th = useFig(ctx, str(b.threshold_ref));
    var mx = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
    var cur = b.ref ? useFig(ctx, str(b.ref)) : null;
    var tv = isNum(th) ? th.value : null;
    var max = isNum(mx) && mx.value > 0 ? mx.value : (tv !== null && tv > 0 ? tv * 2 : 0);
    var cx = 230, cy = 250, r = 180;
    var svg = svgEl("svg", { viewBox: "0 0 460 300", "class": "gauge-svg", role: "img" });
    svg.setAttribute("aria-label", [str(b.label), th ? t("threshold") + " " + figText(th, true) : "", str(b.note)].filter(Boolean).join(": "));
    var pt = function (p, rad) { var a = Math.PI * (1 - p); return [(cx + rad * Math.cos(a)).toFixed(1), (cy - rad * Math.sin(a)).toFixed(1)]; };
    var txt = function (p, rad, text, cls, size, anchor) {
      var q = pt(p, rad);
      var node = svgEl("text", { x: q[0], y: q[1], "text-anchor": anchor || "middle", "font-size": size, "class": cls });
      node.textContent = text;
      svg.appendChild(node);
    };
    if (tv !== null && max > 0) {
      var p = clamp(tv / max, 0, 1);
      var s = pt(0, r), m = pt(p, r), e = pt(1, r);
      svg.appendChild(svgEl("path", { d: "M" + s[0] + " " + s[1] + " A" + r + " " + r + " 0 0 1 " + m[0] + " " + m[1], "class": "gauge-ok" }));
      ["gauge-stop-edge", "gauge-stop"].forEach(function (cls) {
        svg.appendChild(svgEl("path", { d: "M" + m[0] + " " + m[1] + " A" + r + " " + r + " 0 0 1 " + e[0] + " " + e[1], "class": cls }));
      });
      var t1 = pt(p, r - 34), t2 = pt(p, r + 30);
      svg.appendChild(svgEl("line", { x1: t1[0], y1: t1[1], x2: t2[0], y2: t2[1], "class": "gauge-tick" }));
      var thText = figText(th, true);
      txt(p, r + 44, thText, "gauge-th", 16);
      // Zone names are a fixed two-item legend row below the dial and its end labels, mirrored about the
      // centre (left zone first: "name ■ | ■ name"), so no threshold position or label length can put them
      // on the arc or on each other (code review round 10 N1, N2). Each name keeps to its half: at most two
      // lines of 14 characters (the 22 px phone size), then "…"; the viewBox grows to hold the row.
      var rowY = cy + 64, rowH = 0;
      var zone = function (text, cls, side) {
        svg.appendChild(svgEl("rect", { x: side < 0 ? cx - 28 : cx + 14, y: rowY - 13, width: 14, height: 14, rx: 3, "class": cls.replace("zone", "key") }));
        var node = svgWrapText(svg, text, side < 0 ? cx - 34 : cx + 34, rowY, 14, 26, { "text-anchor": side < 0 ? "end" : "start", "font-size": 15, "class": cls });
        var lines = Array.prototype.filter.call(node.childNodes, function (c) { return c.nodeType === 1; }).length;
        if (lines > 1) rowH = Math.max(rowH, 26 * (lines - 1));
      };
      if (b.below) zone(str(b.below), "gauge-zone-ok", -1);
      if (b.above) zone(str(b.above), "gauge-zone-stop", 1);
      if (b.below || b.above) svg.setAttribute("viewBox", "0 0 460 " + (rowY + 12 + rowH));
      var zero = svgEl("text", { x: s[0], y: cy + 28, "text-anchor": "middle", "font-size": 14, "class": "gauge-end" });
      zero.textContent = "0";
      svg.appendChild(zero);
      if (mx) {
        var end = svgEl("text", { x: e[0], y: cy + 28, "text-anchor": "middle", "font-size": 14, "class": "gauge-end" });
        end.textContent = figText(mx, true);
        svg.appendChild(end);
      }
      if (isNum(cur)) {
        // A pointer at the dial's inner edge, so it never crosses the big number or the note.
        var now = clamp(cur.value / max, 0, 1), n1 = pt(now, r - 42), n2 = pt(now, r - 20);
        svg.appendChild(svgEl("line", { x1: n1[0], y1: n1[1], x2: n2[0], y2: n2[1], "class": "gauge-needle" }));
      }
      var bigText = "> " + figText(th, true);
      var big = svgEl("text", { x: cx, y: cy - 50, "text-anchor": "middle", "font-size": Math.min(56, Math.floor(380 / bigText.length)), "class": "gauge-big" });
      big.textContent = bigText;
      svg.appendChild(big);
      if (b.note) {
        var note = svgEl("text", { x: cx, y: cy - 16, "text-anchor": "middle", "font-size": 16, "class": "gauge-note" });
        note.textContent = str(b.note);
        svg.appendChild(note);
      }
      fig.appendChild(svg);
    } else {
      fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.threshold_ref) })));
    }
    if (b.max_ref && !mx) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.max_ref) })));
    if (b.ref && !cur) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.ref) })));
    if (b.label) fig.appendChild(el("figcaption", "gauge-label", str(b.label)));
    if (isEstimate(th) || isEstimate(mx) || isEstimate(cur)) fig.appendChild(estimateBadge());
    addNote(fig, sourceNote(b.source, [th, mx, cur], ctx));
    return fig;
  }

  // Gauge in the tech document: the threshold and the zones as a table.
  function meterGaugeDoc(b, ctx) {
    var id = "{{" + str(b.threshold_ref) + "}}";
    var rows = [[t("threshold"), id]];
    if (b.below) rows.push([str(b.below), "≤ " + id]);
    if (b.above) rows.push([str(b.above), "> " + id + (b.note ? " (" + str(b.note) + ")" : "")]);
    if (b.ref) rows.push([str(b.label) || t("colValue"), "{{" + str(b.ref) + "}}"]);
    var wrap = el("div", "gauge-doc");
    if (b.label) wrap.appendChild(el("div", "block-title", str(b.label)));
    wrap.appendChild(table([], rows, ctx));
    addNote(wrap, sourceNote(b.source, [figOf(str(b.threshold_ref))], ctx));
    return wrap;
  }

  // Donut: the share of ref in max_ref (or in 100 for a % figure).
  function meterDonut(b, ctx) {
    var fig = el("figure", "donut");
    var f = useFig(ctx, str(b.ref));
    var m = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
    var max = isNum(m) ? m.value : (f && str(f.unit) === "%" ? 100 : 0);
    var C = 2 * Math.PI * 84;
    var svg = svgEl("svg", { viewBox: "0 0 220 220", "class": "donut-svg", role: "img" });
    svg.appendChild(svgEl("circle", { cx: 110, cy: 110, r: 84, "class": "donut-track" }));
    var text = f ? (m && str(f.unit) === str(m.unit) ? formatPlain(f) + "/" + formatPlain(m) : figText(f, true)) : t("missingFigure", { id: str(b.ref) });
    if (isNum(f) && max > 0) {
      var pct = clamp(f.value / max, 0, 1);
      svg.appendChild(svgEl("circle", { cx: 110, cy: 110, r: 84, "class": "donut-arc", transform: "rotate(-90 110 110)", "stroke-dasharray": (pct * C).toFixed(1) + " " + C.toFixed(1) }));
    }
    var v = svgEl("text", { x: 110, y: 118, "text-anchor": "middle", "font-size": text.length > 6 ? 34 : 44, "class": "donut-value" });
    v.textContent = text;
    if (f) svg.appendChild(v);
    var short = str(b.label).length <= 18;
    if (b.label && short) {
      var lab = svgEl("text", { x: 110, y: 146, "text-anchor": "middle", "font-size": 14, "class": "donut-label" });
      lab.textContent = str(b.label);
      svg.appendChild(lab);
    }
    svg.setAttribute("aria-label", text + (b.label ? " " + str(b.label) : ""));
    fig.appendChild(svg);
    if (b.label && !short) fig.appendChild(el("figcaption", "gauge-label", str(b.label)));
    if (!f) fig.appendChild(el("p", "missing", text));
    if (b.max_ref && !m) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.max_ref) })));
    if (isEstimate(f) || isEstimate(m)) fig.appendChild(estimateBadge());
    addNote(fig, sourceNote(b.source, [f, m], ctx));
    return fig;
  }

  // Lists as cards (appendix assumptions).
  function listCards(b, ctx) {
    var box = el("div", "cards");
    box.appendChild(el("div", "block-label", str(b.title) || t("assumptionsTitle")));
    arr(b.items).forEach(function (it) {
      var o = isObj(it) ? it : { text: it };
      var card = el("div", "card");
      if (o.id || o.icon) {
        var head = el("div", "card-head");
        if (o.id) head.appendChild(el("span", "card-id", str(o.id)));
        if (o.icon) head.appendChild(icon(str(o.icon)));
        card.appendChild(head);
      }
      var tx = el("div", "card-text");
      tx.appendChild(richText(o.text, ctx));
      card.appendChild(tx);
      box.appendChild(card);
    });
    return box;
  }

  function questionCards(b, ctx) {
    var box = el("div", "cards");
    box.appendChild(el("div", "block-label", str(b.title) || t("openQuestions")));
    var items = arr(b.items).filter(isObj);
    items.filter(function (q) { return q.blocking === true; }).concat(items.filter(function (q) { return q.blocking !== true; })).forEach(function (q) {
      var card = el("div", "card is-q" + (q.blocking === true ? " is-blocking" : ""));
      var head = el("div", "card-head");
      head.appendChild(el("span", "card-id", str(q.id)));
      if (q.blocking === true) head.appendChild(el("span", "pill-block", t("blockingShort")));
      card.appendChild(head);
      var tx = el("div", "card-text");
      tx.appendChild(richText(q.text, ctx));
      card.appendChild(tx);
      var owner = el("div", "card-owner");
      owner.appendChild(icon("people"));
      if (q.owner) owner.appendChild(el("span", null, t("owner") + ": " + str(q.owner)));
      else owner.appendChild(gapBadge());
      card.appendChild(owner);
      box.appendChild(card);
    });
    return box;
  }

  function chips(b, ctx) {
    var ul = el("ul", "chips");
    arr(b.items).forEach(function (it) {
      var o = isObj(it) ? it : { text: it };
      var li = el("li", "chip");
      if (o.icon) li.appendChild(icon(str(o.icon)));
      var span = el("span");
      span.appendChild(richText(o.text, ctx));
      li.appendChild(span);
      ul.appendChild(li);
    });
    return ul;
  }

  function treeValue(k, ctx) {
    var box = el("span", "tree-value" + (k.ref ? " is-fig" : ""));
    if (k.ref && k.text) {
      // A node whose figure belongs to a driver (UI round 4): the driver and its figures on their own line,
      // "Tỷ lệ quay lại 18% → 24%", so the node's own label does not read as owning the percentage.
      var a = useFig(ctx, str(k.ref)), z = k.to_ref ? useFig(ctx, str(k.to_ref)) : null;
      box.className = "tree-value tree-driver";
      box.appendChild(richText(k.text, ctx));
      var fv = el("span", "tree-driver-fig", a ? figText(a, true) + (k.to_ref ? " → " + (z ? figText(z, true) : "?") : "") : "?");
      fv.setAttribute("data-figure", str(k.ref) + (k.to_ref ? " " + str(k.to_ref) : ""));
      box.appendChild(document.createTextNode(" "));
      box.appendChild(fv);
      if (!a || (k.to_ref && !z)) box.appendChild(el("span", "missing", t("missingFigure", { id: a ? str(k.to_ref) : str(k.ref) })));
      if (itemEstimate(k)) box.appendChild(estimateBadge());
    } else if (k.ref) {
      box.appendChild(itemValue(k, ctx, null, true));
      if (itemEstimate(k)) box.appendChild(estimateBadge());
    } else if (k.text) {
      box.appendChild(richText(k.text, ctx));
    } else {
      box.appendChild(gapBadge());
    }
    return box;
  }

  var BLOCKS = {
    text: function (b, ctx) {
      var p = el("p", "text");
      p.appendChild(richText(b.text, ctx));
      return p;
    },
    list: function (b, ctx) {
      var items = arr(b.items);
      if (ctx.role === "cards") return listCards(b, ctx);
      if (b.form === "chips" && ctx.role !== "doc") return chips(b, ctx);
      // In the tech document a list of numbered items (FR-001, SC-001...) reads best as a table.
      var node;
      if (ctx.role === "doc" && items.length && items.every(function (it) { return isObj(it) && it.id; })) {
        var rows = items.map(function (it) { return [str(it.id), str(it.text)]; });
        node = table([t("colId"), t("colText")], rows, ctx);
        var cells = node.querySelectorAll("tbody tr td:first-child");
        for (var i = 0; i < cells.length; i++) cells[i].className = "item-id";
      } else {
        var withIcons = items.some(function (it) { return isObj(it) && it.icon; });
        node = el(b.ordered ? "ol" : "ul", "list" + (withIcons ? " list-ico" : ""));
        items.forEach(function (it) {
          var li = el("li");
          var span = el("span");
          if (isObj(it)) {
            if (withIcons) li.appendChild(icon(str(it.icon)));
            if (it.id) span.appendChild(el("span", "item-id", str(it.id)));
            span.appendChild(richText(it.text, ctx));
          } else {
            if (withIcons) li.appendChild(icon("dot"));
            span.appendChild(richText(it, ctx));
          }
          li.appendChild(span);
          node.appendChild(li);
        });
      }
      if (!b.title) return node;
      var wrap = el("div", "list-block");
      wrap.appendChild(el("div", "block-title", str(b.title)));
      wrap.appendChild(node);
      return wrap;
    },
    figures: function (b, ctx) {
      var items = figItems(b);
      if (ctx.role === "doc") {
        var row = el("div", "nums nums-row");
        items.forEach(function (it) { row.appendChild(numTile(it, ctx, "sub")); });
        return row;
      }
      if (b.form === "all" && items.length > 1) return allConditions(items, ctx);
      var box = el("div", "nums");
      var rest = items;
      if (ctx.role === "hero" && items.length) {
        box.appendChild(heroNumber(items[0], ctx));
        rest = items.slice(1);
      }
      if (rest.length) {
        var tiles = el("div", "tiles");
        rest.forEach(function (it) { tiles.appendChild(metricTile(it, ctx)); });
        box.appendChild(tiles);
      }
      return box;
    },
    chart: function (b, ctx) {
      if (b.kind === "line") return lineChart(b, ctx);
      if (!b.kind || b.kind === "bar") return barChart(b, ctx);
      return fallbackBlock(b, ctx);
    },
    ratio: function (b, ctx) {
      var f = useFig(ctx, str(b.ref));
      var m = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
      var total = Math.round(Number(b.total));
      if (!(total >= 2 && total <= 10)) total = 5;
      var max = isNum(m) && m.value > 0 ? m.value : (f && str(f.unit) === "%" ? 100 : 0);
      var on = isNum(f) && max > 0 ? Math.round(clamp(f.value / max, 0, 1) * total) : -1;
      var fig = el("figure", "ratio");
      if (ctx.role !== "doc" && on >= 0) {
        var svg = svgEl("svg", { viewBox: "0 0 " + (total * 76 - 4) + " 120", "class": "ratio-svg", role: "img" });
        svg.setAttribute("aria-label", t("ratioOf", { n: on, total: total }) + (b.label ? ", " + str(b.label) : ""));
        for (var i = 0; i < total; i++) {
          var g = svgEl("g", { "class": i >= total - on ? "ratio-on" : "ratio-off", transform: "translate(" + (i * 76) + " 0)" });
          g.appendChild(svgEl("circle", { cx: 36, cy: 26, r: 20 }));
          g.appendChild(svgEl("path", { d: "M4 116c0-30 14-52 32-52s32 22 32 52z" }));
          svg.appendChild(g);
        }
        fig.appendChild(svg);
      }
      var head = el("div", "ratio-head");
      head.appendChild(figNode(ctx, str(b.ref), ctx.role === "doc" ? "fig-inline" : "ratio-value", true));
      if (b.label) { var lab = el("div", "ratio-label"); lab.appendChild(richText(b.label, ctx)); head.appendChild(lab); }
      fig.appendChild(head);
      if (b.max_ref && !m) fig.appendChild(el("p", "missing", t("missingFigure", { id: str(b.max_ref) })));
      if (isEstimate(f) || isEstimate(m)) fig.appendChild(estimateBadge());
      return fig;
    },
    compare: function (b, ctx) {
      var emph = b.emphasis === 0 ? 0 : 1;
      var sides = arr(b.sides).slice(0, 2);
      while (sides.length < 2) sides.push(null);
      if (ctx.role !== "doc" && b.form === "bars") return compareBars(b, ctx, sides, emph);
      if (ctx.role !== "doc" && b.form === "cards") return compareCards(b, ctx, sides, emph);
      return comparePlain(b, ctx, sides, emph);
    },
    options: function (b, ctx) {
      return ctx.role === "doc" ? optionCards(b, ctx) : optionRows(b, ctx);
    },
    timeline: function (b, ctx) {
      if (b.form === "gantt" && arr(b.lanes).length) return ctx.role === "doc" ? timelineGanttDoc(b, ctx) : timelineGantt(b, ctx);
      if (ctx.role !== "doc" && (b.form === "steps" || ctx.role === "aside")) return timelineSteps(b, ctx);
      return timelinePlain(b, ctx);
    },
    meter: function (b, ctx) {
      if (b.form === "gauge" && b.threshold_ref) return ctx.role === "doc" ? meterGaugeDoc(b, ctx) : meterGauge(b, ctx);
      if (b.form === "donut" && ctx.role !== "doc") return meterDonut(b, ctx);
      var fig = el("figure", "meter");
      var f = useFig(ctx, str(b.ref));
      var m = b.max_ref ? useFig(ctx, str(b.max_ref)) : null;
      var head = el("div", "meter-head");
      if (f) {
        var text = formatValue(f);
        if (m) text = (str(f.unit) === str(m.unit) ? formatPlain(f) : formatValue(f)) + " / " + formatValue(m);
        head.appendChild(el("span", "meter-value", text));
      } else {
        head.appendChild(el("span", "missing", t("missingFigure", { id: str(b.ref) })));
      }
      if (b.max_ref && !m) head.appendChild(el("span", "missing", t("missingFigure", { id: str(b.max_ref) })));
      if (b.label) head.appendChild(el("span", "meter-label", str(b.label)));
      fig.appendChild(head);
      var max = isNum(m) ? m.value : (f && str(f.unit) === "%" ? 100 : 0);
      if (isNum(f) && max > 0) {
        var pct = clamp((f.value / max) * 100, 0, 100);
        var svg = svgEl("svg", { viewBox: "0 0 100 6", preserveAspectRatio: "none", "aria-hidden": "true", focusable: "false", "class": "meter-svg" });
        svg.appendChild(svgEl("rect", { x: 0, y: 0, width: 100, height: 6, "class": "meter-track" }));
        svg.appendChild(svgEl("rect", { x: 0, y: 0, width: pct.toFixed(2), height: 6, "class": "meter-fill" }));
        fig.appendChild(svg);
      }
      if (isEstimate(f) || isEstimate(m)) fig.appendChild(estimateBadge());
      addNote(fig, sourceNote(b.source, [f, m], ctx));
      return fig;
    },
    tree: function (b, ctx) {
      var kids = arr(b.children).filter(isObj);
      if (ctx.role === "doc") {
        var wrap = el("div", "tree-doc");
        addNote(wrap, blockTitle(b, "block-title"));
        var ul = el("ul", "list");
        var li = el("li");
        li.appendChild(b.root ? el("strong", null, str(b.root)) : gapBadge());
        var sub = el("ul", "list");
        kids.forEach(function (k) {
          var item = el("li");
          item.appendChild(document.createTextNode(str(k.label) + ": "));
          item.appendChild(treeValue(k, ctx));
          sub.appendChild(item);
        });
        li.appendChild(sub);
        ul.appendChild(li);
        wrap.appendChild(ul);
        return wrap;
      }
      var fig = el("figure", "tree");
      addNote(fig, blockTitle(b));
      var root = el("div", "tree-root");
      if (b.root) root.appendChild(richText(b.root, ctx)); else root.appendChild(gapBadge());
      fig.appendChild(root);
      var row = el("div", "tree-kids");
      kids.forEach(function (k) {
        var node = el("div", "tree-node" + (k.highlight === true ? " is-hl" : ""));
        node.appendChild(el("div", "tree-label", str(k.label)));
        node.appendChild(treeValue(k, ctx));
        row.appendChild(node);
      });
      fig.appendChild(row);
      return fig;
    },
    journey: function (b, ctx) {
      var steps = arr(b.steps).map(str);
      var lanes = arr(b.lanes).filter(isObj);
      var cellOf = function (ln, i) {
        var c = arr(ln.cells)[i];
        return isObj(c) ? c : (typeof c === "string" ? { text: c } : null);
      };
      if (ctx.role === "doc") {
        var rows = lanes.map(function (ln) {
          return [str(ln.label)].concat(steps.map(function (s, i) { var c = cellOf(ln, i); return c && c.text ? str(c.text) : t("gap"); }));
        });
        return table([""].concat(steps), rows, ctx, journeyStepLabel);
      }
      var hl = typeof b.highlight === "number" ? b.highlight : -1;
      var n = Math.max(steps.length, 1);
      var fig = el("figure", "journey");
      var cols = ["var(--j-label)"];
      for (var i = 0; i < n; i++) { if (i) cols.push("var(--j-arrow)"); cols.push("minmax(0, 1fr)"); }
      fig.style.setProperty("--j-cols", cols.join(" "));
      fig.appendChild(el("div", "j-corner"));
      var labels = steps.map(function (s) { return journeyStepLabel(s, ctx); });
      labels.forEach(function (label, k) {
        if (k) fig.appendChild(el("div", "j-gap"));
        var step = el("div", "j-step" + (k === hl ? " is-hl" : ""));
        step.appendChild(label.cloneNode(true));
        fig.appendChild(step);
      });
      lanes.forEach(function (ln) {
        var emph = ln.emphasis === true;
        fig.appendChild(el("div", "j-lane" + (emph ? " is-emph" : ""), str(ln.label)));
        for (var k = 0; k < n; k++) {
          if (k) {
            var ar = el("div", "j-arrow" + (emph ? " is-emph" : ""));
            ar.appendChild(icon("arrow"));
            fig.appendChild(ar);
          }
          var o = cellOf(ln, k);
          var cell = el("div", "j-cell" + (emph ? " is-emph" : "") + (emph && k === hl ? " is-hl" : "") + (o && o.empty === true ? " is-empty" : ""));
          var step = el("span", "j-cell-step");
          if (labels[k]) step.appendChild(labels[k].cloneNode(true));
          cell.appendChild(step);
          if (!o || !o.text) {
            cell.appendChild(gapBadge());
          } else {
            var ic = el("span", "j-ico");
            ic.appendChild(icon(str(o.icon || "dot")));
            cell.appendChild(ic);
            var tx = el("span", "j-text");
            tx.appendChild(richText(o.text, ctx));
            cell.appendChild(tx);
          }
          fig.appendChild(cell);
        }
      });
      return fig;
    },
    callout: function (b, ctx) {
      if (ctx.role === "doc") {
        var p = el("p", "text");
        if (b.label) p.appendChild(el("strong", null, str(b.label) + ": "));
        if (b.text) p.appendChild(richText(b.text, ctx)); else p.appendChild(gapBadge());
        return p;
      }
      var box = el("div", "callout is-" + (b.tone === "risk" ? "risk" : "note") + (b.icon ? " has-ico" : ""));
      if (b.icon) box.appendChild(icon(str(b.icon), "callout-ico"));
      var body = el("div", "callout-body");
      if (b.label) body.appendChild(el("div", "callout-label", str(b.label)));
      var tx = el("div", "callout-text");
      if (b.text) tx.appendChild(richText(b.text, ctx)); else tx.appendChild(gapBadge());
      body.appendChild(tx);
      box.appendChild(body);
      return box;
    },
    controls: function (b, ctx) {
      var items = arr(b.items).map(function (it) { return isObj(it) ? it : (typeof it === "string" ? { text: it } : null); }).filter(Boolean);
      if (ctx.role === "doc") {
        var wrap = el("div", "controls-doc");
        addNote(wrap, blockTitle(b, "block-title"));
        var ol = el("ol", "list");
        items.forEach(function (it) {
          var li = el("li");
          li.appendChild(richText(it.text, ctx));
          if (it.note) { li.appendChild(document.createTextNode(" (")); li.appendChild(richText(it.note, ctx)); li.appendChild(document.createTextNode(")")); }
          ol.appendChild(li);
        });
        wrap.appendChild(ol);
        return wrap;
      }
      var box = el("div", "controls");
      if (b.title) box.appendChild(el("div", "block-label", str(b.title)));
      items.forEach(function (it, i) {
        var stop = it.stop === true;
        var card = el("div", "control" + (stop ? " is-stop" : ""));
        var mark = el("span", "control-mark");
        if (stop) mark.appendChild(icon("stop"));
        else if (it.icon) mark.appendChild(icon(str(it.icon)));
        else mark.appendChild(document.createTextNode(String(i + 1)));
        card.appendChild(mark);
        var body = el("div", "control-body");
        var tx = el("div", "control-text");
        tx.appendChild(richText(it.text, ctx));
        body.appendChild(tx);
        if (it.note) { var nt = el("div", "control-note"); nt.appendChild(richText(it.note, ctx)); body.appendChild(nt); }
        card.appendChild(body);
        box.appendChild(card);
      });
      return box;
    },
    deadline: function (b, ctx) {
      var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(str(b.date));
      if (ctx.role === "doc") {
        var p = el("p", "text");
        p.appendChild(el("strong", null, (str(b.label) || t("colWhen")) + ": "));
        if (m) p.appendChild(document.createTextNode(formatDate(str(b.date)))); else p.appendChild(gapBadge());
        if (b.note) { p.appendChild(document.createTextNode(" (")); p.appendChild(richText(b.note, ctx)); p.appendChild(document.createTextNode(")")); }
        return p;
      }
      var box = el("div", "deadline");
      if (m) {
        var cal = el("div", "cal");
        cal.setAttribute("role", "img");
        cal.setAttribute("aria-label", formatDate(str(b.date)));
        cal.appendChild(el("div", "cal-head", m[2] + "/" + m[1]));
        cal.appendChild(el("div", "cal-day", String(Number(m[3]))));
        box.appendChild(cal);
      } else {
        box.appendChild(gapBadge());
      }
      var body = el("div", "deadline-body");
      if (b.label) body.appendChild(el("div", "deadline-label", str(b.label)));
      if (b.note) { var nt = el("div", "deadline-note"); nt.appendChild(richText(b.note, ctx)); body.appendChild(nt); }
      box.appendChild(body);
      return box;
    },
    table: function (b, ctx) {
      var wrap = table(b.columns, b.rows, ctx);
      if (b.source) wrap.appendChild(el("div", "cap", t("source") + ": " + str(b.source)));
      return wrap;
    },
    stories: function (b, ctx) {
      var box = el("div", "stories");
      arr(b.items).forEach(function (s) {
        if (!isObj(s)) return;
        var art = el("article", "story");
        var h = el("h3", "story-title");
        if (s.priority) h.appendChild(el("span", "story-prio", str(s.priority)));
        var title = el("span");
        title.appendChild(richText(s.title, ctx));
        h.appendChild(title);
        art.appendChild(h);
        if (s.why) { var why = el("p", "story-why"); why.appendChild(richText(s.why, ctx)); art.appendChild(why); }
        var ol = el("ol", "scenarios");
        arr(s.scenarios).forEach(function (sc) {
          if (!isObj(sc)) return;
          var li = el("li");
          [["given", sc.given], ["when", sc.when], ["then", sc.then]].forEach(function (pair, i) {
            if (i) li.appendChild(document.createTextNode(" "));
            li.appendChild(el("strong", null, t(pair[0])));
            li.appendChild(document.createTextNode(" "));
            if (pair[1]) li.appendChild(richText(pair[1], ctx));
            else li.appendChild(gapBadge());
          });
          ol.appendChild(li);
        });
        if (ol.childNodes.length) art.appendChild(ol);
        box.appendChild(art);
      });
      return box;
    },
    defs: function (b, ctx) {
      var dl = el("dl", "defs");
      arr(b.items).forEach(function (it) {
        if (!isObj(it)) return;
        dl.appendChild(el("dt", null, str(it.term)));
        var dd = el("dd");
        if (it.meaning) dd.appendChild(richText(it.meaning, ctx));
        else dd.appendChild(gapBadge());
        dl.appendChild(dd);
      });
      return dl;
    },
    questions: function (b, ctx) {
      if (ctx.role === "cards") return questionCards(b, ctx);
      var box = el("div", "questions");
      [[true, "blocking"], [false, "nonBlocking"]].forEach(function (group) {
        var items = arr(b.items).filter(function (q) { return isObj(q) && (q.blocking === true) === group[0]; });
        box.appendChild(el("h3", "q-group" + (group[0] ? " blocking" : ""), t(group[1])));
        if (!items.length) { box.appendChild(el("p", "muted", t("noneBlocking"))); return; }
        var ul = el("ul", "list");
        items.forEach(function (q) {
          var li = el("li");
          if (q.id) li.appendChild(el("span", "item-id", str(q.id)));
          li.appendChild(richText(q.text, ctx));
          if (q.owner) li.appendChild(el("span", "q-owner", " (" + t("owner") + ": " + str(q.owner) + ")"));
          ul.appendChild(li);
        });
        box.appendChild(ul);
      });
      return box;
    },
    gap: function (b) {
      var p = el("p", "gap-line");
      p.appendChild(gapBadge(str(b.field)));
      return p;
    }
  };

  // Every block with a type is shown: a known type by its renderer, an unknown
  // one by the readable fallback (FR-014).
  function validBlocks(blocks) {
    return arr(blocks).filter(function (b) { return isObj(b) && typeof b.type === "string" && b.type !== ""; });
  }

  // Budget: a block draws at most MAX_ITEMS entries of any list and at most
  // MAX_DEPTH levels; the block then says the rest is in the data file.
  var MAX_ITEMS = 200;
  var MAX_DEPTH = 64;
  function capLists(value, state, depth) {
    if (depth > MAX_DEPTH) { state.cut = true; return null; }
    if (Array.isArray(value)) {
      if (value.length > MAX_ITEMS) state.cut = true;
      return value.slice(0, MAX_ITEMS).map(function (v) { return capLists(v, state, depth + 1); });
    }
    if (isObj(value)) {
      var out = {};
      for (var k in value) {
        if (hasOwn.call(value, k) && k !== "__proto__" && k !== "constructor" && k !== "prototype") out[k] = capLists(value[k], state, depth + 1);
      }
      return out;
    }
    return value;
  }

  function renderBlock(b, ctx) {
    var state = { cut: false };
    var blk = capLists(b, state, 0);
    var node = hasOwn.call(BLOCKS, blk.type) ? BLOCKS[blk.type](blk, ctx) : fallbackBlock(blk, ctx);
    if (node && state.cut) node.appendChild(el("p", "missing", t("truncated", { n: MAX_ITEMS })));
    return node;
  }

  function renderBlocks(blocks, ctx) {
    var frag = document.createDocumentFragment();
    validBlocks(blocks).forEach(function (b) {
      var node = renderBlock(b, ctx);
      if (node) frag.appendChild(node);
    });
    return frag;
  }

  function frameworksLine(list, ctx, short) {
    var items = arr(list).map(function (fw) {
      return typeof fw === "string" ? { name: fw } : (isObj(fw) ? fw : null);
    }).filter(function (fw) { return fw && (fw.name || fw.id); });
    if (!items.length) return null;
    var p = el("p", "frameworks");
    p.appendChild(el("span", "line-label", t(short ? "frameworksShort" : "frameworks") + ": "));
    items.forEach(function (fw, i) {
      if (i) p.appendChild(document.createTextNode("; "));
      p.appendChild(document.createTextNode(str(fw.name || fw.id)));
      if (fw.result) {
        p.appendChild(document.createTextNode(" ("));
        p.appendChild(richText(fw.result, ctx));
        p.appendChild(document.createTextNode(")"));
      }
    });
    return p;
  }

  function basedOn(fields) {
    var list = arr(fields).map(str).filter(Boolean);
    if (!list.length) return null;
    var p = el("p", "based-on");
    p.appendChild(el("span", "line-label", t("basedOn") + ": "));
    p.appendChild(document.createTextNode(list.join(", ")));
    return p;
  }

  function headerMeta(target) {
    if (readError) { target.appendChild(el("p", "notice bad", t("readError"))); return; }
    if (idea.version) target.appendChild(el("p", "meta", t("version", { date: formatDate(str(idea.version)) })));
    if (idea.draft === true) target.appendChild(el("p", "notice draft", t("draft")));
    var est = el("p", "notice");
    if (estimatePending) { est.appendChild(estimateBadge()); est.appendChild(document.createTextNode(" ")); }
    est.appendChild(document.createTextNode(estimatePending ? t("estimatePending") : t("estimateDone")));
    target.appendChild(est);
    var links = isObj(data.links) ? data.links : {};
    var ul = el("ul", "links");
    ["board_artifact", "tech_artifact", "slides", "docs"].forEach(function (key) {
      var href = links[key];
      if (typeof href === "string" && /^https:/i.test(href) && safeHref(href)) {
        var li = el("li");
        li.appendChild(link(t("link_" + key), href));
        ul.appendChild(li);
      }
    });
    if (ul.childNodes.length) {
      var wrap = el("div", "links-box");
      wrap.appendChild(el("span", "links-title", t("links") + ":"));
      wrap.appendChild(ul);
      target.appendChild(wrap);
    }
  }

  // A field listed for several slides or sections shows once, with every place it belongs to (each once).
  function gapGroups() {
    var groups = [];
    var byField = {};
    GAPS.forEach(function (g) {
      var key = "k" + str(g.field);
      if (!hasOwn.call(byField, key)) { byField[key] = { g: g, at: [] }; groups.push(byField[key]); }
      byField[key].at.push(g);
    });
    function gapPlace(g) {
      if (g.slide !== undefined) return String(g.slide) === "appendix" ? t("appendix") : t("page", { n: str(g.slide) });
      if (g.section !== undefined) {
        var key = "sec_" + str(g.section).replace(/-/g, "_");
        return hasOwn.call(L, key) ? t(key) : str(g.section);
      }
      return "";
    }
    // Every gap names where it shows, even in one place, so the appendix row points to its page (UI round 6).
    groups.forEach(function (grp) {
      grp.places = grp.at.map(gapPlace).filter(function (p, i, all) { return p && all.indexOf(p) === i; });
    });
    return groups;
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
  // ---- End of shared renderer ----
