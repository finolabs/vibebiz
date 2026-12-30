"""The requirements document made from a designed source (exports/doc.src.html) and exports/data.json, for pack.py
beside it (spec 013). It extends the deck's reader in deck.py: the same allowed markup, figure tokens, `data-drawn`,
estimate label and checks of the style; on top of them the recorded wording of the document's items is filled from
text tokens, and every item, every id and every section of the data must be on the page.

build() reads and writes no file. `import deck` finds deck.py beside it, or the module pack.py has already loaded.
"""
import json
import re

import deck

# A figure ({{N-08}}, {{N-08|tr}}) or a recorded text ({{FR-001}}, {{US-1.2.given}}, {{Q-001.owner}}).
TOKEN = re.compile(r"\{\{\s*([A-Za-z0-9._-]+)\s*(?:\|\s*(v|tr|tỷ)\s*)?\}\}")
# The ids of records the document's sections carry or mention; each must be on the page as visible text.
RECORD = re.compile(r"\b(?:FR|SC|A|Q|D)-\d+\b")
# Ids and token names typed on the page, which are not loose figures.
NAMES = re.compile(r"\b[A-Z]{1,3}-\d+(?:\.\d+)*\b")
TOP = {"header", "nav", "section", "aside", "footer"}
OWNER = {"vi": "chủ ý tưởng", "en": "the idea's owner"}
BASE = """*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"VB Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
html body>.draft-mark{display:block!important;position:fixed!important;top:12px;right:12px;padding:2px 10px;background:#111;color:#fff;font-size:15px;line-height:22px;font-weight:600}
@page{size:A4;margin:16mm;@bottom-right{content:counter(page);font:10pt "VB Sans",system-ui,sans-serif}}
@media print{html body>.draft-mark{display:none!important}thead{display:table-header-group}tr,figure,svg,img{break-inside:avoid}h1,h2,h3,h4,h5,h6,caption{break-after:avoid}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
"""
# The running mark of a draft on every printed sheet.
DRAFT_SHEET = '@page{@top-right{content:"%s";font:600 10pt "VB Sans",system-ui,sans-serif}}\n'
CHECK = r"""// figures: the arithmetic of the figures line, on plain numbers and strings.
function figure(t){return /^[-+−]?\d[\d.,\s]*\s?[^\s\d]{0,10}$/.test(t);}
function mostly(texts){var t=texts.filter(function(x){return x&&!/^[—–-]$/.test(x);}),n=t.filter(figure).length;return n>=2&&n*2>t.length;}
function ragged(edges){return Math.max.apply(null,edges)-Math.min.apply(null,edges)>1;}
// end figures
function right(d){var r=document.createRange();r.selectNodeContents(d);return r.getBoundingClientRect().right;}
function named(e){var c=(e.getAttribute('class')||'').trim();return e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(c?'.'+c.split(/\s+/).join('.'):'');}
window.docCheck=function(){
  var out=[],W=document.documentElement.clientWidth;
  document.querySelectorAll('.estimate>span,.draft-mark').forEach(function(m){
    if(seen(m,1)<12.7)out.push('hidden label: '+m.textContent);});
  [].forEach.call(document.body.children,function(s){
    if(s.tagName==='SCRIPT')return;
    var where=s.id||s.tagName.toLowerCase(),boxes=[],w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT),n;
    while((n=w.nextNode())){
      var t=n.textContent.trim();if(!t)continue;
      n.parentElement.scrollIntoView({block:'center',behavior:'instant'});
      var r=document.createRange();r.selectNodeContents(n);
      var rects=[].filter.call(r.getClientRects(),function(q){return q.width>=1;});
      if(!rects.length)continue;
      var size=seen(n.parentElement,1);
      if(size+0.3<13)out.push(where+' small '+size+'px: '+t.slice(0,40));
      var style=getComputedStyle(n.parentElement),svg=n.parentElement.ownerSVGElement,ink=rgb(svg?style.fill:style.color);
      rects.forEach(function(q){
        [0.05,0.5,0.95].some(function(f){
          var g=pair(n.parentElement,ink,q.left+q.width*f,q.top+q.height/2);
          var A=lum(g[0]),B=lum(g[1]),c=(Math.max(A,B)+0.05)/(Math.min(A,B)+0.05);
          if(c<(size>=24?3:4.5)){out.push(where+' contrast '+c.toFixed(1)+': '+t.slice(0,40));return true;}return false;});
        var trim=Math.max(0,(q.height-size*0.72)/2);
        var x={l:q.left+scrollX,r:q.right+scrollX,t:q.top+scrollY+trim,b:q.bottom+scrollY-trim,s:t,n:n};
        boxes.forEach(function(y){if(y.n!==n&&Math.min(x.r,y.r)-Math.max(x.l,y.l)>2&&Math.min(x.b,y.b)-Math.max(x.t,y.t)>2)out.push(where+' overlap: '+y.s.slice(0,30)+' / '+t.slice(0,30));});
        boxes.push(x);});
    }
    crossings(s,1).forEach(function(c){out.push(where+c);});});
  // Cells laid out as blocks (a narrow screen) are not a column.
  [].forEach.call(document.querySelectorAll('table'),function(tb,ti){
    var rows=[].slice.call(tb.rows),cols=0;rows.forEach(function(r){cols=Math.max(cols,r.cells.length);});
    for(var c=0;c<cols;c++){
      var cells=[],head=null;
      rows.forEach(function(r){var d=r.cells[c];if(!d||getComputedStyle(d).display!=='table-cell')return;
        if(r.parentElement.tagName==='THEAD')head=d;else cells.push(d);});
      if(!mostly(cells.map(function(d){return d.textContent.trim();})))continue;
      var edges=cells.filter(function(d){return figure(d.textContent.trim());}).concat(head?[head]:[]).map(right);
      if(ragged(edges))out.push('figures: '+(tb.id||'table '+(ti+1))+' column '+(c+1)+(head?' ('+head.textContent.trim().slice(0,30)+')':''));}});
  // Content past the page's width, outside a container that scrolls sideways; the outermost element is named.
  [].forEach.call(document.body.querySelectorAll('*'),function(e){
    var b=e.getBoundingClientRect();if(!b.width||(b.right+scrollX<=W+1&&b.left+scrollX>=-1))return;
    for(var p=e.parentElement;p&&p!==document.body;p=p.parentElement){
      var o=getComputedStyle(p).overflowX,pb=p.getBoundingClientRect();
      if(o==='auto'||o==='scroll'||pb.right+scrollX>W+1||pb.left+scrollX<-1)return;}
    out.push('wide: '+named(e));});
  return out.length?out.join('\n'):'ok';};
"""
SCRIPT = "(function(){\n" + deck.SHARED_SCRIPT + CHECK + "})();"


def records(tech, words="vi"):
    """{token: recorded text} for the items of the document's sections that are not copies of board blocks, in order:
    stories (US-n), items with an id (FR-, SC-, A-, Q- and the question's owner), lines of the non-functional list
    (NF-n), key entities (E-n) and glossary terms (T-n)."""
    texts, count = {}, {"US": 0, "NF": 0, "E": 0, "T": 0}

    def put(token, value):
        if isinstance(value, str) and value.strip():
            texts[token] = value

    for section in tech.get("sections") or ():
        if not isinstance(section, dict) or not isinstance(section.get("content"), list):
            continue
        sid = section.get("id")
        for block in section["content"]:
            if not isinstance(block, dict) or block.get("mirror_of"):
                continue
            kind = block.get("type")
            for item in block.get("items") or ():
                if kind == "stories" and isinstance(item, dict):
                    count["US"] += 1
                    us = "US-%d" % count["US"]
                    put(us + ".title", item.get("title"))
                    put(us + ".why", item.get("why"))
                    for m, scenario in enumerate(item.get("scenarios") or (), 1):
                        for part in ("given", "when", "then"):
                            put("%s.%d.%s" % (us, m, part), (scenario or {}).get(part))
                elif kind in ("list", "questions") and isinstance(item, dict) and \
                        re.fullmatch(r"[A-Z]+-\d+", str(item.get("id"))):
                    put(item["id"], item.get("text"))
                    if kind == "questions":
                        owner = item.get("owner")
                        put(item["id"] + ".owner", OWNER[words] if owner == "user" else owner)
                elif kind == "list" and isinstance(item, str) and sid == "non-functional":
                    count["NF"] += 1
                    put("NF-%d" % count["NF"], item)
                elif kind == "defs" and isinstance(item, dict) and sid in ("key-entities", "glossary"):
                    letter = "E" if sid == "key-entities" else "T"
                    count[letter] += 1
                    put("%s-%d.term" % (letter, count[letter]), item.get("term"))
                    put("%s-%d.meaning" % (letter, count[letter]), item.get("meaning"))
    return texts


def mentioned(tech):
    """The record ids the document's sections carry or mention, in order."""
    def bare(node):  # source_fields is a trace no reader sees
        if isinstance(node, dict):
            return {k: bare(v) for k, v in node.items() if k != "source_fields"}
        return [bare(v) for v in node] if isinstance(node, list) else node
    return list(dict.fromkeys(RECORD.findall(json.dumps(bare(tech), ensure_ascii=False))))


class Document(deck.Slides):
    """Reads the parts of the document (a header, the contents, the sections) and writes each one again as the deck's
    reader writes a slide, filling text tokens with the recorded wording."""
    KIND, NOUN, ROLES, TOKEN, VOID = "doc", "the document", ("estimate",), TOKEN, {"br", "col"}
    IDS = False
    TAGS = deck.TAGS | {"header", "nav", "main", "aside", "h5", "h6", "caption", "colgroup", "col", "a"}
    SHAPE = "the source is a <header>, a <nav> and one <section> after another"

    def __init__(self, figures, texts, lang, words, waiting):
        super().__init__(figures, lang, words, waiting, False)
        self.texts, self.placed, self.seen = texts, set(), []
        self.name, self.tag, self.ids, self.links, self.sections = "header", None, set(), [], []

    @property
    def where(self):
        return self.name

    def stop(self, code, words):
        super().stop(code.replace("deck-", "doc-", 1), words)

    def top(self, tag, classes):
        return tag in TOP if not self.open else tag != "section"

    def handle_starttag(self, tag, attrs, closed=False):
        self.flush()
        at = {k: v or "" for k, v in attrs}
        first, in_nav = not self.open, any(t == "nav" for t, _, _ in self.open)
        if first and tag in TOP:
            self.tag, self.name = tag, "section " + (at.get("id") or "without id") if tag == "section" else tag
        super().handle_starttag(tag, attrs, closed)
        if at.get("id"):
            self.ids.add(at["id"])
        if first and tag == "section":
            self.sections.append(at.get("id"))
        if tag == "a" and "href" in at:
            self.links.append((self.where, at["href"], in_nav))

    def flush(self):
        if self.open and self.text and not any(t in deck.UNSEEN for t, _, _ in self.open):
            self.seen.append(self.TOKEN.sub(" ", self.text))
        super().flush()

    def fill(self, match, hidden):
        key = match[1]
        if key not in self.texts:
            if "." in key and key not in self.figures:
                self.stop("doc-token", "has {{%s}}, which names no recorded item" % key)
                return ""
            return super().fill(match, hidden)
        if match[2]:
            self.stop("doc-token", "has {{%s|%s}}: a recorded text takes no form" % (key, match[2]))
        if not hidden:
            self.placed.add(key)
        text = deck.TOKEN.sub(lambda m: deck.Slides.fill(self, m, hidden), self.texts[key])
        if not hidden:
            self.seen.append(text)
        return text

    def finish(self):
        self.words_on = [NAMES.sub(" ", w) for w in self.words_on]
        super().finish()

    def wrap(self, body, mark):
        return body + mark + "</%s>" % self.tag


def build(source, raw, shared_css, tech_refs):
    """(page or None, stops, notes) for the designed `source`, the text `raw` of data.json, the plugin's CSS that
    holds the embedded fonts, and the ids of every figure the tech data names."""
    data = json.loads(raw)
    idea, tech = data["idea"], data["tech"]
    lang = str(idea.get("language", "vi"))
    words = "vi" if lang.lower().startswith("vi") else "en"
    texts = records(tech, words)
    doc = Document({n["id"]: n for n in data["numbers"]}, texts, lang, words,
                   idea.get("estimate_status") == "not-tech-reviewed")
    stops, notes = doc.stops, doc.notes
    style = deck.read(doc, source)
    if not doc.pages:
        stops.append("doc-empty: no <section> found")
    shown = " ".join(doc.seen)
    stops += ["doc-missing: {{%s}}" % key for key in texts if key not in doc.placed]
    stops += ["doc-missing: " + rid for rid in mentioned(tech) if not re.search(r"\b%s\b" % rid, shown)]
    for section in tech.get("sections") or ():
        sid = section.get("id") if isinstance(section, dict) else None
        if not sid:
            continue
        held = doc.sections.count(sid)
        if held != 1:
            stops.append("doc-section: %s is the id of %d sections; it needs exactly one" % (sid, held))
        elif not any(href == "#" + sid and nav for _, href, nav in doc.links):
            stops.append("doc-section: %s has no link in the <nav>" % sid)
    for where, href, _ in doc.links:
        if href.startswith("#") and href[1:] not in doc.ids:
            stops.append("doc-markup: %s links to %s, which names no id on the page" % (where, href))
    left = sorted(set(tech_refs) - doc.used)
    if left:
        notes.append("note: left out, figures of the tech data neither printed nor in a data-drawn: " + ", ".join(left))
    if stops:
        return None, stops, notes
    base = BASE
    body = "\n".join(doc.pages)
    if idea.get("draft") is True:
        base += DRAFT_SHEET % deck.DRAFT[words]
        body += ('\n<span class="draft-mark" style="z-index:99!important;%s">%s</span>' % (deck.SHOWN, deck.DRAFT[words]))
    return deck.write(raw, shared_css, base, style, body, SCRIPT), stops, notes
