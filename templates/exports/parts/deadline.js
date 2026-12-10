  // vibebiz part: deadline
  // A deadline date: a full day as `YYYY-MM-DD`; a month or a quarter with no day is printed as written.
  var DL_PARTIAL = /^(\d{4}-(0[1-9]|1[0-2])|(0?[1-9]|1[0-2])\/\d{4}|(Q|Quý\s*)[1-4]\s*[\/-]?\s*\d{4}|\d{4}\s*[\/-]?\s*Q[1-4])$/i;
  function dlDay(raw) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(raw);
    if (!m) return null;
    var y = +m[1], mo = +m[2], d = +m[3];
    var dt = new Date(Date.UTC(y, mo - 1, d));
    return dt.getUTCFullYear() === y && dt.getUTCMonth() === mo - 1 && dt.getUTCDate() === d ? { y: y, m: mo, d: d } : null;
  }
  // Spec 009 deadline v5: the month of the deadline as one calendar sheet, Monday first, the day filled.
  function dlSheet(day, label) {
    var days = new Date(Date.UTC(day.y, day.m, 0)).getUTCDate();
    var offset = (new Date(Date.UTC(day.y, day.m - 1, 1)).getUTCDay() + 6) % 7;
    var rows = Math.ceil((offset + days) / 7);
    var W = 448, top = 72, pitch = 28, H = top + rows * pitch + 8;
    var mm = (day.m < 10 ? "0" : "") + day.m, dd = (day.d < 10 ? "0" : "") + day.d;
    var lab = str(label);
    lab = lab ? lab.charAt(0).toLowerCase() + lab.slice(1) : "";
    var aria = isVi ? "Lịch tháng " + mm + "/" + day.y + ", " + (lab || "hạn") + " ngày " + dd + "/" + mm
      : "Calendar " + mm + "/" + day.y + ", " + (lab || "deadline") + " " + dd + "/" + mm;
    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, "class": "dl-sheet", preserveAspectRatio: "xMinYMin meet", role: "img", "aria-label": aria,
      "data-days": days, "data-offset": offset });
    svg.appendChild(svgEl("rect", { x: 0.5, y: 12.5, width: W - 1, height: H - 13, rx: 12, "class": "dl-paper" }));
    svg.appendChild(svgEl("path", { d: "M0.5 48 V24.5 a12 12 0 0 1 12 -12 h" + (W - 25) + " a12 12 0 0 1 12 12 V48 Z", "class": "dl-band" }));
    [80, W - 92].forEach(function (x) { svg.appendChild(svgEl("rect", { x: x, y: 0, width: 12, height: 26, rx: 6, "class": "dl-ring" })); });
    var mt = svgEl("text", { x: 32, y: 37, "class": "dl-month" });
    mt.textContent = (isVi ? "Tháng " : "") + mm + "/" + day.y;
    svg.appendChild(mt);
    (isVi ? ["T2", "T3", "T4", "T5", "T6", "T7", "CN"] : ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]).forEach(function (w, i) {
      var tx = svgEl("text", { x: 32 + i * 64, y: 66, "class": "dl-wd" });
      tx.textContent = w;
      svg.appendChild(tx);
    });
    for (var n = 1; n <= days; n++) {
      var cell = offset + n - 1, cx = 32 + (cell % 7) * 64, ry = top + Math.floor(cell / 7) * pitch;
      var on = n === day.d;
      if (on) svg.appendChild(svgEl("rect", { x: cx - 26, y: ry + 1, width: 52, height: pitch - 2, rx: 6, "class": "dl-on" }));
      var dt = svgEl("text", { x: cx, y: ry + pitch / 2 + 6, "class": "dl-day" + (on ? " is-on" : "") });
      dt.textContent = String(n);
      svg.appendChild(dt);
    }
    return svg;
  }
  register("deadline", function (b, ctx) {
    var raw = str(b.date).trim();
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(str(b.date));
    if (ctx.role === "doc") {
      var p = el("p", "text");
      p.appendChild(el("strong", null, (str(b.label) || t("colWhen")) + ": "));
      if (m) p.appendChild(document.createTextNode(formatDate(str(b.date)))); else p.appendChild(gapBadge());
      if (b.note) { p.appendChild(document.createTextNode(" (")); p.appendChild(richText(b.note, ctx)); p.appendChild(document.createTextNode(")")); }
      return p;
    }
    // The label line, then the month sheet for a full date in a column of its own; a month or quarter is printed as written, with
    // no calendar; any other date shows the gap form.
    var day = dlDay(raw);
    var box = el("div", "deadline");
    var line = el("p", "deadline-line");
    line.appendChild(document.createTextNode((str(b.label) || t("colWhen")) + ": "));
    if (day) line.appendChild(el("span", "deadline-date", formatDate(raw)));
    else if (DL_PARTIAL.test(raw)) line.appendChild(el("span", "deadline-date", raw));
    else line.appendChild(gapBadge());
    box.appendChild(line);
    // The month sheet only when the deadline holds its column alone; beside other blocks, the line alone.
    if (day && ctx.alone) box.appendChild(dlSheet(day, b.label));
    if (b.note) { var nt = el("p", "deadline-note"); nt.appendChild(richText(b.note, ctx)); box.appendChild(nt); }
    return box;
  });
