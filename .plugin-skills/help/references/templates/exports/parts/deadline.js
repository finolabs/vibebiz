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
    var box = el("div", "deadline");
    if (m) {
      var cal = el("div", "cal");
      cal.setAttribute("role", "img");
      cal.setAttribute("aria-label", formatDate(str(b.date)));
      cal.appendChild(el("div", "cal-head", m[2] + "/" + m[1]));
      cal.appendChild(el("div", "cal-day", String(Number(m[3]))));
      box.appendChild(cal);
    } else {
      box.appendChild(gapBadge());
    }
    var body = el("div", "deadline-body");
    if (b.label) body.appendChild(el("div", "deadline-label", str(b.label)));
    if (b.note) { var nt = el("div", "deadline-note"); nt.appendChild(richText(b.note, ctx)); body.appendChild(nt); }
    box.appendChild(body);
    return box;
  });
