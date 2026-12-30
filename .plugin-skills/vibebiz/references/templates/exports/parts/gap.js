  // vibebiz part: gap
  register("gap", function (b, ctx) {
    if (ctx && ctx.shownGaps && str(b.field)) ctx.shownGaps.push(str(b.field));
    var p = el("p", "gap-line");
    p.appendChild(gapBadge(str(b.field)));
    return p;
  });
