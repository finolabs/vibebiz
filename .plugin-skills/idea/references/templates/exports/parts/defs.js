  // vibebiz part: defs
  register("defs", function (b, ctx) {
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
  });
