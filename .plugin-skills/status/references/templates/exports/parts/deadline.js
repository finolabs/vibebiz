  // vibebiz part: deadline
  register("deadline", function (b, ctx) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(str(b.date));
    if (ctx.role === "doc") {
      var p = el("p", "text");
      p.appendChild(el("strong", null, (str(b.label) || t("colWhen")) + ": "));
      if (m) p.appendChild(document.createTextNode(formatDate(str(b.date)))); else p.appendChild(gapBadge());
      if (b.note) { p.appendChild(document.createTextNode(" (")); p.appendChild(richText(b.note, ctx)); p.appendChild(document.createTextNode(")")); }
      return p;
    }
    // The date is said in words, with no calendar numeral (FR-004); a date that is not a day shows the gap form.
    var box = el("div", "deadline");
    var body = el("div", "deadline-body");
    if (b.label) body.appendChild(el("div", "deadline-label", str(b.label)));
    body.appendChild(m ? el("div", "deadline-date", formatDate(str(b.date))) : gapBadge());
    if (b.note) { var nt = el("div", "deadline-note"); nt.appendChild(richText(b.note, ctx)); body.appendChild(nt); }
    box.appendChild(body);
    return box;
  });
