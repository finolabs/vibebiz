  // vibebiz part: stories
  register("stories", function (b, ctx) {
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
