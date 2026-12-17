  // vibebiz part: stories
  // Board stories (spec 009 v3): each story is a colour field (the first soft accent, the rest soft grey)
  // opened by its priority code; each scenario is a chain Given, When, Then joined by thin lines, Then being
  // the emphasis block (deep accent for the first scenario). A missing step is a dashed box with the gap mark.
  // Many stories or scenarios read as a compact scenario list.
  var ST_STORIES_MAX = 3;
  var ST_SCENARIOS_MAX = 5;

  function storyStep(key, text, ctx, cls) {
    var step = el("div", "vb-st-step is-" + key + (text ? (cls ? " " + cls : "") : " is-gap"));
    step.appendChild(el("div", "vb-st-k", t(key)));
    var body = el("div", "vb-st-v");
    if (text) body.appendChild(richText(text, ctx)); else body.appendChild(gapBadge());
    step.appendChild(body);
    return step;
  }

  function storyFields(b, ctx) {
    var stories = arr(b.items).filter(isObj);
    var count = 0;
    stories.forEach(function (s) { count += arr(s.scenarios).filter(isObj).length; });
    var compact = stories.length > ST_STORIES_MAX || count > ST_SCENARIOS_MAX;
    var box = el("div", "vb-st" + (compact ? " is-compact" : ""));
    var cols = el("div", "vb-st-cols");
    cols.setAttribute("aria-hidden", "true");
    ["", "given", "", "when", "", "then"].forEach(function (k) { cols.appendChild(el("span", null, k ? t(k) : "")); });
    box.appendChild(cols);
    var first = true; // the first scenario's Then is the deep block
    stories.forEach(function (s, i) {
      var field = el("section", "vb-st-story" + (i === 0 ? " is-first" : ""));
      var head = el("div", "vb-st-head");
      if (str(s.priority)) head.appendChild(el("div", "vb-st-code", str(s.priority)));
      var title = el("h3", "vb-st-title");
      if (str(s.title)) title.appendChild(richText(s.title, ctx)); else title.appendChild(gapBadge());
      head.appendChild(title);
      if (s.why) { var why = el("p", "vb-st-why"); why.appendChild(richText(s.why, ctx)); head.appendChild(why); }
      field.appendChild(head);
      var list = el("ol", "vb-st-scenarios");
      arr(s.scenarios).forEach(function (sc) {
        if (!isObj(sc)) return;
        var li = el("li", "vb-st-chain");
        li.appendChild(storyStep("given", sc.given, ctx));
        li.appendChild(el("span", "vb-st-link"));
        li.appendChild(storyStep("when", sc.when, ctx));
        li.appendChild(el("span", "vb-st-link"));
        li.appendChild(storyStep("then", sc.then, ctx, first && !compact ? "is-deep" : ""));
        first = false;
        list.appendChild(li);
      });
      if (list.childNodes.length) field.appendChild(list);
      box.appendChild(field);
    });
    return box;
  }

  register("stories", function (b, ctx) {
    if (ctx.role !== "doc") return storyFields(b, ctx);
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
  });
