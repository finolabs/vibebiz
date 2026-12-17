  // vibebiz part: callout
  register("callout", function (b, ctx) {
    var p = el("p", "text");
    if (b.label) p.appendChild(el("strong", null, str(b.label) + ": "));
    if (b.text) p.appendChild(richText(b.text, ctx)); else p.appendChild(gapBadge());
    return p;
  });
