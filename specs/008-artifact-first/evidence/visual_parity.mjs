#!/usr/bin/env node
// M6: compare baseline export pages with candidate pages on the shared Chromium
// (plan.md "M6: the pixel and style comparison").
//
// Usage (from the repository root, plain Node 22+, no packages):
//   node specs/008-artifact-first/evidence/visual_parity.mjs \
//     --candidate DIR [--baseline DIR] [--sets a,b] [--views board-deck,tech-prd] \
//     [--modes light,dark,print,phone-light,phone-dark] [--out FILE] [--captures DIR]
//
// --baseline   default scripts/checks/fixtures/templates/baseline-a48ee14
// --candidate  required: holds the page assembled for each set, S--V.html(.gz)
// The baseline's page for set S and view V is, in this order:
//   DIR/S--V.html(.gz)  a ready page, used as it is;
//   DIR/V.html(.gz)     the full page, whose vibebiz-data block the script fills with S's data.
// Sets: sample, example-000, example-005, wave1, wave2, wave3 (paths below).
// --out        result JSON, default <tmp>/m6-result.json (printed at the end)
// --captures   write one baseline/candidate PNG pair per view and mode (first set given)
//
// Both sides are written to temporary files of the same path length outside the
// repository and loaded the same way in a fresh target of the script's own browser
// context. Per mode, every element (with ::before and ::after when generated) is
// compared on all computed style values and its box, then the full page is captured
// in tiles and compared pixel by pixel. Exit code 0 only when every count is zero
// (1 when a difference is found, 2 when the run itself fails).
//
// Settling before measuring: fonts and images loaded, running animations finished
// (infinite ones cancelled), focus and selection cleared, scrollbars hidden. The root's
// smooth scrolling and scroll snapping are switched off and the page held at the top,
// because the board deck otherwise lands at a varying scroll offset; the root's own
// values for those two properties are still compared.
// Limits: a pseudo-element has no box of its own here; its size and place show in its
// computed values and in the pixels. Pixel counts are device pixels (phone at 2x).

import { readFileSync, writeFileSync, mkdtempSync, mkdirSync, rmSync, existsSync } from "node:fs";
import { gunzipSync, inflateSync } from "node:zlib";
import { tmpdir } from "node:os";
import { join, resolve, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const CDP = "http://127.0.0.1:9223";
const SETS = {
  "sample": "src/templates/exports/sample-data.json",
  "example-000": "examples/000-giu-chan-khach-cu/exports/data.json",
  "example-005": "scripts/checks/fixtures/templates/example_005_data.json",
  "wave1": "scripts/checks/fixtures/package/valid_wave1_blocks.json",
  "wave2": "scripts/checks/fixtures/package/valid_wave2_blocks.json",
  "wave3": "scripts/checks/fixtures/package/valid_wave3_blocks.json",
};
const VIEWS = ["board-deck", "tech-prd"];
const MODES = {
  "light": { width: 1440, height: 900, scale: 1, mobile: false, media: "screen", scheme: "light" },
  "dark": { width: 1440, height: 900, scale: 1, mobile: false, media: "screen", scheme: "dark" },
  "print": { width: 1440, height: 900, scale: 1, mobile: false, media: "print", scheme: "light" },
  "phone-light": { width: 390, height: 844, scale: 2, mobile: true, media: "screen", scheme: "light" },
  "phone-dark": { width: 390, height: 844, scale: 2, mobile: true, media: "screen", scheme: "dark" },
};
const TILE = 4096; // CSS px per capture tile
const SHOW = 5; // differences named per kind

function args() {
  const a = { baseline: "scripts/checks/fixtures/templates/baseline-a48ee14", candidate: null,
    sets: Object.keys(SETS), views: VIEWS, modes: Object.keys(MODES), out: null, captures: null };
  const v = process.argv.slice(2);
  for (let i = 0; i < v.length; i += 2) {
    const k = v[i].replace(/^--/, ""), val = v[i + 1];
    if (!(k in a) || val === undefined) die(`unknown or incomplete option ${v[i]}; see the header of this script`);
    a[k] = ["sets", "views", "modes"].includes(k) ? val.split(",") : val;
  }
  if (!a.candidate) die("--candidate is required; see the header of this script");
  for (const s of a.sets) if (!SETS[s]) die(`unknown set ${s}`);
  for (const m of a.modes) if (!MODES[m]) die(`unknown mode ${m}`);
  for (const w of a.views) if (!VIEWS.includes(w)) die(`unknown view ${w}`);
  return a;
}

function die(msg) { console.error(`visual_parity: ${msg}`); process.exit(2); }

function readPage(path) {
  const buf = readFileSync(path);
  return (path.endsWith(".gz") ? gunzipSync(buf) : buf).toString("utf8");
}

function findFile(dir, name) {
  for (const p of [join(dir, `${name}.html`), join(dir, `${name}.html.gz`)]) if (existsSync(p)) return p;
  return null;
}

const DATA_BLOCK = /(<script type="application\/json" id="vibebiz-data">)[\s\S]*?(<\/script>)/;

function pageFor(dir, set, view, assembled) {
  dir = resolve(ROOT, dir);
  const ready = findFile(dir, `${set}--${view}`);
  if (ready) return readPage(ready);
  // The candidate must be the page assembled for this set: a full page would hide a missing part.
  if (assembled) die(`no page ${set}--${view} in ${dir}; assemble it with scripts/build_templates.py --assemble`);
  const full = findFile(dir, view);
  if (!full) die(`no page for ${set}--${view} or ${view} in ${dir}`);
  const html = readPage(full);
  if (!DATA_BLOCK.test(html)) die(`${full} has no vibebiz-data block`);
  const json = JSON.stringify(JSON.parse(readFileSync(join(ROOT, SETS[set]), "utf8")), null, 2).replace(/</g, "\\u003c");
  return html.replace(DATA_BLOCK, (_, open, close) => `${open}\n${json}\n${close}`);
}

// ---- CDP over the built-in WebSocket ----

class Browser {
  static async connect() {
    let info;
    try { info = await (await fetch(`${CDP}/json/version`, { signal: AbortSignal.timeout(3000) })).json(); }
    catch { die(`the shared Chromium does not answer at ${CDP}; start it (shared-browser skill) and run again`); }
    const b = new Browser();
    b.ws = new WebSocket(info.webSocketDebuggerUrl);
    b.ws.binaryType = "arraybuffer";
    b.next = 1; b.wait = new Map(); b.events = [];
    b.ws.onmessage = (e) => {
      const m = JSON.parse(typeof e.data === "string" ? e.data : Buffer.from(e.data).toString("utf8"));
      if (m.id && b.wait.has(m.id)) {
        const { ok, fail } = b.wait.get(m.id); b.wait.delete(m.id);
        m.error ? fail(new Error(`${m.error.message} ${m.error.data || ""}`)) : ok(m.result);
      } else if (m.method) for (const h of b.events) h(m);
    };
    await new Promise((ok, fail) => { b.ws.onopen = ok; b.ws.onerror = () => fail(new Error("websocket error")); });
    return b;
  }
  send(method, params = {}, sessionId) {
    const id = this.next++;
    this.ws.send(JSON.stringify({ id, method, params, sessionId }));
    return new Promise((ok, fail) => this.wait.set(id, { ok, fail }));
  }
  once(sessionId, method, ms = 60000) {
    return new Promise((ok, fail) => {
      const t = setTimeout(() => { this.events = this.events.filter((x) => x !== h); fail(new Error(`timeout waiting for ${method}`)); }, ms);
      const h = (m) => { if (m.sessionId === sessionId && m.method === method) { clearTimeout(t); this.events = this.events.filter((x) => x !== h); ok(m.params); } };
      this.events.push(h);
    });
  }
}

// ---- in-page collection ----

// Every element in document order, keyed by its path of child indices; pseudo-elements
// count when their computed content makes them generated. Values are strings indexed
// into one table to keep the transfer small.
const COLLECT = `(() => {
  const table = [], index = new Map();
  const id = (s) => { let i = index.get(s); if (i === undefined) { i = table.length; table.push(s); index.set(s, i); } return i; };
  const props = Array.from(getComputedStyle(document.documentElement));
  const out = [];
  const walk = (el, path) => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const name = el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + (typeof el.className === "string" && el.className ? "." + el.className.trim().split(/\\s+/).join(".") : "");
    const shown = el.getClientRects().length > 0; // an element without a box has no place to add the scroll to
    out.push([path, name, props.map((p) => id(el === document.documentElement && p in window.__m6root ? window.__m6root[p] : cs.getPropertyValue(p))), [shown ? r.x + scrollX : 0, shown ? r.y + scrollY : 0, r.width, r.height].map((n) => Math.round(n * 100) / 100)]);
    for (const pe of ["::before", "::after"]) {
      const ps = getComputedStyle(el, pe);
      const c = ps.getPropertyValue("content");
      if (c !== "none" && c !== "normal") out.push([path + pe, name + pe, props.map((p) => id(ps.getPropertyValue(p))), null]);
    }
    let i = 0;
    for (const ch of el.children) walk(ch, path + "/" + (i++));
  };
  walk(document.documentElement, "0");
  const d = document.documentElement;
  return JSON.stringify({ props, table, out, size: [Math.max(d.scrollWidth, document.body ? document.body.scrollWidth : 0), Math.max(d.scrollHeight, document.body ? document.body.scrollHeight : 0)] });
})()`;

const SETTLE = `(async () => {
  await document.fonts.ready;
  for (const img of document.images) if (!img.complete) await new Promise((r) => { img.onload = img.onerror = r; });
  const frames = () => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
  await frames();
  for (const a of document.getAnimations()) { try { a.effect && a.effect.getTiming().iterations === Infinity ? a.cancel() : a.finish(); } catch { a.cancel(); } }
  if (document.activeElement && document.activeElement.blur) document.activeElement.blur();
  getSelection().removeAllRanges();
  // The board deck's smooth scrolling and scroll snapping leave the page scrolled by a
  // varying amount after load. Both stay off while measuring and capturing; COLLECT
  // reports the page's own values for the root.
  const root = document.documentElement, rs = getComputedStyle(root);
  window.__m6root = { "scroll-snap-type": rs.getPropertyValue("scroll-snap-type"), "scroll-behavior": rs.getPropertyValue("scroll-behavior") };
  for (const p in window.__m6root) root.style.setProperty(p, p === "scroll-behavior" ? "auto" : "none", "important");
  for (let still = 0, n = 0; still < 3; n++) {
    if (n > 60) throw new Error("page did not stay at the top: " + scrollX + "," + scrollY);
    if (scrollX || scrollY) { still = 0; scrollTo({ left: 0, top: 0, behavior: "instant" }); } else still++;
    await new Promise((r) => requestAnimationFrame(r));
  }
  return true;
})()`;

async function load(br, ctx, url, mode) {
  const m = MODES[mode];
  const { targetId } = await br.send("Target.createTarget", { url: "about:blank", browserContextId: ctx });
  try {
    const { sessionId: s } = await br.send("Target.attachToTarget", { targetId, flatten: true });
    await br.send("Page.enable", {}, s);
    await br.send("Emulation.setDeviceMetricsOverride", { width: m.width, height: m.height, deviceScaleFactor: m.scale, mobile: m.mobile }, s);
    await br.send("Emulation.setTouchEmulationEnabled", { enabled: m.mobile, maxTouchPoints: m.mobile ? 5 : 1 }, s);
    await br.send("Emulation.setEmulatedMedia", { media: m.media, features: [{ name: "prefers-color-scheme", value: m.scheme }] }, s);
    await br.send("Emulation.setScrollbarsHidden", { hidden: true }, s);
    await br.send("Emulation.setFocusEmulationEnabled", { enabled: false }, s);
    // Transitions start only on a style change after first paint; the page sets its
    // look from data before load, and SETTLE finishes any animation that still runs.
    const loaded = br.once(s, "Page.loadEventFired");
    await br.send("Page.navigate", { url }, s);
    await loaded;
    // The media set on the blank page is sometimes lost when the browser moves to the file:
    // set it again until the page reports it, or the two sides are measured in different media.
    const inMode = `matchMedia("${m.media}").matches && matchMedia("(prefers-color-scheme: ${m.scheme})").matches`;
    for (let n = 0; !(await br.send("Runtime.evaluate", { expression: inMode, returnByValue: true }, s)).result.value; n++) {
      if (n > 20) throw new Error(`${mode}: the page never took the emulated media`);
      await br.send("Emulation.setEmulatedMedia", { media: "" }, s);
      await br.send("Emulation.setEmulatedMedia", { media: m.media, features: [{ name: "prefers-color-scheme", value: m.scheme }] }, s);
    }
    const settled = await br.send("Runtime.evaluate", { expression: SETTLE, awaitPromise: true, returnByValue: true }, s);
    if (settled.exceptionDetails) throw new Error(`settle failed: ${settled.exceptionDetails.exception?.description || settled.exceptionDetails.text}`);
    const r = await br.send("Runtime.evaluate", { expression: COLLECT, returnByValue: true }, s);
    if (r.exceptionDetails) throw new Error(`collect failed: ${r.exceptionDetails.text}`);
    const page = JSON.parse(r.result.value);
    page.tiles = [];
    const [w, h] = page.size;
    for (let y = 0; y < h; y += TILE) {
      const shot = await br.send("Page.captureScreenshot", { format: "png", captureBeyondViewport: true, clip: { x: 0, y, width: w, height: Math.min(TILE, h - y), scale: 1 } }, s);
      page.tiles.push(Buffer.from(shot.data, "base64"));
    }
    return page;
  } finally {
    await br.send("Target.closeTarget", { targetId }).catch(() => {});
  }
}

// ---- PNG decoding (8-bit RGB/RGBA, non-interlaced, as Chromium writes) ----

function decodePng(buf) {
  let p = 8, w, h, ct, idat = [];
  while (p < buf.length) {
    const len = buf.readUInt32BE(p), type = buf.toString("latin1", p + 4, p + 8), d = buf.subarray(p + 8, p + 8 + len);
    if (type === "IHDR") { w = d.readUInt32BE(0); h = d.readUInt32BE(4); ct = d[9]; if (d[8] !== 8 || d[12] !== 0 || (ct !== 2 && ct !== 6)) throw new Error("unsupported PNG"); }
    else if (type === "IDAT") idat.push(d);
    else if (type === "IEND") break;
    p += 12 + len;
  }
  const bpp = ct === 6 ? 4 : 3, stride = w * bpp, raw = inflateSync(Buffer.concat(idat)), px = Buffer.alloc(h * stride);
  for (let y = 0; y < h; y++) {
    const f = raw[y * (stride + 1)], src = y * (stride + 1) + 1, row = y * stride, up = row - stride;
    for (let x = 0; x < stride; x++) {
      const a = x >= bpp ? px[row + x - bpp] : 0, b = y ? px[up + x] : 0, c = x >= bpp && y ? px[up + x - bpp] : 0;
      let v = raw[src + x];
      if (f === 1) v += a; else if (f === 2) v += b; else if (f === 3) v += (a + b) >> 1;
      else if (f === 4) { const pa = Math.abs(b - c), pb = Math.abs(a - c), pc = Math.abs(a + b - 2 * c); v += pa <= pb && pa <= pc ? a : pb <= pc ? b : c; }
      px[row + x] = v & 255;
    }
  }
  return { w, h, bpp, px };
}

function pixelDiff(aTiles, bTiles, cssWidth) {
  let diff = 0, first = null;
  for (let t = 0; t < Math.max(aTiles.length, bTiles.length); t++) {
    if (aTiles[t] && bTiles[t] && aTiles[t].equals(bTiles[t])) continue;
    const A = aTiles[t] ? decodePng(aTiles[t]) : { w: 0, h: 0 }, B = bTiles[t] ? decodePng(bTiles[t]) : { w: 0, h: 0 };
    const w = Math.min(A.w, B.w), h = Math.min(A.h, B.h);
    let n = A.w * A.h + B.w * B.h - 2 * w * h; // pixels only one side has
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const i = (y * A.w + x) * A.bpp, j = (y * B.w + x) * B.bpp;
      if (A.px[i] !== B.px[j] || A.px[i + 1] !== B.px[j + 1] || A.px[i + 2] !== B.px[j + 2] || (A.bpp === 4 ? A.px[i + 3] : 255) !== (B.bpp === 4 ? B.px[j + 3] : 255)) {
        n++;
        if (!first) { const s = A.w / cssWidth; first = { x: Math.round(x / s), y: Math.round(y / s) + t * TILE }; }
      }
    }
    diff += n;
  }
  return { diff, first };
}

function compare(a, b) {
  const r = { elements: [a.out.length, b.out.length], page_size: [a.size, b.size], markup: 0, styles: 0, boxes: 0, pixels: 0,
    first: { markup: [], styles: [], boxes: [], pixels: [] } };
  const note = (k, s) => { r[k]++; if (r.first[k].length < SHOW) r.first[k].push(s); };
  const map = a.props.map((p) => b.props.indexOf(p)); // the same browser gives the identity
  const bByPath = new Map(b.out.map((e) => [e[0], e]));
  const aPaths = new Set(a.out.map((e) => e[0]));
  for (const e of b.out) if (!aPaths.has(e[0])) note("markup", `only in candidate: ${e[1]} (${e[0]})`);
  for (const [path, name, vals, box] of a.out) {
    const o = bByPath.get(path);
    if (!o) { note("markup", `only in baseline: ${name} (${path})`); continue; }
    if (o[1] !== name) note("markup", `element differs at ${path}: ${name} -> ${o[1]}`);
    for (let i = 0; i < vals.length; i++) {
      const va = a.table[vals[i]], vb = map[i] < 0 ? undefined : b.table[o[2][map[i]]];
      if (va !== vb) note("styles", `${name} (${path}) ${a.props[i]}: ${va} -> ${vb}`);
    }
    if (box && box.some((n, i) => n !== o[3][i])) note("boxes", `${name} (${path}): [${box}] -> [${o[3]}]`);
  }
  const px = pixelDiff(a.tiles, b.tiles, a.size[0]);
  r.pixels = px.diff; // device pixels
  if (px.first) r.first.pixels.push(`first differing pixel near x=${px.first.x}, y=${px.first.y} (CSS px)`);
  return r;
}

async function main() {
  const a = args();
  const br = await Browser.connect();
  const { browserContextId: ctx } = await br.send("Target.createBrowserContext", {});
  const tmp = mkdtempSync(join(tmpdir(), "vibebiz-m6-"));
  const out = resolve(a.out || join(tmp, "m6-result.json"));
  const results = [];
  let failed = false;
  const started = Date.now();
  try {
    for (const set of a.sets) for (const view of a.views) {
      // Same-length paths: <tmp>/a/ and <tmp>/b/ with one file name.
      const files = { a: join(tmp, "a", `${set}--${view}.html`), b: join(tmp, "b", `${set}--${view}.html`) };
      for (const [side, dir] of [["a", a.baseline], ["b", a.candidate]]) {
        mkdirSync(dirname(files[side]), { recursive: true });
        writeFileSync(files[side], pageFor(dir, set, view, side === "b"));
      }
      for (const mode of a.modes) {
        const t = Date.now();
        const base = await load(br, ctx, pathToFileURL(files.a).href, mode);
        const cand = await load(br, ctx, pathToFileURL(files.b).href, mode);
        const r = { set, view, mode, ...compare(base, cand) };
        if (a.captures && set === a.sets[0]) {
          mkdirSync(resolve(a.captures), { recursive: true });
          for (const [side, page] of [["baseline", base], ["candidate", cand]])
            page.tiles.forEach((png, i) => writeFileSync(resolve(a.captures, `${view}--${mode}--${side}${page.tiles.length > 1 ? `-${String(i + 1).padStart(2, "0")}` : ""}.png`), png));
        }
        if (r.markup || r.styles || r.boxes || r.pixels || r.page_size[0].join() !== r.page_size[1].join()) failed = true;
        results.push(r);
        console.log(`${set} ${view} ${mode}: elements ${r.elements.join("/")}, markup ${r.markup}, styles ${r.styles}, boxes ${r.boxes}, pixels ${r.pixels}, size ${r.page_size.map((s) => s.join("x")).join("/")} (${((Date.now() - t) / 1000).toFixed(1)} s)`);
        for (const [k, list] of Object.entries(r.first)) for (const f of list) console.log(`  ${k}: ${f}`);
      }
    }
  } finally {
    await br.send("Target.disposeBrowserContext", { browserContextId: ctx }).catch(() => {});
    br.ws.close();
    rmSync(join(tmp, "a"), { recursive: true, force: true });
    rmSync(join(tmp, "b"), { recursive: true, force: true });
  }
  writeFileSync(out, JSON.stringify({ baseline: a.baseline, candidate: a.candidate, seconds: Math.round((Date.now() - started) / 1000), pass: !failed, results }, null, 2) + "\n");
  console.log(`${failed ? "DIFFERENCES FOUND" : "no differences"}; result ${out}`);
  process.exit(failed ? 1 : 0);
}

main().catch((e) => { console.error(`visual_parity: ${e.stack || e}`); process.exit(2); });
