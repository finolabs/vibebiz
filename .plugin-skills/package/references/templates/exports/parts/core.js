  // vibebiz part: core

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
      notTechReviewed: "Chưa qua kỹ thuật thẩm định",
      estimateKey: "Ước tính chưa thẩm định",
      measured: "Số đo thực tế",
      assumed: "Giả định",
      confirmed: "Người dùng xác nhận",
      projected: "Dự phóng",
      kindMeasured: "đo thực tế",
      kindAssumed: "giả định",
      kindConfirmed: "người dùng xác nhận",
      kindProjected: "dự phóng",
      basis: "Cơ sở",
      listedTitle: "Số giả định và dự phóng",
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
      colName: "Tên và mã",
      colValue: "Giá trị",
      colKind: "Loại",
      ledgerAllMeasured: "Mọi số trong bảng là số đo thực tế.",
      ledgerAllAssumed: "Mọi số trong bảng là giả định.",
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
      deckPage: "Trang {n} của bản trình bày",
      slideOf: "{n} / {total}",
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
      reviewRoles: "Đã làm được gì|Kết quả so với mốc so sánh|Tổng đầu tư|Hiệu quả thu về|Điều được, điều chưa được|Kế hoạch kỳ tới|Chi phí kỳ tới|Dấu hiệu cần xem lại|Đề xuất",
      periodRange: "Tháng {a} đến tháng {b}",
      monthYear: "{m}/{y}",
      realUntil: "Số liệu thực tế tính đến {date}.",
      traceTitle: "Nguồn của từng trang",
      traceHeadline: "Mọi trang và mọi con số đều truy được về hồ sơ ý tưởng",
      traceSlide: "Trang",
      deckTitle: "Trình ban lãnh đạo",
      coverTitle: "Bìa",
      versionLabel: "Phiên bản",
      coverEstimates: "Số ước tính trong deck",
      techReviewed: "Đã qua đội kỹ thuật",
      closingSection: "Trang kết",
      closingNoActions: "Quyết định này không cần việc tiếp theo.",
      colAction: "Việc tiếp theo",
      colOwner: "Người làm",
      colDue: "Hạn",
      prdTitle: "Tài liệu yêu cầu cho đội kỹ thuật",
      contents: "Mục lục",
      snapshot: "Bàn giao cho đội kỹ thuật",
      snapshotNote: "Tệp {file} dùng được với Spec Kit, nằm trong thư mục ý tưởng cùng tài liệu này.",
      colQuestion: "Câu hỏi",
      colProgress: "Tiến độ",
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
      appFrameworks: "Khung đã dùng",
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
      nonBlockingShort: "Không chặn tiến độ",
      qCount: "{n} câu hỏi",
      answerBy: "hạn trả lời",
      answerByDate: "trả lời trước {date}",
      sequenceNext: "Sau đó: ",
      perHundred: "{n} trên 100",
      monthN: "Tháng {n}",
      monthsInRow: "{n} tháng liền",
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
      estimateKey: "Estimate, not tech-reviewed",
      measured: "Measured",
      assumed: "Assumed",
      confirmed: "Confirmed by the user",
      projected: "Projected",
      kindMeasured: "measured",
      kindAssumed: "assumed",
      kindConfirmed: "confirmed by the user",
      kindProjected: "projected",
      basis: "Basis",
      listedTitle: "Assumed and projected figures",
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
      colName: "Name and ID",
      colValue: "Value",
      colKind: "Type",
      ledgerAllMeasured: "Every figure in the table is measured.",
      ledgerAllAssumed: "Every figure in the table is assumed.",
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
      deckPage: "Slide {n} of the deck",
      slideOf: "{n} / {total}",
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
      reviewRoles: "What was delivered|Result against the comparison|Total investment|Return|What worked, what did not|Next period's plan|Next period's cost|When to look again|Proposal",
      periodRange: "{a} to {b}",
      monthYear: "{m} {y}",
      realUntil: "Figures are actual up to {date}.",
      months: "January February March April May June July August September October November December",
      traceTitle: "Where each slide comes from",
      traceHeadline: "Every slide and every figure traces back to the idea folder",
      traceSlide: "Slide",
      deckTitle: "Board presentation",
      coverTitle: "Cover",
      versionLabel: "Version",
      coverEstimates: "Estimates in this deck",
      techReviewed: "Reviewed by the tech team",
      closingSection: "Closing",
      closingNoActions: "This decision needs no follow-up action.",
      colAction: "Next action",
      colOwner: "Owner",
      colDue: "Due",
      prdTitle: "Requirements for the tech team",
      contents: "Contents",
      snapshot: "Handover to the tech team",
      snapshotNote: "The Spec Kit-compatible file {file} sits in the idea folder with this document.",
      colQuestion: "Question",
      colProgress: "Progress",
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
      appFrameworks: "Frameworks used",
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
      nonBlockingShort: "Not blocking",
      qCount: "Questions: {n}",
      answerBy: "answer-by date",
      answerByDate: "answer by {date}",
      sequenceNext: "Then: ",
      perHundred: "{n} in 100",
      monthN: "Month {n}",
      monthsInRow: "{n} months in a row",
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
  // A gap inside a chart (D5): the dashed ring of the text form, set before a label of `size` px drawn at
  // (x, y) with the given anchor; the words stay in the gap ink.
  function svgGapRing(svg, x, y, size, anchor, text) {
    var w = String(text).length * size * 0.55;
    var r = size * 0.42;
    var start = anchor === "middle" ? x - w / 2 : (anchor === "end" ? x - w : x);
    var ring = svgEl("circle", { cx: (start - r - size * 0.35).toFixed(1), cy: (y - size * 0.35).toFixed(1), r: r.toFixed(1), "class": "vb-gap-ring" });
    ring.setAttribute("aria-hidden", "true");
    svg.appendChild(ring);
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
    var sep = function () { if (any) parent.appendChild(document.createTextNode("; ")); any = true; };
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

  // A stored export link (core/drive-workspace.md "Stored addresses are data too"): https on claude.ai,
  // docs.google.com or drive.google.com, with no user, password or port; any other address is left out.
  var LINK_HOSTS = ["claude.ai", "docs.google.com", "drive.google.com"];
  function storedAddress(href) {
    var m = safeHref(href) && /^https:\/\/([^\/?#]*)(?:[\/?#]|$)/i.exec(href);
    return m && LINK_HOSTS.indexOf(m[1].toLowerCase()) >= 0 ? href : null;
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

  // not-applicable: the package has no tech document (spec 011), so nothing speaks of a tech review.
  var techOff = idea.estimate_status === "not-applicable";
  var estimatePending = !techOff && idea.estimate_status !== "tech-reviewed";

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
  var EVERY_DIGIT = false; // the working page sets it, so a small correction is visible
  function digits(v) { return String(Math.abs(v)).replace(/e.*$/, "").replace(".", "").replace(/^0+/, "").length || 1; }
  function figFormat(v, places) { return EVERY_DIGIT ? { maximumSignificantDigits: digits(v) } : { maximumFractionDigits: places }; } // v: the stored value, also for a scaled number
  // A number the page works out from stored ones. `was` is how the board and tech views do it. Where every digit
  // shows, the stored decimals are added exactly; null ("—") when no number holds exactly the digits of the sum.
  function calc(vals, was) {
    if (!EVERY_DIGIT) return was;
    if (vals.length === 1) return vals[0];
    if (typeof BigInt !== "function") return null;
    var parts = vals.map(decimal);
    var e = Math.min.apply(null, parts.map(function (p) { return p.e; }));
    var sum = String(parts.reduce(function (s, p) { return s + BigInt(p.n + "0".repeat(p.e - e)); }, BigInt(0)));
    var n = Number(sum + "e" + e), back = decimal(n);
    if (!back) return null;
    var low = Math.min(e, back.e);
    return BigInt(sum + "0".repeat(e - low)) === BigInt(back.n + "0".repeat(back.e - low)) ? n : null;
  }
  function decimal(v) { // 1.5e-7 as { n: "15", e: -8 }
    var m = /^(-?\d+)(?:\.(\d+))?(?:e([+-]\d+))?$/.exec(String(v));
    return m && { n: m[1] + (m[2] || ""), e: (+m[3] || 0) - (m[2] || "").length };
  }
  function formatPlain(f) {
    var v = f.value;
    if (typeof v === "number" && isFinite(v)) {
      try { return v.toLocaleString(isVi ? "vi-VN" : lang, f.inferred && EVERY_DIGIT ? { maximumSignificantDigits: 15 } : figFormat(v, 3)); } catch (e) { return String(v); }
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
    if (short && isNum(f) && Math.abs(v) >= 1e6 && unit !== "%" && !(EVERY_DIGIT && digits(v) > 15)) { // dividing would lose the last digits
      var big = Math.abs(v) >= 1e9;
      var n = v / (big ? 1e9 : 1e6);
      try { num = n.toLocaleString(isVi ? "vi-VN" : lang, figFormat(v, 1)); } catch (e) { num = String(Math.round(n * 10) / 10); }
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

  function estimateBadge() { return el("span", "badge-est", t("notTechReviewed")); }
  // The footer key for the estimate mark: a hatched swatch and what it means.
  function estimateKey() {
    var key = el("span", "est-key");
    var sw = el("i", "est-sw");
    sw.setAttribute("aria-hidden", "true");
    key.appendChild(sw);
    key.appendChild(document.createTextNode(t("estimateKey")));
    return key;
  }

  function kindText(f) {
    if (f.label === "measured") return el("span", null, t("kindMeasured"));
    if (f.label === "assumed") return el("span", null, t("kindAssumed"));
    if (f.label === "confirmed") return el("span", null, t("kindConfirmed"));
    if (f.label === "projected") return el("span", null, t("kindProjected"));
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

  // The text after a figure token without the words that write its unit again: the figure prints the unit
  // itself ("{{N-14}} tuần thử" with the unit "tuần thử nhỏ"). Only a certain repeat right after the token
  // goes: the whole unit, its last two or more words, or its first words. A first part that ends in a link
  // word ("per month" after "per store") or a lone first word that more words follow ("khách mới" after
  // "khách hỏi") may carry its own meaning and stays; the package check reports the lone word.
  var UNIT_LINKS = " mỗi mọi từng trên theo per a an each every of ";
  function afterFigure(f, rest) {
    var unit = f ? str(f.unit).toLowerCase().split(/\s+/).filter(Boolean) : [];
    var text = rest.replace(/^\s+/, "");
    var low = text.toLowerCase();
    function starts(head) {
      var next = low.charAt(head.length);
      return low.indexOf(head) === 0 && next.toUpperCase() === next && !/\d/.test(next);
    }
    for (var n = unit.length; n > 0; n--) {
      var head = unit.slice(0, n).join(" ");
      var certain = n === unit.length || (UNIT_LINKS.indexOf(" " + unit[n - 1] + " ") < 0 &&
        (n > 1 || /^\s*([.,;:()!?]|$)/.test(text.slice(head.length))));
      if (certain && starts(head)) return text.slice(head.length);
      var tail = unit.slice(-n).join(" ");
      if (n > 1 && starts(tail)) return text.slice(tail.length);
    }
    return rest;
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
      s = s.slice(0, re.lastIndex) + afterFigure(figOf(m[1]), s.slice(re.lastIndex));
      last = re.lastIndex;
    }
    if (last < s.length) frag.appendChild(document.createTextNode(s.slice(last)));
    return frag;
  }

  // Plain text for SVG labels: each {{id}} becomes its short value, the figure
  // is recorded for the footer sources and pushed to figs for the estimate badge.
  function resolveTokens(text, ctx, figs, full) {
    return str(text).replace(/\{\{([A-Za-z0-9._-]+)\}\}([^{]*)/g, function (m, id, rest) {
      var f = useFig(ctx, id);
      if (figs) figs.push(f);
      return (f ? figText(f, !full) : t("missingFigure", { id: id })) + afterFigure(f, rest);
    });
  }

  // A signed change for display: "+18 điểm %" between two % figures (percentage
  // points, never "%"), otherwise "-340 triệu đ".
  function deltaText(v, unit, short) {
    var u = str(unit);
    var p = figParts({ value: Math.abs(v), unit: u === "%" ? "" : u }, short);
    var body = (p.rest ? p.num + " " + p.rest : p.num) + (u === "%" ? " " + t("pctPoints") : "");
    return (v > 0 ? "+" : (v < 0 ? "-" : "")) + body;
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

  // One compact line: every figure used, grouped by source, period and kind. With sourcesOnly (a board
  // slide's footer) each source is named once; period and kind stay with each figure on the slide.
  // A figure's source as the footer names it (spec 009 US7): its publication when it has one, so the
  // sources from one publication are named once with their locators after it; otherwise its source.
  function pubOf(f) { return str(f.publication).trim() ? str(f.publication) : ""; }
  function srcName(f) { return pubOf(f) || str(f.source); }
  function srcText(name, locs) { return locs.length ? name + " (" + locs.join(", ") + ")" : name; }
  function addLocator(locs, f) {
    var loc = pubOf(f) ? str(f.locator).trim() : "";
    if (loc && locs.indexOf(loc) < 0) locs.push(loc);
  }

  function sourcesLine(ctx, sourcesOnly) {
    var extra = arr(ctx.sources).filter(function (src) {
      return !ctx.refs.some(function (id) { var f = figOf(id); return f && (str(f.source) === src || srcName(f) === src); });
    });
    if (!ctx.refs.length && !extra.length) return null;
    if (sourcesOnly) {
      var names = [];
      var locsOf = Object.create(null);
      var lost = [];
      var noSrc = false;
      ctx.refs.forEach(function (id) {
        var f = hasOwn.call(FIG, id) ? FIG[id] : null;
        if (!f) { if (lost.indexOf(id) < 0) lost.push(id); return; }
        var name = srcName(f);
        if (!name.trim()) { noSrc = true; return; }
        if (names.indexOf(name) < 0) { names.push(name); locsOf[name] = []; }
        addLocator(locsOf[name], f);
      });
      extra.forEach(function (src) {
        if (str(src).trim() && names.indexOf(str(src)) < 0) { names.push(str(src)); locsOf[str(src)] = []; }
      });
      var q = el("p", "sources");
      q.appendChild(el("span", "line-label", t("source") + ": "));
      var n = 0;
      function sep() { if (n++) q.appendChild(document.createTextNode("; ")); }
      names.forEach(function (name) { sep(); q.appendChild(document.createTextNode(srcText(name, locsOf[name]))); });
      if (noSrc) { sep(); q.appendChild(el("span", "missing", t("noSource"))); }
      lost.forEach(function (id) { sep(); q.appendChild(el("span", "missing", t("missingFigure", { id: id }))); });
      return q;
    }
    var groups = [];
    var byKey = {};
    var missing = [];
    ctx.refs.forEach(function (id) {
      var f = hasOwn.call(FIG, id) ? FIG[id] : null;
      if (!f) { missing.push(id); return; }
      // One entry per source and kind; the periods of its figures are listed together.
      var key = srcName(f) + "\u0001" + str(f.label);
      if (!hasOwn.call(byKey, key)) { byKey[key] = { f: f, periods: [], locs: [] }; groups.push(byKey[key]); }
      addLocator(byKey[key].locs, f);
      var per = str(f.period);
      if (byKey[key].periods.indexOf(per) < 0) byKey[key].periods.push(per);
    });
    var p = el("p", "sources");
    p.appendChild(el("span", "line-label", t("source") + ": "));
    groups.forEach(function (g, i) {
      var f = g.f;
      if (i) p.appendChild(document.createTextNode("; "));
      p.appendChild(srcName(f) ? document.createTextNode(srcText(srcName(f), g.locs)) : el("span", "missing", t("noSource")));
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

  // ---- Part 1 chart kit (spec 009 T020-T022, v4 part 1 mocks) ----
  // A board plot is one SVG in design px (1 unit = 1 px of the 1280 x 720 slide at --u), as wide as the column
  // the frame gives the block (ctx.w) and never wider; text in it keeps the mock's roles (value 16/600,
  // label 16, tick 12, note 14). Above it the block head: its name 18/24 700, then one quiet line with the
  // unit and period stated once, so marks carry bare numbers ("%" stays on the number).
  // Plot height budget in design px: the content box (344) less the block head (64), or less again when other
  // blocks sit under the plot.
  function vcRoom(ctx) { return [280, 216, 168][Math.min(2, ctx.short || 0)]; }
  function vcWidth(ctx) { return ctx.w || (ctx.wide ? 1152 : (ctx.role === "aside" ? 384 : 704)); }
  function vcSvg(W, H, label) {
    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "vc", role: "img", style: "--vc-w: " + W });
    if (label) svg.setAttribute("aria-label", label);
    return svg;
  }
  function vcT(parent, x, y, cls, text, anchor) {
    var a = { x: (+x).toFixed(1), y: (+y).toFixed(1), "class": cls };
    if (anchor && anchor !== "start") a["text-anchor"] = anchor;
    var n = svgEl("text", a);
    n.textContent = str(text);
    parent.appendChild(n);
    return n;
  }
  // Width of a short label at `size`, from its character count (no layout pass in the renderer).
  function vcTW(text, size, bold) {
    var s = str(text), w = 0;
    for (var i = 0; i < s.length; i++) w += /[0-9]/.test(s[i]) ? 0.6 : (s[i] === " " ? 0.28 : (bold ? 0.53 : 0.5));
    return w * size;
  }
  // A white backing under a label that sits on a line.
  function vcBack(parent, x, y, w, h) { parent.appendChild(svgEl("rect", { x: (+x).toFixed(1), y: (+y).toFixed(1), width: (+w).toFixed(1), height: h, "class": "vc-bk" })); }
  var vcSeq = 0;
  // `on`: the mark on a dark fill (a value written inside a column), surface stripes on no ground.
  function vcHatchId(svg, on) {
    var key = on ? "__hzOn" : "__hz";
    if (svg[key]) return svg[key];
    var id = "vc-hz-" + String(++vcSeq);
    var pat = svgEl("pattern", { id: id, width: 5, height: 5, patternUnits: "userSpaceOnUse", patternTransform: "rotate(45)" });
    if (!on) pat.appendChild(svgEl("rect", { width: 5, height: 5, "class": "vc-hz-bg" }));
    pat.appendChild(svgEl("rect", { width: 2, height: 5, "class": on ? "vc-hz-on" : "vc-hz-ink" }));
    svg.insertBefore(pat, svg.firstChild);
    svg[key] = id;
    return id;
  }
  // The estimate mark (FR-006) under a value whose baseline is y: a hatched strip 5 px under the number.
  function vcHz(parent, svg, x, y, w, anchor, on) {
    var x0 = anchor === "middle" ? x - w / 2 : (anchor === "end" ? x - w : x);
    parent.appendChild(svgEl("rect", { x: x0.toFixed(1), y: (y + 4).toFixed(1), width: Math.max(12, w).toFixed(1), height: 5, rx: 1,
      fill: "url(#" + vcHatchId(svg, on) + ")", "class": "vc-hz" }));
  }
  // An estimate drawn inside a plot still puts the key in the footer: the frame finds this hidden badge.
  function vcEstFlag(fig) { fig.appendChild(el("span", "badge-est vc-est-flag", t("notTechReviewed"))); }
  // A value bar from the baseline, fully rounded at its free end and square on the baseline.
  function vcBar(x, y, w, h, dir, r) {
    var rr = Math.max(0, Math.min(r === undefined ? 8 : r, w / 2, h / 2));
    if (dir === "right") return "M" + x + " " + y + "H" + (x + w - rr) + "a" + rr + " " + rr + " 0 0 1 " + rr + " " + rr + "V" + (y + h - rr) + "a" + rr + " " + rr + " 0 0 1 " + (-rr) + " " + rr + "H" + x + "Z";
    if (dir === "down") return "M" + x + " " + y + "V" + (y + h - rr) + "a" + rr + " " + rr + " 0 0 0 " + rr + " " + rr + "H" + (x + w - rr) + "a" + rr + " " + rr + " 0 0 0 " + rr + " " + (-rr) + "V" + y + "Z";
    // up: y is the top of the bar, y + h its baseline
    return "M" + x + " " + (y + h) + "V" + (y + rr) + "a" + rr + " " + rr + " 0 0 1 " + rr + " " + (-rr) + "H" + (x + w - rr) + "a" + rr + " " + rr + " 0 0 1 " + rr + " " + rr + "V" + (y + h) + "Z";
  }
  function vcPath(parent, d, cls) { var p = svgEl("path", { d: d, "class": cls }); parent.appendChild(p); return p; }
  function vcLine(parent, x1, y1, x2, y2, cls) {
    var l = svgEl("line", { x1: (+x1).toFixed(1), y1: (+y1).toFixed(1), x2: (+x2).toFixed(1), y2: (+y2).toFixed(1), "class": cls });
    parent.appendChild(l);
    return l;
  }
  // The gap form inside a plot (D5): a dashed ring, then the words in the gap ink.
  function vcGap(parent, x, y, field, ctx) {
    var f = typeof field === "string" ? field : "";
    if (f && ctx && ctx.shownGaps && ctx.shownGaps.indexOf(f) < 0) ctx.shownGaps.push(f);
    parent.appendChild(svgEl("circle", { cx: (x + 7).toFixed(1), cy: (y - 5).toFixed(1), r: 7, "class": "vc-gapr", "aria-hidden": "true" }));
    return vcT(parent, x + 22, y, "vc-gt", f ? t("gapField", { field: gapText(f) }) : t("gap"));
  }
  // The unit shared by every figure, or null when they differ (then each mark keeps its own unit).
  function vcUnit(figs) {
    var u = null, ok = true;
    figs.forEach(function (f) {
      if (!isNum(f)) return;
      var r = figParts(f, true).rest;
      if (u === null) u = r; else if (u !== r) ok = false;
    });
    return ok ? u : null;
  }
  function vcNum(f, unit) {
    if (!isNum(f)) return "";
    var p = figParts(f, true);
    return unit !== null && unit !== undefined && p.rest === unit ? p.num : figText(f, true);
  }
  function vcPeriods(figs, fallback) {
    var seen = [];
    figs.forEach(function (f) { if (f && f.period && seen.indexOf(str(f.period)) < 0) seen.push(str(f.period)); });
    if (!seen.length && fallback) seen.push(str(fallback));
    // A run of more than two periods (monthly points) reads as its first and last.
    if (seen.length > 2) seen = [seen[0] + (isVi ? " đến " : " to ") + seen[seen.length - 1]];
    return seen;
  }
  // Block head: name, then "Unit; period" (either may be absent; nothing is drawn for an empty line).
  function vcHead(fig, b, unit, figs, extra) {
    if (b.title) fig.appendChild(el("p", "vc-h", str(b.title)));
    var parts = [];
    if (unit) parts.push(unit.charAt(0).toLocaleUpperCase() + unit.slice(1));
    var per = vcPeriods(figs || [], b.period);
    if (per.length) parts.push(per.join(", "));
    if (extra) parts.push(extra);
    if (parts.length) fig.appendChild(el("p", "vc-u", parts.join("; ")));
  }
  // A legend on the slide (2a carry-over): a plain mark and its words, never a pill.
  function vcKey(entries) {
    var row = el("p", "vc-key");
    entries.forEach(function (e) {
      var item = el("span", "vc-key-item");
      var sw = el("i", "vc-sw " + e[0]);
      sw.setAttribute("aria-hidden", "true");
      item.appendChild(sw);
      item.appendChild(document.createTextNode(e[1]));
      row.appendChild(item);
    });
    return row;
  }
  // A key for the slide's footer (spec 009 frame): the board moves it into the one-line footer after the
  // sources, once per slide; any other view keeps it under the figure.
  function footKey(fig, entries) {
    if (!entries.length) return;
    var row = vcKey(entries);
    row.className += " vb-foot-key";
    fig.appendChild(row);
  }
  // A label wrapped on words to lines of at most `max` characters, never cut; returns the line count.
  function vcLines(text, max) {
    var words = str(text).trim().split(/\s+/), lines = [], cur = "";
    words.forEach(function (w) {
      if (cur && (cur + " " + w).length > max) { lines.push(cur); cur = w; } else cur = cur ? cur + " " + w : w;
    });
    if (cur) lines.push(cur);
    return lines;
  }
  function vcWrap(parent, text, x, y, max, lh, cls, anchor) {
    var lines = vcLines(text, max);
    var a = { x: (+x).toFixed(1), y: (+y).toFixed(1), "class": cls };
    if (anchor && anchor !== "start") a["text-anchor"] = anchor;
    var n = svgEl("text", a);
    lines.forEach(function (ln, i) {
      var ts = svgEl("tspan", { x: (+x).toFixed(1), dy: i ? lh : 0 });
      ts.textContent = ln;
      n.appendChild(ts);
    });
    parent.appendChild(n);
    return lines.length;
  }
  // 1-2-5 ticks covering [lo, hi].
  function vcTicks(lo, hi, want) {
    var span = hi - lo || 1, raw = span / (want || 4), mag = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10));
    var step = [1, 2, 5, 10].map(function (k) { return k * mag; }).filter(function (s) { return s >= raw; })[0] || 10 * mag;
    var a = Math.floor(lo / step) * step, z = Math.ceil(hi / step) * step, out = [];
    for (var v = a; v <= z + step / 1e6; v += step) out.push(Math.round(v / step) * step);
    return out;
  }
  function vcFmt(v) { try { return Number(v).toLocaleString(isVi ? "vi-VN" : lang, { maximumFractionDigits: 2 }); } catch (e) { return String(v); } }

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
  function clamp(v, lo, hi) { return Math.min(hi, Math.max(lo, v)); }

  // Blocks are found by key: the type, or "type/variant" for the types below,
  // told apart by one field. A key is registered once; a second registration is
  // a fault of the page itself, so it stops the page instead of replacing the first.
  var REGISTRY = Object.create(null);
  var VARIANTS = { chart: "kind", matrix: "form", flow: "form", cause: "form", canvas: "form" };
  var DEFAULTS = { chart: "chart/bar" };

  function register(key, fn) {
    if (key in REGISTRY) throw new Error("vibebiz: block key registered twice: " + key);
    REGISTRY[key] = fn;
  }

  // The key rule of specs/008-artifact-first/contracts/template-parts.md, step 1.
  function blockKey(b) {
    var type = b.type;
    if (typeof type !== "string" || type.indexOf("/") !== -1) return null;
    if (hasOwn.call(VARIANTS, type)) {
      var v = b[VARIANTS[type]];
      if (!v) return hasOwn.call(DEFAULTS, type) ? DEFAULTS[type] : null;
      return typeof v === "string" && (type + "/" + v) in REGISTRY ? type + "/" + v : null;
    }
    return type in REGISTRY ? type : null;
  }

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
    var key = blockKey(blk);
    var node = key ? REGISTRY[key](blk, ctx) : fallbackBlock(blk, ctx);
    if (node && state.cut) node.appendChild(el("p", "missing", t("truncated", { n: MAX_ITEMS })));
    return node;
  }

  // A weighed sentence ends in its record's code, "... (D-004)": [sentence, code], or null without one.
  function trailingRef(text) {
    var m = /^(.*?)\s*\(([A-Z]{1,3}-\d{1,4})\)\s*$/.exec(str(text));
    return m ? [m[1], m[2]] : null;
  }

  function frameworksLine(list, ctx) {
    var items = arr(list).map(function (fw) {
      return typeof fw === "string" ? { name: fw } : (isObj(fw) ? fw : null);
    }).filter(function (fw) { return fw && (fw.name || fw.id); });
    if (!items.length) return null;
    var p = el("p", "frameworks");
    p.appendChild(el("span", "line-label", t("frameworks") + ": "));
    items.forEach(function (fw, i) {
      if (i) p.appendChild(document.createTextNode("; "));
      p.appendChild(document.createTextNode(str(fw.name || fw.id)));
      var origin = str(fw.origin).trim();
      if (fw.result || origin) {
        var res = el("span", "fw-result");
        res.appendChild(document.createTextNode(" (" + origin + (origin && fw.result ? "; " : "")));
        if (fw.result) res.appendChild(richText(fw.result, ctx));
        res.appendChild(document.createTextNode(")"));
        p.appendChild(res);
      }
    });
    return p;
  }

  function headerMeta(target) {
    if (readError) { target.appendChild(el("p", "notice bad", t("readError"))); return; }
    if (idea.version) target.appendChild(el("p", "meta", t("version", { date: formatDate(str(idea.version)) })));
    if (idea.draft === true) target.appendChild(el("p", "notice draft", t("draft")));
    if (!techOff) {
      var est = el("p", "notice");
      if (estimatePending) { est.appendChild(estimateBadge()); est.appendChild(document.createTextNode(" ")); }
      est.appendChild(document.createTextNode(estimatePending ? t("estimatePending") : t("estimateDone")));
      target.appendChild(est);
    }
    var links = isObj(data.links) ? data.links : {};
    var ul = el("ul", "links");
    (techOff ? ["board_artifact", "slides"] : ["board_artifact", "tech_artifact", "slides", "docs"]).forEach(function (key) {
      var href = links[key];
      if (storedAddress(href)) {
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

  // The printed page of a numbered slide: the cover is page 1, so slide 1 prints as page 2 (a review: board.order).
  var PAGE_ORDER = idea.kind === "review" ? arr(isObj(data.board) && data.board.order).map(String) : [];
  function slidePage(n) { var i = PAGE_ORDER.indexOf(String(n)); return String(i < 0 ? +n + 1 : i + 2); }

  // A field listed for several slides or sections shows once, with every place it belongs to (each once).
  // inTech: the list stands outside the deck, so a page says whose page it is.
  function gapGroups(inTech) {
    var groups = [];
    var byField = {};
    GAPS.forEach(function (g) {
      var key = "k" + str(g.field);
      if (!hasOwn.call(byField, key)) { byField[key] = { g: g, at: [] }; groups.push(byField[key]); }
      byField[key].at.push(g);
    });
    function gapPlace(g) {
      if (g.slide !== undefined) return String(g.slide) === "appendix" ? t("appendix") : t(inTech ? "deckPage" : "page", { n: slidePage(g.slide) });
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
