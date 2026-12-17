  // vibebiz part: callout
  register("callout", function (b, ctx) {
    if (ctx.role === "doc") {
      var p = el("p", "text");
      if (b.label) p.appendChild(el("strong", null, str(b.label) + ": "));
      if (b.text) p.appendChild(richText(b.text, ctx)); else p.appendChild(gapBadge());
      return p;
    }
    // Spec 009 callout v4: one emphasis box, its label and one bold core sentence; no icon. A risk callout
    // keeps the risk ink on its label only.
    var box = el("div", "callout is-" + (b.tone === "risk" ? "risk" : "note"));
    var body = el("div", "callout-body");
    if (b.label) body.appendChild(el("div", "callout-label", str(b.label)));
    var tx = el("div", "callout-text");
    if (b.text) tx.appendChild(richText(b.text, ctx)); else tx.appendChild(gapBadge());
    body.appendChild(tx);
    box.appendChild(body);
    return box;
  });
