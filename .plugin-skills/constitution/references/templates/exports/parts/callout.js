  // vibebiz part: callout
  register("callout", function (b, ctx) {
    if (ctx.role === "doc") {
      var p = el("p", "text");
      if (b.label) p.appendChild(el("strong", null, str(b.label) + ": "));
      if (b.text) p.appendChild(richText(b.text, ctx)); else p.appendChild(gapBadge());
      return p;
    }
    var box = el("div", "callout is-" + (b.tone === "risk" ? "risk" : "note") + (b.icon ? " has-ico" : ""));
    if (b.icon) box.appendChild(icon(str(b.icon), "callout-ico"));
    var body = el("div", "callout-body");
    if (b.label) body.appendChild(el("div", "callout-label", str(b.label)));
    var tx = el("div", "callout-text");
    if (b.text) tx.appendChild(richText(b.text, ctx)); else tx.appendChild(gapBadge());
    body.appendChild(tx);
    box.appendChild(body);
    return box;
  });
