  // vibebiz part: controls
  register("controls", function (b, ctx) {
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
  });
