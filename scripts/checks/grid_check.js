// Grid and footer check for the board view (spec 009, T006: SC-002 and the edge case "footer does not fit").
// Development test helper; never shipped.
//
// Renders a built board deck with one data.json in the shared Chromium (CDP at $FNL_CHROMIUM_CDP or
// http://127.0.0.1:9223) at a 1360 px wide window, so each slide is 1280 px wide, and measures every slide:
//   frame   - section label top 48 (when it has text), title 80, message 224, content 304, footer 672,
//             each starting at x 64; the slide 720 tall; the footer on one line and nothing in it overflowing.
//             The cover checks only its size and footer; title-rail's body starts at the title's line, x 448.
//   content - every left-aligned text block in the body: top on the 8 px grid, x on a 64 px major.
//             Centred, right-aligned, inline and SVG text is exempt (FR-002).
// It opens its own browser context and closes it; it never launches a browser.
//
// Usage: node grid_check.js <board-deck.html> <data.json> [--png <dir>] [--strict]
//        (or through render_harness.js --grid with the same arguments)
// Prints one JSON object { ok, slides: [{ id, frame: [...], content: [...] }], frameErrors, contentErrors }.
// ok is false when a frame check fails; content findings fail only with --strict, which stage 2 of spec 009
// turns on once the parts are redesigned on the grid.
"use strict";
var fs = require("fs");
var path = require("path");
var os = require("os");

var CDP = process.env.FNL_CHROMIUM_CDP || "http://127.0.0.1:9223";
var WINDOW = { width: 1360, height: 900 };

// Runs in the page; returns the measurements. Kept as one function so it can be sent with Runtime.evaluate.
function measure() {
  var FRAME = { section: 48, title: 80, message: 224, content: 304, footer: 672, x: 64, railX: 448, w: 1280, h: 720 };
  var TOL = 0.5;
  function near(a, b) { return Math.abs(a - b) <= TOL; }
  function onStep(v, step) { var r = ((v % step) + step) % step; return r <= TOL || step - r <= TOL; }
  function ownText(node) {
    var s = "";
    for (var i = 0; i < node.childNodes.length; i++) if (node.childNodes[i].nodeType === 3) s += node.childNodes[i].data;
    return s.replace(/\s+/g, " ").trim();
  }
  function exempt(node) {
    if (node.closest("svg")) return "svg";
    var cs = getComputedStyle(node);
    if (cs.display.indexOf("inline") === 0 || cs.display === "contents") return "inline";
    if (cs.visibility === "hidden" || cs.display === "none") return "hidden";
    var align = cs.textAlign;
    if (align === "center" || align === "right" || align === "end" || align === "-webkit-center") return "aligned";
    if (node.closest(".sr-only")) return "hidden";
    return null;
  }
  var out = [];
  Array.prototype.forEach.call(document.querySelectorAll("#slides > .frame"), function (frame) {
    var slide = frame.querySelector(".slide");
    var box = slide.getBoundingClientRect();
    var k = box.width / FRAME.w;
    function rel(r) { return { top: (r.top - box.top) / k, left: (r.left - box.left) / k, bottom: (r.bottom - box.top) / k, right: (r.right - box.left) / k, height: r.height / k }; }
    var res = { id: frame.id, width: Math.round(box.width * 10) / 10, frame: [], content: [] };
    function want(name, node, top, x) {
      if (!node) { res.frame.push({ check: name, error: "missing" }); return null; }
      var r = rel(node.getBoundingClientRect());
      var wantX = x === undefined ? FRAME.x : x;
      if (!near(r.top, top)) res.frame.push({ check: name, error: "top " + r.top.toFixed(1) + ", want " + top });
      if (!near(r.left, wantX)) res.frame.push({ check: name, error: "x " + r.left.toFixed(1) + ", want " + wantX });
      return r;
    }
    if (!near(box.height / k, FRAME.h)) res.frame.push({ check: "slide", error: "height " + (box.height / k).toFixed(1) + ", want " + FRAME.h });
    var cls = " " + slide.className + " ";
    // The cover (D1) has its own composition: only its size and its footer are frame slots.
    var cover = cls.indexOf(" is-cover ") >= 0;
    // title-rail keeps title and message on columns 1 to 4; its body starts on the title's line at x 448.
    var rail = cls.indexOf(" comp-title-rail ") >= 0;
    var section = slide.querySelector(".slide-section");
    if (section && section.textContent.trim()) want("section", section, FRAME.section);
    if (!cover) {
      var tr = want("title", slide.querySelector(".slide-title"), FRAME.title);
      var msg = slide.querySelector(".slide-message");
      // In the rail a title longer than three lines moves the message down: 16 below the title, on the grid.
      var msgTop = rail && tr ? Math.max(FRAME.message, Math.ceil((tr.bottom + 16 - TOL) / 8) * 8) : FRAME.message;
      if (msg) want("message", msg, msgTop);
      want("content", slide.querySelector(".slide-body"), rail ? FRAME.title : FRAME.content, rail ? FRAME.railX : FRAME.x);
    }
    var foot = slide.querySelector(".slide-foot");
    var fr = want("footer", foot, FRAME.footer);
    if (foot && fr) {
      var lh = parseFloat(getComputedStyle(foot).lineHeight) / k;
      if (fr.height > lh + TOL) res.frame.push({ check: "footer", error: "wraps: " + fr.height.toFixed(1) + " px tall, one line is " + lh.toFixed(1) });
      var lines = foot.querySelector(".foot-lines");
      if (lines && lines.scrollWidth > lines.clientWidth + 1) {
        res.frame.push({ check: "footer", error: "overflows by " + Math.round((lines.scrollWidth - lines.clientWidth) / k) + " px: " + lines.textContent.slice(0, 120) });
      }
      if (fr.right > FRAME.w - FRAME.x + TOL) res.frame.push({ check: "footer", error: "right edge " + fr.right.toFixed(1) });
    }
    var body = cover ? null : slide.querySelector(".slide-body");
    // Nothing on a slide is left out to make it fit (FR-032): a hidden table row is a frame error, and a body the
    // fit could not bring inside its box is reported as the deck marks it.
    var hiddenRows = slide.querySelectorAll("tr[hidden]").length;
    if (hiddenRows) res.frame.push({ check: "body", error: hiddenRows + " table rows hidden" });
    if (cls.indexOf(" is-overfull ") >= 0) res.frame.push({ check: "body", error: "overfull: the body runs below the content box" });
    if (body) {
      Array.prototype.forEach.call(body.querySelectorAll("*"), function (node) {
        var text = ownText(node);
        if (!text || exempt(node)) return;
        var r = rel(node.getBoundingClientRect());
        if (!r.height) return;
        var bad = [];
        if (!onStep(r.top, 8)) bad.push("top " + r.top.toFixed(1) + " off the 8 px grid");
        if (!onStep(r.left, 64)) bad.push("x " + r.left.toFixed(1) + " off a 64 px major");
        if (r.bottom > 648 + TOL) bad.push("bottom " + r.bottom.toFixed(1) + " below the content box");
        if (bad.length) res.content.push({ node: node.tagName.toLowerCase() + (node.className && typeof node.className === "string" ? "." + node.className.trim().split(/\s+/).join(".") : ""), text: text.slice(0, 60), error: bad.join("; ") });
      });
    }
    out.push(res);
  });
  return out;
}

function http(url) {
  return fetch(url).then(function (r) { if (!r.ok) throw new Error(url + ": HTTP " + r.status); return r.json(); });
}

function connect(wsUrl) {
  return new Promise(function (resolve, reject) {
    var ws = new WebSocket(wsUrl);
    var id = 0, pending = {}, listeners = [];
    ws.onopen = function () {
      resolve({
        send: function (method, params, sessionId) {
          var msg = { id: ++id, method: method, params: params || {} };
          if (sessionId) msg.sessionId = sessionId;
          ws.send(JSON.stringify(msg));
          return new Promise(function (ok, fail) { pending[msg.id] = { ok: ok, fail: fail, method: method }; });
        },
        on: function (fn) { listeners.push(fn); },
        close: function () { ws.close(); }
      });
    };
    ws.onerror = function (e) { reject(new Error("CDP connection failed: " + (e && e.message || wsUrl))); };
    ws.onmessage = function (ev) {
      var msg = JSON.parse(typeof ev.data === "string" ? ev.data : String(ev.data));
      if (msg.id && pending[msg.id]) {
        var p = pending[msg.id]; delete pending[msg.id];
        if (msg.error) p.fail(new Error(p.method + ": " + msg.error.message)); else p.ok(msg.result);
      } else if (msg.method) {
        listeners.forEach(function (fn) { fn(msg); });
      }
    };
  });
}

// The page with `dataText` in its data block, every "<" written as < as the package module does.
function pageWithData(html, dataText) {
  var at = html.indexOf('id="vibebiz-data"');
  if (at < 0) throw new Error("no vibebiz-data block in the page");
  var open = html.indexOf(">", at) + 1;
  var close = html.indexOf("</script>", open);
  return html.slice(0, open) + dataText.replace(/</g, "\\u003c") + html.slice(close);
}

function run(pagePath, dataPath, opts) {
  opts = opts || {};
  var html = pageWithData(fs.readFileSync(pagePath, "utf8"), fs.readFileSync(dataPath, "utf8"));
  var tmpDir = opts.tmp || opts.png || os.tmpdir();
  var file = path.join(tmpDir, ".grid-check-" + process.pid + ".html");
  fs.writeFileSync(file, html);
  var cdp, ctxId, targetId, session;
  function cleanup() {
    var steps = Promise.resolve();
    if (cdp && targetId) steps = steps.then(function () { return cdp.send("Target.closeTarget", { targetId: targetId }); }).catch(function () {});
    if (cdp && ctxId) steps = steps.then(function () { return cdp.send("Target.disposeBrowserContext", { browserContextId: ctxId }); }).catch(function () {});
    return steps.then(function () { if (cdp) cdp.close(); try { fs.unlinkSync(file); } catch (e) { /* gone */ } });
  }
  return http(CDP + "/json/version")
    .then(function (v) { return connect(v.webSocketDebuggerUrl); })
    .then(function (c) { cdp = c; return cdp.send("Target.createBrowserContext", { disposeOnDetach: true }); })
    .then(function (r) { ctxId = r.browserContextId; return cdp.send("Target.createTarget", { url: "about:blank", browserContextId: ctxId }); })
    .then(function (r) { targetId = r.targetId; return cdp.send("Target.attachToTarget", { targetId: targetId, flatten: true }); })
    .then(function (r) {
      session = r.sessionId;
      var s = function (m, p) { return cdp.send(m, p, session); };
      var loaded = new Promise(function (ok) {
        cdp.on(function (msg) { if (msg.sessionId === session && msg.method === "Page.loadEventFired") ok(); });
      });
      return s("Page.enable")
        .then(function () { return s("Emulation.setDeviceMetricsOverride", { width: WINDOW.width, height: WINDOW.height, deviceScaleFactor: 1, mobile: false }); })
        .then(function () { return s("Emulation.setScrollbarsHidden", { hidden: true }); })
        .then(function () { return s("Emulation.setEmulatedMedia", { media: "screen", features: [{ name: "prefers-color-scheme", value: opts.dark ? "dark" : "light" }] }); })
        .then(function () { return s("Page.navigate", { url: "file://" + path.resolve(file) }); })
        .then(function () { return loaded; })
        .then(function () { return s("Runtime.evaluate", { expression: "document.fonts ? document.fonts.ready.then(function(){return 1}) : 1", awaitPromise: true }); })
        .then(function () { return s("Runtime.evaluate", { expression: "(" + measure.toString() + ")()", returnByValue: true }); })
        .then(function (r) {
          if (r.exceptionDetails) throw new Error("check threw: " + JSON.stringify(r.exceptionDetails).slice(0, 400));
          var slides = r.result.value;
          if (!opts.png) return slides;
          fs.mkdirSync(opts.png, { recursive: true });
          var prefix = opts.prefix || path.basename(dataPath, ".json");
          return slides.reduce(function (p, sl, i) {
            return p.then(function () {
              return s("Runtime.evaluate", { expression: "(function(){var r=document.getElementById(" + JSON.stringify(sl.id) + ").querySelector('.slide').getBoundingClientRect();return {x:r.left+scrollX,y:r.top+scrollY,w:r.width,h:r.height};})()", returnByValue: true });
            }).then(function (b) {
              var c = b.result.value;
              return s("Page.captureScreenshot", { format: "png", captureBeyondViewport: true, clip: { x: c.x, y: c.y, width: c.w, height: c.h, scale: 1 } });
            }).then(function (shot) {
              var name = prefix + "-" + (i + 1 < 10 ? "0" : "") + (i + 1) + "-" + sl.id + ".png";
              fs.writeFileSync(path.join(opts.png, name), Buffer.from(shot.data, "base64"));
              sl.png = path.join(opts.png, name);
            });
          }, Promise.resolve()).then(function () { return slides; });
        });
    })
    .then(function (slides) {
      var frameErrors = slides.reduce(function (n, sl) { return n + sl.frame.length; }, 0);
      var contentErrors = slides.reduce(function (n, sl) { return n + sl.content.length; }, 0);
      var result = { ok: frameErrors === 0 && (!opts.strict || contentErrors === 0), strict: !!opts.strict, frameErrors: frameErrors, contentErrors: contentErrors, slides: slides };
      return cleanup().then(function () { return result; });
    }, function (err) {
      return cleanup().then(function () { throw err; });
    });
}

function parseArgs(argv) {
  var opts = { strict: argv.indexOf("--strict") >= 0, dark: argv.indexOf("--dark") >= 0 };
  var at = argv.indexOf("--png");
  if (at >= 0) opts.png = argv[at + 1];
  at = argv.indexOf("--tmp");
  if (at >= 0) opts.tmp = argv[at + 1];
  at = argv.indexOf("--prefix");
  if (at >= 0) opts.prefix = argv[at + 1];
  return opts;
}

function main(argv) {
  var files = argv.filter(function (a, i) { return a.indexOf("--") !== 0 && ["--png", "--prefix", "--tmp"].indexOf(argv[i - 1]) < 0; });
  if (files.length !== 2) {
    process.stderr.write("usage: node grid_check.js <board-deck.html> <data.json> [--png <dir>] [--tmp <dir>] [--prefix <name>] [--strict] [--dark]\n");
    process.exit(2);
  }
  return run(files[0], files[1], parseArgs(argv)).then(function (r) {
    process.stdout.write(JSON.stringify(r));
    process.exitCode = r.ok ? 0 : 1;
  }, function (e) {
    process.stdout.write(JSON.stringify({ ok: false, error: String(e && e.message || e) }));
    process.exitCode = 3;
  });
}

module.exports = { run: run, main: main, measure: measure, pageWithData: pageWithData };
if (require.main === module) main(process.argv.slice(2));
