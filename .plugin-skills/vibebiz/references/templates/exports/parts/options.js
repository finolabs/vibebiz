  // vibebiz part: options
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
  register("options", function (b, ctx) {
    return optionCards(b, ctx);
  });
