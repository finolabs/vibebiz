// Minimal DOM shim that runs a built export template's renderer under node.
// Development test helper for test_templates.py; never shipped.
//
// Usage: node render_harness.js <template.html> <data.json> [--styles] [--folder <dir>]
//        node render_harness.js --batch <jobs.json> [--styles]   (a JSON list of results)
//        node render_harness.js --grid <board-deck.html> <data.json> [--png <dir>] [--strict]
//          (measures the frame and the 8 px grid in the shared Chromium: grid_check.js)
// --folder (or a job's "folder") lets the page's loader read files from <dir>; the result then lists them.
// A job's "hang" lists file names whose request never answers; timers the page set but did not clear then
// fire once the page's script has run, in the order of their delays, as if that time had passed. A job's "late"
// lists file names whose request answers only after those timers, unless the page called it off first; each
// request then says whether its signal was aborted.
// Prints one JSON object: { ok, error, text, markup }. "text" is the rendered
// text of <body> with a space between elements; "markup" is a serialization
// of the rendered DOM (attributes included) for structural assertions.
"use strict";
var fs = require("fs");
var vm = require("vm");

var SVG_NS = "http://www.w3.org/2000/svg";
var HTML_NS = "http://www.w3.org/1999/xhtml";

function Node() {}
Node.prototype.appendChild = function (child) {
  if (child.nodeType === 11) {
    var kids = child.childNodes.slice();
    for (var i = 0; i < kids.length; i++) this.appendChild(kids[i]);
    return child;
  }
  if (child.parentNode) child.parentNode.removeChild(child);
  child.parentNode = this;
  this.childNodes.push(child);
  return child;
};
Node.prototype.insertBefore = function (child, ref) {
  if (!ref) return this.appendChild(child);
  if (child.nodeType === 11) {
    var kids = child.childNodes.slice();
    for (var i = 0; i < kids.length; i++) this.insertBefore(kids[i], ref);
    return child;
  }
  if (child.parentNode) child.parentNode.removeChild(child);
  var idx = this.childNodes.indexOf(ref);
  child.parentNode = this;
  this.childNodes.splice(idx < 0 ? this.childNodes.length : idx, 0, child);
  return child;
};
Node.prototype.removeChild = function (child) {
  var idx = this.childNodes.indexOf(child);
  if (idx >= 0) this.childNodes.splice(idx, 1);
  child.parentNode = null;
  return child;
};
Object.defineProperty(Node.prototype, "firstChild", { get: function () { return this.childNodes[0] || null; } });
Object.defineProperty(Node.prototype, "lastChild", { get: function () { return this.childNodes[this.childNodes.length - 1] || null; } });
Object.defineProperty(Node.prototype, "children", { get: function () { return this.childNodes.filter(function (n) { return n.nodeType === 1; }); } });
Object.defineProperty(Node.prototype, "textContent", {
  get: function () {
    if (this.nodeType === 3) return this.data;
    return this.childNodes.map(function (n) { return n.nodeType === 8 ? "" : n.textContent; }).join("");
  },
  set: function (v) {
    if (this.nodeType === 3) { this.data = String(v); return; }
    this.childNodes.forEach(function (n) { n.parentNode = null; });
    this.childNodes = [];
    if (v !== "" && v !== null && v !== undefined) this.appendChild(makeText(String(v)));
  }
});

function makeText(s) { var n = new Node(); n.nodeType = 3; n.data = s; n.childNodes = []; n.parentNode = null; return n; }
function makeFragment() { var n = new Node(); n.nodeType = 11; n.childNodes = []; n.parentNode = null; return n; }

// A style set directly (`style.width = "40%"`) is recorded under its CSS name,
// like one set through setProperty(), so --styles shows every way a style is set.
function cssName(k) { return k.replace(/[A-Z]/g, function (c) { return "-" + c.toLowerCase(); }); }
function Style() {
  this._props = {};
  return new Proxy(this, {
    set: function (target, k, v) {
      if (typeof k === "string" && k.charAt(0) !== "_") target._props[cssName(k)] = String(v);
      else target[k] = v;
      return true;
    },
    get: function (target, k) {
      if (k in target || typeof k !== "string") return target[k];
      return target._props[cssName(k)] || "";
    }
  });
}
Style.prototype.setProperty = function (k, v) { this._props[k] = String(v); };
Style.prototype.getPropertyValue = function (k) { return this._props[k] || ""; };

function makeElement(ns, tag) {
  var n = new Node();
  n.nodeType = 1;
  n.namespaceURI = ns;
  n.localName = ns === SVG_NS ? tag : String(tag).toLowerCase();
  n.tagName = n.localName.toUpperCase();
  n.childNodes = [];
  n.parentNode = null;
  n.attributes = [];
  n.style = new Style();
  n.listeners = {};
  return n;
}
Node.prototype.setAttribute = function (k, v) {
  k = String(k);
  for (var i = 0; i < this.attributes.length; i++) {
    if (this.attributes[i].name === k) { this.attributes[i].value = String(v); return; }
  }
  var colon = k.indexOf(":");
  this.attributes.push({ name: k, localName: colon >= 0 ? k.slice(colon + 1) : k, value: String(v) });
};
Node.prototype.getAttribute = function (k) {
  for (var i = 0; i < this.attributes.length; i++) if (this.attributes[i].name === k) return this.attributes[i].value;
  return null;
};
Node.prototype.hasAttribute = function (k) { return this.getAttribute(k) !== null; };
Node.prototype.removeAttribute = function (k) {
  this.attributes = this.attributes.filter(function (a) { return a.name !== k; });
};
Node.prototype.removeAttributeNode = function (attr) {
  this.attributes = this.attributes.filter(function (a) { return a !== attr; });
  return attr;
};
Object.defineProperty(Node.prototype, "className", {
  get: function () { return this.getAttribute("class") || ""; },
  set: function (v) { this.setAttribute("class", v); }
});
Object.defineProperty(Node.prototype, "id", {
  get: function () { return this.getAttribute("id") || ""; },
  set: function (v) { this.setAttribute("id", v); }
});
Node.prototype.addEventListener = function () {};
Node.prototype.getBoundingClientRect = function () { return { top: 0, left: 0, width: 0, height: 0 }; };
Node.prototype.scrollIntoView = function () {};
Node.prototype.getElementsByTagName = function (tag) {
  var out = [];
  walk(this, function (n) { if (n.nodeType === 1 && (tag === "*" || n.localName === tag)) out.push(n); });
  return out;
};
Node.prototype.querySelectorAll = function (sel) {
  var groups = String(sel).split(",").map(function (s) { return s.trim().split(/\s+/).map(parseSimple); });
  var out = [];
  walk(this, function (n) {
    if (n.nodeType !== 1) return;
    for (var g = 0; g < groups.length; g++) if (matchChain(n, groups[g], groups[g].length - 1)) { out.push(n); return; }
  });
  return out;
};
Node.prototype.querySelector = function (sel) { return this.querySelectorAll(sel)[0] || null; };
Node.prototype.cloneNode = function (deep) {
  var c;
  if (this.nodeType === 3) return makeText(this.data);
  if (this.nodeType === 11) c = makeFragment();
  else {
    c = makeElement(this.namespaceURI, this.localName);
    this.attributes.forEach(function (a) { c.attributes.push({ name: a.name, localName: a.localName, value: a.value }); });
  }
  if (deep) this.childNodes.forEach(function (k) { if (k.nodeType !== 8) c.appendChild(k.cloneNode(true)); });
  return c;
};

// Descendants only (the node itself is not included).
function walk(node, fn) {
  node.childNodes.forEach(function (k) { fn(k); if (k.nodeType === 1 || k.nodeType === 11) walk(k, fn); });
}

function parseSimple(s) {
  var m = { tag: null, classes: [], attrs: [], id: null, firstChild: false };
  var re = /([A-Za-z][A-Za-z0-9-]*)|\.([A-Za-z0-9_-]+)|#([A-Za-z0-9_-]+)|\[([A-Za-z-]+)\]|:(first-child)/g;
  var r;
  while ((r = re.exec(s)) !== null) {
    if (r[1]) m.tag = r[1].toLowerCase();
    else if (r[2]) m.classes.push(r[2]);
    else if (r[3]) m.id = r[3];
    else if (r[4]) m.attrs.push(r[4]);
    else if (r[5]) m.firstChild = true;
  }
  return m;
}
function matchSimple(n, m) {
  if (n.nodeType !== 1) return false;
  if (m.tag && n.localName.toLowerCase() !== m.tag) return false;
  if (m.id && n.getAttribute("id") !== m.id) return false;
  var cls = (n.getAttribute("class") || "").split(/\s+/);
  for (var i = 0; i < m.classes.length; i++) if (cls.indexOf(m.classes[i]) < 0) return false;
  for (var j = 0; j < m.attrs.length; j++) if (!n.hasAttribute(m.attrs[j])) return false;
  if (m.firstChild && (!n.parentNode || n.parentNode.children[0] !== n)) return false;
  return true;
}
function matchChain(n, chain, idx) {
  if (!matchSimple(n, chain[idx])) return false;
  if (idx === 0) return true;
  for (var p = n.parentNode; p; p = p.parentNode) if (matchChain(p, chain, idx - 1)) return true;
  return false;
}

// A small XML parser for DOMParser("image/svg+xml"): elements, attributes, text.
function parseXml(src) {
  var doc = makeDocument();
  var stack = [doc];
  var re = /<!--[\s\S]*?-->|<\?[\s\S]*?\?>|<!\[CDATA\[([\s\S]*?)\]\]>|<\/([^\s>]+)\s*>|<([^\s\/>]+)((?:\s+[^\s=\/>]+\s*=\s*(?:"[^"]*"|'[^']*'))*)\s*(\/?)>|([^<]+)/g;
  var m;
  var nsStack = [null];
  while ((m = re.exec(src)) !== null) {
    var top = stack[stack.length - 1];
    if (m[1] !== undefined) { top.appendChild(makeText(m[1])); continue; }
    if (m[2]) {
      if (stack.length <= 1 || stack[stack.length - 1].localName !== m[2].replace(/^.*:/, "")) return parseError();
      stack.pop(); nsStack.pop(); continue;
    }
    if (m[3]) {
      var attrs = [];
      var ar = /([^\s=\/>]+)\s*=\s*("([^"]*)"|'([^']*)')/g;
      var a;
      var ns = nsStack[nsStack.length - 1];
      while ((a = ar.exec(m[4] || "")) !== null) {
        var val = (a[3] !== undefined ? a[3] : a[4]).replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
        attrs.push([a[1], val]);
        if (a[1] === "xmlns") ns = val;
      }
      var name = m[3];
      var colon = name.indexOf(":");
      var local = colon >= 0 ? name.slice(colon + 1) : name;
      var elNs = colon >= 0 ? "urn:prefixed:" + name.slice(0, colon) : ns;
      var node = makeElement(elNs, local);
      attrs.forEach(function (p) { node.setAttribute(p[0], p[1]); });
      top.appendChild(node);
      if (!m[5]) { stack.push(node); nsStack.push(ns); }
      continue;
    }
    if (m[6] !== undefined && m[6].trim()) {
      top.appendChild(makeText(m[6].replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&")));
    }
  }
  if (stack.length !== 1) return parseError();
  return doc;
}
function parseError() {
  var d = makeDocument();
  d.appendChild(makeElement(null, "parsererror"));
  return d;
}

function makeDocument() {
  var d = makeFragment();
  d.nodeType = 9;
  Object.defineProperty(d, "documentElement", { get: function () { return this.children[0] || null; } });
  return d;
}

// Parse the template body: only the static ids and data-label nodes the renderer needs.
function buildDocument(html) {
  var doc = makeDocument();
  var root = makeElement(HTML_NS, "html");
  var view = /<html[^>]*\sdata-view="([a-z]+)"/.exec(html);
  if (view) root.setAttribute("data-view", view[1]);
  doc.appendChild(root);
  var body = makeElement(HTML_NS, "body");
  root.appendChild(body);
  var bodyHtml = (/<body>([\s\S]*?)<script type="application\/json"/.exec(html) || [])[1] || "";
  var stack = [body];
  var re = /<\/([a-z0-9]+)>|<([a-z0-9]+)([^>]*)>|([^<]+)/g;
  var m;
  var VOID = { br: 1, img: 1, meta: 1, input: 1, hr: 1 };
  while ((m = re.exec(bodyHtml)) !== null) {
    if (m[1]) { if (stack.length > 1) stack.pop(); continue; }
    if (m[2]) {
      var node = makeElement(HTML_NS, m[2]);
      var ar = /([a-z-]+)="([^"]*)"/g;
      var a;
      while ((a = ar.exec(m[3])) !== null) node.setAttribute(a[1], a[2]);
      stack[stack.length - 1].appendChild(node);
      if (!VOID[m[2]]) stack.push(node);
      continue;
    }
    if (m[4] && m[4].trim()) stack[stack.length - 1].appendChild(makeText(m[4]));
  }
  var dataScript = makeElement(HTML_NS, "script");
  dataScript.setAttribute("id", "vibebiz-data");
  body.appendChild(dataScript);
  doc.body = body;
  doc.createElement = function (tag) { return makeElement(HTML_NS, tag); };
  doc.createElementNS = function (ns, tag) { return makeElement(ns, tag); };
  doc.createTextNode = function (s) { return makeText(String(s)); };
  doc.createDocumentFragment = makeFragment;
  doc.importNode = function (n, deep) { return n.cloneNode(deep); };
  doc.getElementById = function (id) {
    var found = null;
    walk(this, function (n) { if (!found && n.nodeType === 1 && n.getAttribute("id") === id) found = n; });
    return found;
  };
  doc.addEventListener = function () {};
  doc.title = "";
  return { doc: doc, dataScript: dataScript };
}

// With --styles, properties set through style.setProperty() or directly are serialized as a style attribute.
var WITH_STYLES = process.argv.indexOf("--styles") > 3;

function serialize(n) {
  if (n.nodeType === 3) return n.data.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  if (n.nodeType !== 1) return n.childNodes.map(serialize).join("");
  var attrs = n.attributes.map(function (a) { return " " + a.name + '="' + a.value.replace(/&/g, "&amp;").replace(/"/g, "&quot;") + '"'; }).join("");
  var props = WITH_STYLES && n.style ? Object.keys(n.style._props) : [];
  if (props.length) attrs += ' style="' + props.map(function (k) { return k + ": " + n.style._props[k]; }).join("; ") + '"';
  return "<" + n.localName + attrs + ">" + n.childNodes.map(serialize).join("") + "</" + n.localName + ">";
}

function spacedText(n) {
  if (n.nodeType === 3) return n.data;
  if (n.nodeType === 1 && (n.localName === "script" || n.localName === "style")) return "";
  return n.childNodes.map(spacedText).join(n.nodeType === 1 ? " " : "");
}

// A stand-in for fetch() that reads files from `folder` and settles at once, so a page's loader draws before
// the run ends. Every request is recorded with its cache option; a name that leaves the folder fails like a
// missing file. An error thrown inside a callback is recorded, since a browser would only log it.
function folderFetch(folder, requests, errors, hang, late) {
  // A thenable settled later, by hand: a late answer, or the error an aborted request rejects with.
  function pending() {
    var waiting = [], done = null;
    function settle(ok, value) {
      if (done) return;
      done = { ok: ok, value: value };
      waiting.forEach(function (w) { w(done); });
    }
    return { settle: settle, promise: { then: function (onOk, onFail) {
      var next = pending();
      var run = function (st) {
        var fn = st.ok ? onOk : onFail;
        if (typeof fn !== "function") { next.settle(st.ok, st.value); return; }
        try {
          var v = fn(st.value);
          if (v && typeof v.then === "function") v.then(function (x) { next.settle(true, x); }, function (e) { next.settle(false, e); });
          else next.settle(true, v);
        } catch (e) {
          errors.push(String(e && e.stack || e));
          next.settle(false, e);
        }
      };
      if (done) run(done); else waiting.push(run);
      return next.promise;
    } } };
  }
  function settled(ok, value) {
    return {
      then: function (onOk, onFail) {
        var fn = ok ? onOk : onFail;
        if (typeof fn !== "function") return settled(ok, value);
        try {
          var next = fn(value);
          return next && typeof next.then === "function" ? next : settled(true, next);
        } catch (e) {
          errors.push(String(e && e.stack || e));
          return settled(false, e);
        }
      }
    };
  }
  return function (name, opts) {
    name = String(name);
    var signal = opts && opts.signal || null;
    requests.push({ url: name, cache: opts && opts.cache || null, signal: signal });
    if (hang && hang.indexOf(name) >= 0) return { then: function () { return this; } };
    if (late && late.indexOf(name) >= 0) {
      var d = pending();
      if (signal) signal.addEventListener("abort", function () { d.settle(false, new Error("AbortError")); });
      late.queue.push(function () { d.settle(true, answer(name)); });
      return d.promise;
    }
    return settled(true, answer(name));
  };
  function answer(name) {
    var path = require("path");
    var file = path.resolve(folder, name);
    var inside = /^[a-z0-9][a-z0-9/._-]*$/.test(name) && file.indexOf(path.resolve(folder) + path.sep) === 0;
    var text = null;
    try { if (inside) text = fs.readFileSync(file, "utf8"); } catch (e) { text = null; }
    return {
      ok: text !== null,
      status: text !== null ? 200 : 404,
      json: function () {
        try { return settled(true, JSON.parse(text)); } catch (e) { return settled(false, e); }
      }
    };
  }
}

// AbortController as far as the page's loader uses it: one signal, aborted once, telling its listeners.
function AbortShim() {
  var listeners = [];
  this.signal = { aborted: false, addEventListener: function (type, fn) { if (type === "abort") listeners.push(fn); } };
  this.abort = function () {
    if (this.signal.aborted) return;
    this.signal.aborted = true;
    listeners.forEach(function (fn) { fn(); });
  };
}

function renderPage(html, dataText, folder, hang, late) {
  var dataAt = html.indexOf('id="vibebiz-data"');
  var start = html.indexOf("<script>", dataAt) + "<script>".length;
  var code = html.slice(start, html.lastIndexOf("</script>"));
  var built = buildDocument(html);
  built.dataScript.textContent = dataText;
  var sandbox = {
    document: built.doc,
    DOMParser: function () {},
    console: { log: function () {}, error: function () {}, warn: function () {} }
  };
  sandbox.DOMParser.prototype.parseFromString = function (s) { return parseXml(String(s)); };
  sandbox.window = sandbox;
  var requests = [], errors = [];
  sandbox.AbortController = AbortShim;
  if (late) late = late.slice(), late.queue = [];
  if (folder) sandbox.fetch = folderFetch(folder, requests, errors, hang, late);
  var timers = [];
  sandbox.setTimeout = function (fn, ms) { timers.push({ fn: fn, ms: +ms || 0, id: timers.length + 1 }); return timers.length; };
  sandbox.clearTimeout = function (id) { timers.forEach(function (t) { if (t.id === id) t.fn = null; }); };
  var result = { ok: true, error: null };
  try {
    vm.runInNewContext(code, sandbox, { timeout: 20000 });
    for (var due; (due = timers.filter(function (t) { return t.fn; }).sort(function (a, b) { return a.ms - b.ms; })[0]);) {
      var fn = due.fn;
      due.fn = null;
      fn();
    }
    if (late) late.queue.forEach(function (deliver) { deliver(); });
  } catch (e) {
    result.ok = false;
    result.error = String(e && e.stack || e);
  }
  if (errors.length) {
    result.ok = false;
    result.error = errors.join("\n");
  }
  if (folder) {
    result.fetched = requests.map(function (r) {
      return { url: r.url, cache: r.cache, aborted: r.signal ? r.signal.aborted : null };
    });
  }
  built.dataScript.textContent = "";
  result.text = spacedText(built.doc.body).replace(/\s+/g, " ");
  result.markup = serialize(built.doc.body);
  // Theme tokens the renderer set on <html> (spec 007), for contrast checks.
  result.rootStyle = built.doc.documentElement ? built.doc.documentElement.style._props : {};
  return result;
}

function main() {
  if (process.argv[2] === "--grid") {
    require("./grid_check.js").main(process.argv.slice(3));
    return;
  }
  if (process.argv[2] === "--batch") {
    // jobs.json: [{"page": <template path>, "data": <data.json path>}, ...]; prints one result per job, in order.
    var jobs = JSON.parse(fs.readFileSync(process.argv[3], "utf8"));
    var pages = {};
    var out = jobs.map(function (job) {
      if (!hasOwnProp(pages, job.page)) pages[job.page] = fs.readFileSync(job.page, "utf8");
      return renderPage(pages[job.page], fs.readFileSync(job.data, "utf8"), job.folder, job.hang, job.late);
    });
    process.stdout.write(JSON.stringify(out));
    return;
  }
  var at = process.argv.indexOf("--folder");
  var folder = at > 3 ? process.argv[at + 1] : null;
  process.stdout.write(JSON.stringify(renderPage(fs.readFileSync(process.argv[2], "utf8"), fs.readFileSync(process.argv[3], "utf8"), folder)));
}
function hasOwnProp(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }

main();
