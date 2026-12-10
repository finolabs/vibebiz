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
    // Spec 009 controls v5: the layers left to right on one band, fill deepening layer by layer, white
    // chevron separators; the stop layer on the deep accent. The numbers are the real order of the layers.
    var box = el("div", "controls vb-ctl");
    if (b.title) box.appendChild(el("div", "block-label", str(b.title)));
    var band = el("ol", "vb-ctl-band");
    var plain = 0;
    items.forEach(function (it, i) {
      var stop = it.stop === true;
      var li = el("li", "vb-ctl-layer " + (stop ? "is-stop" : (plain++ ? "is-2" : "is-1")));
      li.appendChild(el("span", "vb-ctl-n", String(i + 1)));
      var tx = el("div", "vb-ctl-text");
      if (it.text) tx.appendChild(richText(it.text, ctx)); else tx.appendChild(gapBadge());
      li.appendChild(tx);
      if (it.note) { var nt = el("div", "vb-ctl-note"); nt.appendChild(richText(it.note, ctx)); li.appendChild(nt); }
      band.appendChild(li);
    });
    if (!items.length) box.appendChild(gapBadge()); else box.appendChild(band);
    return box;
  });
