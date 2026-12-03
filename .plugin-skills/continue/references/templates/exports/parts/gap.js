  // vibebiz part: gap
  register("gap", function (b) {
    var p = el("p", "gap-line");
    p.appendChild(gapBadge(str(b.field)));
    return p;
  });
