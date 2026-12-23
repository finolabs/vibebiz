"""The board page made from a designed source (exports/deck.src.html) and exports/data.json, for pack.py beside it.

build() reads and writes no file: pack.py opens the idea folder and hands over the texts.
"""
import base64
import decimal
import hashlib
import html
import json
import re
from html.parser import HTMLParser

TOKEN = re.compile(r"\{\{\s*([A-Za-z0-9._-]+)\s*(?:\|\s*(v|tr|tỷ)\s*)?\}\}")
SCALE = {"tr": 10 ** 6, "tỷ": 10 ** 9}
BASE = """*{box-sizing:border-box;margin:0;padding:0}
html{background:#d9d9de}
body{font-family:"VB Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.deck-bar{width:calc(1280px*var(--z,1));max-width:calc(100% - 32px);margin:0 auto;padding:16px 0}
.deck-bar button{font:600 15px/22px "VB Sans",system-ui,sans-serif;color:#fff;background:#1f1f23;border:0;border-radius:6px;padding:8px 20px;cursor:pointer}
.deck-bar button:focus-visible{outline:3px solid #1f1f23;outline-offset:3px}
.frame{width:calc(1280px*var(--z,1));height:calc(720px*var(--z,1));margin:0 auto 40px;overflow:hidden}
@media screen{html.presenting{background:#111;overflow:hidden}html.presenting body>*{display:none}html.presenting .frame.on{display:block;position:fixed;left:50%;top:50%;margin:0;transform:translate(-50%,-50%)}}
.slide{position:relative;width:1280px;height:720px;overflow:hidden;background:#fff;transform:scale(var(--z,1));transform-origin:0 0}
.foot{position:absolute;left:64px;right:64px;bottom:28px;display:flex;justify-content:space-between;gap:32px;font-size:13px;line-height:18px}
svg{display:block;overflow:visible}
.draft-mark{position:absolute;top:20px;right:64px;padding:2px 10px;background:#111;color:#fff;font-size:15px;line-height:22px;font-weight:600}
@media print{@page{size:1280px 720px;margin:0}html{background:none}.deck-bar{display:none}.frame{margin:0;width:1280px;height:720px;break-after:page}.slide{transform:none}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
"""
# The page script: the deck's scaling and presenting, the measures both pages share (doc.py uses them), then
# deckCheck(). The page scrolls freely; keys are taken only while presenting, and P starts it.
DECK_KEYS = """var R=document.documentElement,on=-1,last=-1;
function fit(){R.style.setProperty('--z',Math.min(innerWidth/1280,innerHeight/720));}
fit();addEventListener('resize',fit);
// keys: what a key does while presenting, and the slide nearest the middle, on plain numbers.
function step(k,at,n){var d={ArrowRight:1,ArrowDown:1,PageDown:1,' ':1,ArrowLeft:-1,ArrowUp:-1,PageUp:-1}[k];
  return k==='Escape'?-1:k==='Home'?0:k==='End'?n-1:d?Math.max(0,Math.min(n-1,at+d)):null;}
function nearest(spans,mid){var at=0,best=1e9;spans.forEach(function(s,i){var d=Math.abs((s[0]+s[1])/2-mid);if(d<best){best=d;at=i;}});return at;}
// end keys
function frames(){return [].slice.call(document.querySelectorAll('.frame'));}
function show(i){on=i;frames().forEach(function(f,j){f.classList.toggle('on',j===i);});}
function quietly(p){if(p&&p.catch)p.catch(function(){});}
function back(){var f=frames()[last];if(f)f.scrollIntoView({block:'center',behavior:'instant'});}
function present(){var f=frames();if(on>=0||!f.length)return;
  show(nearest(f.map(function(x){var b=x.getBoundingClientRect();return [b.top,b.bottom];}),innerHeight/2));
  R.classList.add('presenting');try{quietly(R.requestFullscreen&&R.requestFullscreen());}catch(e){}}
function leave(){if(on<0)return;last=on;show(-1);R.classList.remove('presenting');
  if(document.fullscreenElement){try{quietly(document.exitFullscreen());}catch(e){back();}}else back();}
addEventListener('fullscreenchange',function(){
  if(document.fullscreenElement){if(on<0)try{quietly(document.exitFullscreen());}catch(e){}}else if(on>=0)leave();else back();});
var button=document.querySelector('.deck-bar button');if(button)button.addEventListener('click',present);
addEventListener('click',function(e){if(on>=0&&e.target.closest&&e.target.closest('.frame'))show(step('ArrowRight',on,frames().length));});
addEventListener('keydown',function(e){
  var t=e.target;if(e.ctrlKey||e.altKey||e.metaKey||e.defaultPrevented||t&&(t.isContentEditable||/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)))return;
  if(on<0){if(e.key==='p'||e.key==='P'){e.preventDefault();present();}return;}
  var i=step(e.key,on,frames().length);if(i===null)return;e.preventDefault();if(i<0)leave();else show(i);});
"""
SHARED_SCRIPT = """var pen=document.createElement('canvas').getContext('2d',{willReadFrequently:true}),known={};
function rgb(c){if(known[c])return known[c];pen.clearRect(0,0,1,1);pen.fillStyle='#0000';pen.fillStyle=c||'#0000';pen.fillRect(0,0,1,1);
  var d=pen.getImageData(0,0,1,1).data;return known[c]=[d[0],d[1],d[2],d[3]/255];}
function over(a,b,k){k*=a[3];return [0,1,2].map(function(i){return a[i]*k+b[i]*(1-k);});}
function lum(c){var v=c.map(function(x){x/=255;return x<=0.03928?x/12.92:Math.pow((x+0.055)/1.055,2.4);});return 0.2126*v[0]+0.7152*v[1]+0.0722*v[2];}
function mix(a,b,k){return a.map(function(v,i){return v*k+b[i]*(1-k);});}
// [text colour, ground colour] as painted at a point: every group is composed first, then its opacity applied once.
function pair(e,ink,x,y){
  var chain=[],hits=document.elementsFromPoint(x,y).reverse().filter(function(o){return o===e||!o.closest('text');}),p,top=hits.indexOf(e);
  for(p=e;p&&p.nodeType===1;p=p.parentElement)chain.unshift(p);
  function kids(el){var s=[];hits.forEach(function(o){
    while(o&&o.parentElement!==el)o=o.parentElement;
    if(o&&chain.indexOf(o)<0&&s.indexOf(o)<0)s.push(o);});return s;}
  function coat(el,two){if(hits.indexOf(el)<0)return two;
    var c=getComputedStyle(el),svg=el.ownerSVGElement,f=rgb(svg?c.fill:c.backgroundColor);
    return two.map(function(g){return over(f,g,svg?+c.fillOpacity:1);});}
  function fade(el,two,under){var k=+getComputedStyle(el).opacity;return two.map(function(c,i){return mix(c,under[i],k);});}
  function group(el,under){return fade(el,kids(el).reduce(function(two,c){return group(c,two);},coat(el,under)),under);}
  function paint(i,base){
    var el=chain[i],under=[base,base],two=el.ownerSVGElement?under:coat(el,under),high=[];
    kids(el).forEach(function(c){
      if(top>=0&&hits.findIndex(function(o){return c.contains(o);})>top)high.push(c);else two=group(c,two);});
    two=i<chain.length-1?paint(i+1,two[1]):[over(ink,two[1],e.ownerSVGElement?+getComputedStyle(e).fillOpacity:1),two[1]];
    return fade(el,high.reduce(function(t,c){return group(c,t);},two),under);}
  return paint(0,[255,255,255]);}
// The font size a reader gets on the 1280 px slide, after every transform and viewBox.
function seen(e,k){
  var m=e.ownerSVGElement&&e.getScreenCTM(),b=e.getBoundingClientRect(),w=e.offsetWidth,h=e.offsetHeight;
  var by=m?Math.sqrt(Math.abs(m.a*m.d-m.b*m.c)):!w||!h?0:Math.abs(b.width/k-w)<=0.5&&Math.abs(b.height/k-h)<=0.5?k:Math.sqrt(b.width*b.height/w/h);
  return Math.round(parseFloat(getComputedStyle(e).fontSize)*by/k*10)/10;}
// crossing: the arithmetic of a connector's crossing, on plain numbers: points [x, y, visible] along one connector,
// inside(x, y) of one shape, box or line of text, and how deep inside a visible point must lie. A shape that holds
// every point is the line's ground.
function within(b,x,y){return x>=b.l&&x<=b.r&&y>=b.t&&y<=b.b;}
function deep(inside,x,y,r){for(var i=0;i<8;i++){var a=i*Math.PI/4;if(!inside(x+r*Math.cos(a),y+r*Math.sin(a)))return false;}return inside(x,y);}
function crosses(points,inside,r){
  if(points.every(function(p){return inside(p[0],p[1]);}))return false;
  return points.some(function(p){return p[2]&&deep(inside,p[0],p[1],r);});}
// end crossing
var UNDRAWN='defs,marker,symbol,clipPath,mask,pattern',FILLED=/^(rect|circle|ellipse|polygon|path)$/;
// Connectors: lines with class link, or inside a g with it, or with a marker.
function links(root){return [].filter.call(root.querySelectorAll('path,line,polyline'),function(e){
  if(e.closest(UNDRAWN)||!e.getClientRects().length)return false;var c=getComputedStyle(e);
  return e.classList.contains('link')||!!e.closest('g.link')||[c.markerStart,c.markerMid,c.markerEnd].some(function(m){return m&&m!=='none';});});}
// Shapes and boxes a connector may cross: drawn SVG shapes (a path only when filled or closed) and HTML boxes with a ground or a border.
function shapes(root){return [].filter.call(root.querySelectorAll('*'),function(o){
  var c=getComputedStyle(o),n=o.localName;
  if(o.closest(UNDRAWN)||c.visibility!=='visible'||!o.getClientRects().length)return false;
  if(o.ownerSVGElement)return FILLED.test(n)&&(n==='path'?c.fill!=='none'||/z$/i.test((o.getAttribute('d')||'').trim()):c.fill!=='none'||c.stroke!=='none');
  return n!=='svg'&&(rgb(c.backgroundColor)[3]>0||['Top','Right','Bottom','Left'].some(function(s){
    return parseFloat(c['border'+s+'Width'])>0&&rgb(c['border'+s+'Color'])[3]>0;}));});}
// The lines of text, each trimmed to the band its letters fill.
function words(root,k){var out=[],w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),n;
  while((n=w.nextNode())){var t=n.textContent.trim(),p=n.parentElement;
    if(!t||p.closest(UNDRAWN)||getComputedStyle(p).visibility!=='visible')continue;
    var r=document.createRange(),size=seen(p,k)*k;r.selectNodeContents(n);
    [].forEach.call(r.getClientRects(),function(q){if(q.width<1)return;var trim=Math.max(0,(q.height-size*0.72)/2);
      out.push({l:q.left,r:q.right,t:q.top+trim,b:q.bottom-trim,s:t});});}
  return out;}
// Whether an opaque shape or box painted after the connector hides it at a point.
function solid(o){var c=getComputedStyle(o),svg=o.ownerSVGElement;
  if(svg&&!FILLED.test(o.localName))return false;
  return rgb(svg?c.fill:c.backgroundColor)[3]*(svg?+c.fillOpacity:1)*+c.opacity>=0.99;}
function shown(e,x,y){return !document.elementsFromPoint(x,y).some(function(o){
  return o!==e&&!o.contains(e)&&(e.compareDocumentPosition(o)&4)&&solid(o);});}
// One line for each connector and what it crosses: points every 2 px in page coordinates, shapes by their own outline.
function crossings(root,k){
  var out=[],all=shapes(root);
  links(root).forEach(function(e,i){
    var b=e.getBoundingClientRect();if(b.top<0||b.bottom>innerHeight)e.scrollIntoView({block:'center',behavior:'instant'});
    var m=e.getScreenCTM(),len=e.getTotalLength(),n=Math.max(2,Math.ceil(len*Math.sqrt(Math.abs(m.a*m.d-m.b*m.c))/2)),pts=[];
    for(var j=0;j<=n;j++){var p=e.getPointAtLength(len*j/n).matrixTransform(m);pts.push([p.x,p.y,shown(e,p.x,p.y)]);}
    var own=e.closest('g.link')||e,name=own.id||e.id||own.textContent.trim().slice(0,30)||e.localName+' '+(i+1);
    function add(what){var line=' crossing: '+name+' / '+what;if(out.indexOf(line)<0)out.push(line);}
    all.forEach(function(o){if(own.contains(o))return;
      var r=o.getBoundingClientRect(),box={l:r.left,r:r.right,t:r.top,b:r.bottom},inv=o.ownerSVGElement&&o.getScreenCTM().inverse();
      if(!pts.some(function(p){return within(box,p[0],p[1]);}))return;
      if(crosses(pts,inv?function(x,y){return within(box,x,y)&&o.isPointInFill(new DOMPoint(x,y).matrixTransform(inv));}
          :function(x,y){return within(box,x,y);},3*k))
        add(o.id||(o.ownerSVGElement?o.parentNode:o).textContent.trim().slice(0,30)||o.localName);});
    words(root,k).forEach(function(q){if(crosses(pts,function(x,y){return within(q,x,y);},0))add(q.s.slice(0,30));});});
  return out;}
"""
DECK_CHECK = """window.deckCheck=function(){
  var out=[],was=R.classList.contains('presenting');R.classList.remove('presenting');
  document.querySelectorAll('.slide').forEach(function(s){
    s.scrollIntoView({block:'center',behavior:'instant'});
    var b=s.getBoundingClientRect(),k=b.width/1280,boxes=[],w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT),n;
    s.querySelectorAll('.estimate>span,.draft-mark').forEach(function(m){
      if(seen(m,k)<12.7)out.push(s.id+' hidden label: '+m.textContent);});
    while((n=w.nextNode())){
      var t=n.textContent.trim();if(!t)continue;
      var r=document.createRange();r.selectNodeContents(n);
      var size=seen(n.parentElement,k);
      if(size+0.3<(n.parentElement.closest('.foot')?13:15))out.push(s.id+' small '+size+'px: '+t.slice(0,40));
      var style=getComputedStyle(n.parentElement),svg=n.parentElement.ownerSVGElement,ink=rgb(svg?style.fill:style.color);
      [].forEach.call(r.getClientRects(),function(q){
        if(q.width<1)return;
        [0.05,0.5,0.95].some(function(f){
          var g=pair(n.parentElement,ink,q.left+q.width*f,q.top+q.height/2);
          var A=lum(g[0]),B=lum(g[1]),c=(Math.max(A,B)+0.05)/(Math.min(A,B)+0.05);
          if(c<(size>=24?3:4.5)){out.push(s.id+' contrast '+c.toFixed(1)+': '+t.slice(0,40));return true;}return false;});
        var h=q.height/k,trim=Math.max(0,(h-size*0.72)/2);
        var x={l:(q.left-b.left)/k,r:(q.right-b.left)/k,t:(q.top-b.top)/k+trim,b:(q.bottom-b.top)/k-trim,s:t,n:n};
        if(x.l<56||x.r>1226||x.t<24||x.b>704)out.push(s.id+' outside: '+t.slice(0,40));
        boxes.forEach(function(y){if(y.n!==n&&Math.min(x.r,y.r)-Math.max(x.l,y.l)>2&&Math.min(x.b,y.b)-Math.max(x.t,y.t)>2)out.push(s.id+' overlap: '+y.s.slice(0,30)+' / '+t.slice(0,30));});
        boxes.push(x);});
    }
    crossings(s,k).forEach(function(c){out.push(s.id+c);});});
  if(was)R.classList.add('presenting');
  return out.length?out.join('\\n'):'ok';};
"""
SCRIPT = "(function(){\n" + DECK_KEYS + SHARED_SCRIPT + DECK_CHECK + "})();"


def number(value, lang):
    """(text, exact): the value in the language's digits with at most two decimals, and whether nothing was rounded."""
    with decimal.localcontext() as context:
        context.prec, context.rounding = 60, decimal.ROUND_HALF_UP
        plain = f"{value:,.2f}".rstrip("0").rstrip(".")
        exact = decimal.Decimal(plain.replace(",", "")) == value
    return (plain if lang == "en" else plain.translate(str.maketrans(",.", ".,"))), exact


def drawn_value(fig):
    """A figure's value and unit as `data-drawn` writes them: 14%, 12 tuần; a value that is text stands in quotes."""
    value, unit = fig["value"], str(fig.get("unit") or "")
    text = f"'{value}'" if isinstance(value, str) else json.dumps(value)
    return " ".join((text + ("" if unit == "%" else " ") + unit).split())


# What a slide may hold. The page is written again from the parsed source, so nothing outside these lists reaches it.
TAGS = set("section div span p h1 h2 h3 h4 ul ol li dl dt dd b strong i em small sub sup br footer figure figcaption "
           "table thead tbody tr th td".split())
SVG_TAGS = set("svg g defs symbol use path rect circle ellipse line polyline polygon text tspan textpath pattern "
               "lineargradient radialgradient stop clippath mask marker title desc".split())
ATTRS = set("class id style role lang width height colspan rowspan viewbox preserveaspectratio x y x1 y1 x2 y2 cx cy r "
            "rx ry fx fy d dx dy points transform transform-origin href xmlns pathlength fill fill-opacity fill-rule "
            "clip-path clip-rule mask opacity offset stop-color stop-opacity stroke stroke-width stroke-opacity "
            "stroke-dasharray stroke-dashoffset stroke-linecap stroke-linejoin stroke-miterlimit vector-effect "
            "paint-order text-anchor dominant-baseline font-size font-weight letter-spacing rotate textlength "
            "lengthadjust startoffset patternunits patterncontentunits patterntransform gradientunits "
            "gradienttransform spreadmethod clippathunits maskunits maskcontentunits marker-start marker-mid "
            "marker-end markerwidth markerheight markerunits refx refy orient data-drawn".split())
# Shapes to be drawn elsewhere: no figure may stand in them, since <use> could print it on any slide.
DEFINED = {"defs", "symbol", "clippath", "mask", "pattern", "marker"}
# Text in these is not on the slide by itself, so a figure there does not count as printed.
UNSEEN = DEFINED | {"title", "desc"}
# The names of vibebiz's own records a reader should not meet (spec 013 FR-026): a record id, then a file name.
INTERNAL = re.compile(r"\b(?:FR|SC|US|AQ|NF|N|D|Q|A)-\d{1,3}\b|[\w.-]+\.(?:md|json|html)\b")
# CSS that puts words on a slide, where no check of figures, digits or labels reads them.
CSS_WORDS = re.compile(r"""(?<![\w-])content\s*:(?!\s*(?:none|normal|(["'])[^\w"'{}]{0,3}\1)\s*(?:!|;|\}|$))[^;}]*""", re.I)
CSS_OUTSIDE = re.compile(r"<|@import|\b(?:image-set|src)\(|url\(\s*[\"']?\s*(?![\"'#\s]|data:image/)", re.I)
FACES = re.compile(r"@font-face\s*\{[^}]*\}")
DRAFT = {"vi": "Bản nháp", "en": "Draft"}
# The label a slide with an estimate carries while the tech view waits for its review (export guidelines section 1).
LABEL = {"vi": "Ước tính chưa qua kỹ thuật thẩm định.", "en": "Estimates not tech-reviewed."}
PRESENT = {"vi": "Trình chiếu", "en": "Present"}
TYPED_LABEL = re.compile(r"chưa\s+qua\s+(?:đội\s+)?kỹ\s+thuật\s+thẩm\s+định|not\s+(?:yet\s+)?tech-reviewed", re.I)
SHOWN = "visibility:visible!important;opacity:1!important;"


def plain_css(css):
    """The CSS with its escapes and continued lines read."""
    css = re.sub(r"\\(?:\r\n|[\n\r\f])", "", css)
    return re.sub(r"\\([0-9a-fA-F]{1,6})\s?|\\(.)",
                 lambda m: m[2] or (chr(int(m[1], 16)) if 0 < int(m[1], 16) < 0x110000 else " "), css)


def outside(css):
    """The part of a stylesheet or style value that reaches outside the page."""
    css = plain_css(css)
    hit = CSS_OUTSIDE.search(css)
    return hit and " ".join(css[hit.start():hit.start() + 40].split())


class Slides(HTMLParser):
    """Reads the slides of the source and writes each one again from the allowed tags and attributes. doc.py reads the
    document's parts with a subclass that sets the class attributes below."""
    KIND, NOUN, TAGS, VOID, ROLES, TOKEN = "deck", "a slide", TAGS, {"br"}, ("page", "estimate"), TOKEN
    IDS = True  # whether a record id shown is noted; the document shows them on purpose
    SHAPE = 'the source is one <section class="slide"> after another'

    def __init__(self, figures, lang, words, waiting, draft):
        super().__init__(convert_charrefs=True)
        self.figures, self.lang, self.words, self.waiting, self.draft = figures, lang, words, waiting, draft
        self.stops, self.notes, self.pages, self.used = [], [], [], set()
        self.open, self.text, self.out = [], "", []
        self.defined, self.uses = set(), []

    @property
    def where(self):
        return f"slide {len(self.pages) + 1}"

    def stop(self, code, words):
        line = f"{code}: {self.where} {words}"
        if line not in self.stops:
            self.stops.append(line)

    def handle_starttag(self, tag, attrs, closed=False):
        self.flush()
        attrs = [(k, v or "") for k, v in attrs]
        classes = dict(attrs).get("class", "").split()
        if tag not in self.TAGS | SVG_TAGS:
            self.stop("deck-outside", f"holds <{tag}>, which {self.NOUN} cannot hold")
            return
        if not self.top(tag, classes):
            self.stop("deck-markup", f"has <{tag}> in the wrong place: {self.SHAPE}")
            return
        if not self.open:
            self.out, self.printed, self.words_on, self.has_label, self.said = [], set(), [], False, []
            self.drawn = dict(attrs).get("data-drawn", "")
        if tag == "use":
            self.uses.append((self.where, dict(attrs).get("href", "")[1:]))
        elif tag in DEFINED or any(t in DEFINED for t, _, _ in self.open):
            self.defined.add(dict(attrs).get("id"))
        kept = []
        for name, value in attrs:
            bad = outside(value) if name == "style" or "(" in value else None
            if not (name in ATTRS or re.fullmatch(r"aria-[a-z]+", name)) or bad or (
                    name == "href" and not value.startswith("#")) or (name, value) == ("id", "vibebiz-data"):
                self.stop("deck-outside", f"<{tag}> has {name}" + (f" with {bad}" if bad else "") +
                          f", which {self.NOUN} cannot hold")
            elif "{{" in value:
                self.stop("deck-token", f"<{tag}> has a figure in {name}: figures go in the text only")
            elif name not in ("data-drawn", "xmlns"):
                kept.append(f' {name}="{html.escape(value)}"')
        if closed and tag in SVG_TAGS:
            self.out.append(f"<{tag}{''.join(kept)}/>")
            return
        self.out.append(f"<{tag}{''.join(kept)}>")
        if tag in self.VOID:
            return
        role = next((c for c in self.ROLES if tag == "span" and c in classes), None)
        if role == "estimate":
            self.has_label = True
        self.open.append((tag, role, len(self.out)))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs, closed=True)

    def handle_endtag(self, tag):
        self.flush()
        if tag in self.VOID or tag not in self.TAGS | SVG_TAGS:
            return
        if not self.open or self.open[-1][0] != tag:
            self.stop("deck-markup", f"closes <{tag}> where it is not the open element")
            return
        _, role, at = self.open.pop()
        if role == "page" and not "".join(self.out[at:]).strip():
            self.out.append(str(len(self.pages) + 1))
        if role == "estimate":
            if "".join(self.out[at:]).strip():
                self.stop("deck-label", 'has words inside <span class="estimate">: leave it empty, the command fills it')
            self.out.append("\0")
        if not self.open:
            self.finish()
        else:
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        self.text += data

    def handle_decl(self, decl):
        self.stop("deck-outside", "holds a declaration")

    unknown_decl = handle_pi = handle_decl

    def flush(self):
        text, self.text = self.text, ""
        if not self.open:
            if text.strip():
                self.stop("deck-markup", "has text outside its section")
            return
        hidden = any(tag in UNSEEN for tag, _, _ in self.open)
        if not hidden:
            self.words_on.append(self.TOKEN.sub(" ", text))
        done, at = [], 0
        for match in self.TOKEN.finditer(text):
            if any(tag in DEFINED for tag, _, _ in self.open):
                self.stop("deck-token", f"has {match[1]} in a shape definition: write it in the slide's own text")
            done += [text[at:match.start()], self.fill(match, hidden)]
            at = match.end()
        done.append(text[at:])
        if not hidden:
            self.said.append("".join(done))
        if "{{" in "".join(done[::2]):
            self.stop("deck-token", "holds a token that names no figure")
        self.out.append(html.escape("".join(done), quote=False))

    def fill(self, match, hidden):
        fig, form = self.figures.get(match[1]), match[2]
        if fig is None or fig.get("value") is None:
            self.stop("deck-figure", f"{match[1]} has no value in data.json")
            return ""
        if not hidden:
            self.printed.add(match[1])
        value = fig["value"]
        if isinstance(value, str):
            text = value
        else:
            text, exact = number(decimal.Decimal(str(value)) / SCALE.get(form, 1), self.words)
            if not exact:
                self.notes.append(f"note: rounded, {self.where} {match[1]} prints as {text}")
        unit = str(fig.get("unit") or "")
        return text if form or not unit else text + ("" if unit == "%" else " ") + unit

    def finish(self):
        """Closes one slide: the values it was drawn from, the labels its state needs, the typed digits."""
        wrote = dict(re.findall(r"([A-Za-z0-9._-]+)=(.*?)(?=\s+[A-Za-z0-9._-]+=|\s*$)", self.drawn))
        for fid in sorted(wrote):
            fig = self.figures.get(fid) or {}
            now = None if fig.get("value") is None else drawn_value(fig)
            if now is None:
                self.stop("deck-figure", f"{fid} in data-drawn has no value in data.json")
            elif wrote[fid] != now:
                self.stop("deck-stale", f"was drawn from {fid}={wrote[fid]}, now {now}: check its title, "
                                        "words and shapes against the new value, then update data-drawn")
        missing = sorted(self.printed - set(wrote))
        if missing:
            self.stop("deck-drawn", "prints figures its data-drawn does not list: " + " ".join(
                f"{fid}={drawn_value(self.figures[fid])}" for fid in missing))
        shapes = sorted(set(wrote) - self.printed)
        if shapes:
            self.notes.append(f"note: drawn only, {self.where} names but does not print: " + ", ".join(shapes))
        shown = self.printed | set(wrote)
        estimates = sorted(i for i in shown if (self.figures.get(i) or {}).get("estimate") is True)
        bare = " ".join(self.words_on)
        if TYPED_LABEL.search(bare):
            self.stop("deck-label", 'types the estimate label: use an empty <span class="estimate"></span> instead')
        if self.waiting and estimates and not self.has_label:
            self.stop("deck-label", f"shows {', '.join(estimates)} without <span class=\"estimate\"></span>, where the "
                                    "command writes that the estimate is not tech-reviewed")
        bare = re.sub(r"\b\d{1,2}[–-]\d{1,2}/\d{4}\b|\b\d{1,2}/\d{1,2}(?:/\d{4})?\b|\b\d{1,2}/\d{4}\b"
                      r"|\b(?:19|20)\d\d\b"
                      r"|(?i:quý|tháng|tuần|ngày|bước|[TQ])\s?\d+(?:\s?[–-]\s?\d+)?", " ", bare)
        loose = re.findall(r"\d+(?:[.,]\d+)*\s?\S{0,8}", bare)
        if loose:
            self.notes.append(f"note: typed digits, {self.where}: " + "; ".join(x.strip() for x in loose))
        named = [m[0] for m in INTERNAL.finditer(" ".join(self.said)) if self.IDS or "." in m[0]]
        if named:
            self.notes.append(f"note: internal name, {self.where}: " + ", ".join(dict.fromkeys(named)))
        label = (f'<span style="display:inline!important;{SHOWN}">{LABEL[self.words]}</span>'
                 if self.waiting and estimates else "")
        mark = (f'<span class="draft-mark" style="display:block!important;z-index:99!important;{SHOWN}">'
                f"{DRAFT[self.words]}</span>" if self.draft else "")
        self.used |= shown
        self.pages.append(self.wrap("".join(self.out).replace("\0", label), mark))

    def top(self, tag, classes):
        """Whether <tag> may stand where it is: a slide at the top, and no section inside one."""
        return (tag == "section") == (not self.open) and (tag != "section" or "slide" in classes)

    def wrap(self, body, mark):
        return '<div class="frame">' + body + mark + "</section></div>"


def read(parser, source):
    """The style of the designed `source`, after `parser` has read the rest; its stops go to parser.stops."""
    kind, stops = parser.KIND, parser.stops
    source = re.sub(r"<!--.*?-->", "", source, flags=re.S).replace("\0", "")
    styles = re.compile(r"<style[^>]*>(.*?)</style>", re.S | re.I)
    style = "\n".join(styles.findall(source))
    if "<!--" in source:
        stops.append(f"{kind}-comment: a comment in the source is not closed")
    bad = outside(style)
    if bad:
        stops.append(f"{kind}-outside: the style holds " + bad)
    if "{{" in plain_css(style):
        stops.append(f"{kind}-token: the style holds a figure: figures go in the text of {parser.NOUN} only")
    said = CSS_WORDS.search(re.sub(r"/\*.*?\*/", "", plain_css(style), flags=re.S))
    if said:
        stops.append(f"{kind}-token: the style writes words on {parser.NOUN} with {' '.join(said[0].split())[:60]}: "
                     f"put them in {parser.NOUN.replace('a ', 'the ', 1)}'s own text")
    parser.feed(styles.sub("", source))
    parser.close()
    parser.flush()
    if parser.open:
        parser.stop(f"{kind}-markup", "does not close <%s>" % parser.open[-1][0])
    for where, name in parser.uses:
        if name not in parser.defined:
            stops.append(f"{kind}-markup: {where} has <use> of #{name}, which is not in a <defs> or <symbol>")
    return style


def write(raw, shared_css, base, style, body, script):
    """The finished page: the fonts, the command's base CSS and the source's style, `body`, the data block and the one
    script the content policy allows."""
    idea = json.loads(raw)["idea"]
    fonts = "\n".join(FACES.findall(shared_css))
    own = base64.b64encode(hashlib.sha256(script.encode("utf-8")).digest()).decode("ascii")
    csp = (f"default-src 'none'; style-src 'unsafe-inline'; script-src 'sha256-{own}'; img-src data:; font-src data:; "
           "base-uri 'none'; form-action 'none'")
    block = raw.rstrip("\n").replace("<", "\\u003c")
    return (f'<!DOCTYPE html>\n<html lang="{html.escape(str(idea.get("language", "vi")))}">\n<head>\n<meta charset="utf-8">\n'
            f'<meta http-equiv="Content-Security-Policy" content="{csp}">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{html.escape(str(idea["title"]))}</title>\n<style>\n{fonts}\n{base}\n{style}\n</style>\n</head>\n<body>\n'
            + body + f'\n<script type="application/json" id="vibebiz-data">{block}</script>\n'
            f"<script>{script}</script>\n</body>\n</html>\n")


def build(source, raw, shared_css, board_refs):
    """(page or None, stops, notes) for the designed `source`, the text `raw` of data.json, the plugin's CSS that
    holds the embedded fonts, and the ids of every figure the board data names."""
    data = json.loads(raw)
    idea = data["idea"]
    lang = str(idea.get("language", "vi"))
    words = "vi" if lang.lower().startswith("vi") else "en"
    slides = Slides({n["id"]: n for n in data["numbers"]}, lang, words,
                    "tech" in data and idea.get("estimate_status") == "not-tech-reviewed", idea.get("draft") is True)
    stops, notes = slides.stops, slides.notes
    style = read(slides, source)
    if not slides.pages:
        stops.append('deck-empty: no <section class="slide"> found')
    left = sorted(set(board_refs) - slides.used)
    if left:
        notes.append("note: left out, figures of the board data neither printed nor in a data-drawn: " + ", ".join(left))
    if stops:
        return None, stops, notes
    bar = f'<div class="deck-bar"><button type="button" aria-keyshortcuts="P">{PRESENT[words]}</button></div>\n'
    return write(raw, shared_css, BASE, style, bar + "\n".join(slides.pages), SCRIPT), stops, notes
