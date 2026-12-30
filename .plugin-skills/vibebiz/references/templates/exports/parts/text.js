  // vibebiz part: text

  register("text", function (b, ctx) {
    var p = el("p", "text");
    p.appendChild(richText(b.text, ctx));
    return p;
  });
