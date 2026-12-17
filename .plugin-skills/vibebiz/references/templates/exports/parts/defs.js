  // vibebiz part: defs
  // Board definitions (spec 009, Fio 10/12 A): a plain definition list, a hairline under each pair. The term
  // track is 112 or 176 px (the smaller one that fits the longest term) so meanings start on a 64 px major.
  // From six pairs: two columns, term above meaning, rows = ceil(n / 2). A missing term or meaning is the gap.
  var DEFS_TWO_COLUMNS = 6;
  var DEFS_SHORT_TERM = 10; // characters that fit the 112 px track at 18 px bold

  function defsBoard(b) {
    var items = arr(b.items).filter(isObj);
    var two = items.length >= DEFS_TWO_COLUMNS;
    var longest = 0;
    items.forEach(function (it) { longest = Math.max(longest, str(it.term).length); });
    var dl = el("dl", "vb-defs" + (two ? " is-two" : (longest > DEFS_SHORT_TERM ? " is-wide-term" : "")));
    if (two) dl.style.setProperty("--defs-rows", String(Math.ceil(items.length / 2)));
    return { dl: dl, items: items };
  }

  register("defs", function (b, ctx) {
    var board = ctx.role !== "doc";
    var made = board ? defsBoard(b) : { dl: el("dl", "defs"), items: arr(b.items).filter(isObj) };
    made.items.forEach(function (it) {
      var dt = el("dt");
      if (str(it.term)) dt.appendChild(document.createTextNode(str(it.term))); else if (board) dt.appendChild(gapBadge());
      var dd = el("dd");
      if (it.meaning) dd.appendChild(richText(it.meaning, ctx));
      else dd.appendChild(gapBadge());
      if (board) {
        var pair = el("div", "vb-def");
        pair.appendChild(dt);
        pair.appendChild(dd);
        made.dl.appendChild(pair);
      } else {
        made.dl.appendChild(dt);
        made.dl.appendChild(dd);
      }
    });
    return made.dl;
  });
