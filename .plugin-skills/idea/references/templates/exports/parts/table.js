  // vibebiz part: table
  register("table", function (b, ctx) {
    var wrap = table(b.columns, b.rows, ctx);
    if (b.source) wrap.appendChild(el("div", "cap", t("source") + ": " + str(b.source)));
    return wrap;
  });
