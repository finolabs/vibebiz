"""The board page made from a designed source (exports/deck.src.html) and exports/data.json, for pack.py beside it.

build() reads and writes no file: pack.py opens the idea folder and hands over the texts.
"""
import html
import json
import re

TOKEN = re.compile(r"\{\{\s*([A-Z]+-\d+)\s*(?:\|\s*(v|tr|tỷ)\s*)?\}\}")
SCALE = {"tr": 1e6, "tỷ": 1e9}
BASE = """*{box-sizing:border-box;margin:0;padding:0}
html{background:#d9d9de;scroll-snap-type:y proximity}
body{font-family:"VB Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.frame{width:calc(1280px*var(--z,1));height:calc(720px*var(--z,1));margin:0 auto 24px;overflow:hidden;scroll-snap-align:center}
.slide{position:relative;width:1280px;height:720px;overflow:hidden;background:#fff;transform:scale(var(--z,1));transform-origin:0 0}
.foot{position:absolute;left:64px;right:64px;bottom:28px;display:flex;justify-content:space-between;gap:32px;font-size:13px;line-height:18px}
svg{display:block;overflow:visible}
.draft-mark{position:absolute;top:16px;right:64px;padding:2px 10px;background:#111;color:#fff;font-size:15px;line-height:22px;font-weight:600}
@media print{@page{size:1280px 720px;margin:0}html{background:none}.frame{margin:0;width:1280px;height:720px;break-after:page}.slide{transform:none}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
"""
SCRIPT = """(function(){
var R=document.documentElement;
function fit(){R.style.setProperty('--z',Math.min(innerWidth/1280,innerHeight/720));}
fit();addEventListener('resize',fit);
addEventListener('keydown',function(e){
  var d={ArrowRight:1,ArrowDown:1,PageDown:1,' ':1,ArrowLeft:-1,ArrowUp:-1,PageUp:-1}[e.key];if(!d)return;e.preventDefault();
  var f=[].slice.call(document.querySelectorAll('.frame')),at=0,best=1e9;
  f.forEach(function(x,i){var t=Math.abs(x.getBoundingClientRect().top);if(t<best){best=t;at=i;}});
  f[Math.max(0,Math.min(f.length-1,at+d))].scrollIntoView({block:'center'});});
function rgb(c){var m=(c||'').match(/[\\d.]+/g);return m&&m.length>2&&(m.length<4||+m[3]>0.5)?m.slice(0,3).map(Number):null;}
function lum(c){var v=c.map(function(x){x/=255;return x<=0.03928?x/12.92:Math.pow((x+0.055)/1.055,2.4);});return 0.2126*v[0]+0.7152*v[1]+0.0722*v[2];}
function under(x,y){
  var a=document.elementsFromPoint(x,y);
  for(var i=0;i<a.length;i++){var c=getComputedStyle(a[i]),svg=a[i].ownerSVGElement;
    if(a[i].closest('text'))continue;
    var p=rgb(svg?(+c.fillOpacity>0.5?c.fill:''):c.backgroundColor);if(p)return p;}
  return [255,255,255];}
window.deckCheck=function(){
  var out=[];
  document.querySelectorAll('.slide').forEach(function(s){
    s.scrollIntoView({block:'center',behavior:'instant'});
    var b=s.getBoundingClientRect(),k=b.width/1280,boxes=[],w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT),n;
    while((n=w.nextNode())){
      var t=n.textContent.trim();if(!t)continue;
      var r=document.createRange();r.selectNodeContents(n);
      var size=parseFloat(getComputedStyle(n.parentElement).fontSize);
      if(size<(n.parentElement.closest('.foot')?13:15))out.push(s.id+' small '+size+'px: '+t.slice(0,40));
      var style=getComputedStyle(n.parentElement),ink=rgb(n.parentElement.ownerSVGElement?style.fill:style.color);
      [].forEach.call(r.getClientRects(),function(q){
        if(q.width<1)return;
        [0.05,0.5,0.95].some(function(f){
          var g=under(q.left+q.width*f,q.top+q.height/2);if(!ink)return false;
          var A=lum(ink),B=lum(g),c=(Math.max(A,B)+0.05)/(Math.min(A,B)+0.05);
          if(c<(size>=24?3:4.5)){out.push(s.id+' contrast '+c.toFixed(1)+': '+t.slice(0,40));return true;}return false;});
        var h=q.height/k,trim=Math.max(0,(h-size*0.72)/2);
        var x={l:(q.left-b.left)/k,r:(q.right-b.left)/k,t:(q.top-b.top)/k+trim,b:(q.bottom-b.top)/k-trim,s:t,n:n};
        if(x.l<56||x.r>1226||x.t<24||x.b>704)out.push(s.id+' outside: '+t.slice(0,40));
        boxes.forEach(function(y){if(y.n!==n&&Math.min(x.r,y.r)-Math.max(x.l,y.l)>2&&Math.min(x.b,y.b)-Math.max(x.t,y.t)>2)out.push(s.id+' overlap: '+y.s.slice(0,30)+' / '+t.slice(0,30));});
        boxes.push(x);});
    }});
  return out.length?out.join('\\n'):'ok';};
})();"""


def number(value, lang):
    text = f"{value:,.2f}".rstrip("0").rstrip(".") if isinstance(value, float) else f"{value:,}"
    return text if lang == "en" else text.translate(str.maketrans(",.", ".,"))


OUTSIDE = re.compile(r"<(?:script|iframe|link|meta|base|object|embed|form)\b|\son\w+\s*=|@import"
                     r"|\b(?:src|href|srcset|poster|action|data)\s*=\s*[\"']?\s*(?![\"'#\s]|data:image/)"
                     r"|url\(\s*[\"']?\s*(?![\"'#\s]|data:image/)", re.I)
FACES = re.compile(r"@font-face\s*\{[^}]*\}")
DRAFT = {"vi": "Bản nháp", "en": "Draft"}
# The label a slide with an estimate carries while the tech view waits for its review (export guidelines section 1).
PENDING = {"vi": re.compile(r"chưa[^.<]{0,40}thẩm định", re.I), "en": re.compile(r"not[^.<]{0,10}tech-reviewed", re.I)}


def build(source, raw, shared_css):
    """(page or None, stops, notes) for the designed `source`, the text `raw` of data.json and the plugin's CSS that
    holds the embedded fonts."""
    data = json.loads(raw)
    idea = data["idea"]
    lang = str(idea.get("language", "vi"))
    words = "vi" if lang.lower().startswith("vi") else "en"
    source = re.sub(r"<!--.*?-->", "", source, flags=re.S)
    figures = {n["id"]: n for n in data["numbers"]}
    stops, notes, used = [], [], set()
    hit = OUTSIDE.search(source)
    if hit:
        stops.append("deck-outside: the source holds a script or an outside address: " + " ".join(hit[0].split()))
    if "<!--" in source:
        stops.append("deck-comment: a comment in the source is not closed")
    style = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", source, re.S))
    slides = re.findall(r"<section\b[^>]*\bclass=[\"'][^\"']*\bslide\b.*?</section>", source, re.S)
    if not slides:
        stops.append('deck-empty: no <section class="slide"> found')

    def fill(match, where):
        fig, form = figures.get(match[1]), match[2]
        if fig is None or fig.get("value") is None:
            stops.append(f"deck-figure: {where} {match[1]} has no value in data.json")
            return match[0]
        used.add(match[1])
        value = fig["value"]
        if isinstance(value, str):
            return html.escape(value)
        if form in SCALE:
            scaled = round(value / SCALE[form], 2)
            if abs(scaled * SCALE[form] - value) > 0.5:
                notes.append(f"note: rounded, {where} {match[1]} prints as {number(scaled, lang)}")
            return number(float(scaled), lang)
        text, unit = number(value, lang), str(fig.get("unit") or "")
        if form == "v" or not unit:
            return text
        return text + ("" if unit == "%" else " ") + html.escape(unit)

    waiting = "tech" in data and idea.get("estimate_status") == "not-tech-reviewed"
    pages = []
    for index, slide in enumerate(slides, 1):
        where = f"slide {index}"
        named = set(re.findall(r"\{\{\s*([A-Z]+-\d+)", slide))
        if waiting and not PENDING[words].search(slide):
            bare_ids = sorted(i for i in named if (figures.get(i) or {}).get("estimate") is True)
            if bare_ids:
                stops.append(f"deck-label: {where} prints {', '.join(bare_ids)} without the words that the estimate "
                             "is not tech-reviewed")
        bare = html.unescape(re.sub(r"<[^>]+>", " ", TOKEN.sub(" ", slide)))
        bare = re.sub(r"\b\d{1,2}[–-]\d{1,2}/\d{4}\b|\b\d{1,2}/\d{1,2}(?:/\d{4})?\b|\b\d{1,2}/\d{4}\b"
                      r"|\b(?:19|20)\d\d\b"
                      r"|(?i:quý|tháng|tuần|ngày|bước|[TQ])\s?\d+(?:\s?[–-]\s?\d+)?", " ", bare)
        loose = re.findall(r"\d+(?:[.,]\d+)*\s?\S{0,8}", bare)
        if loose:
            notes.append(f"note: typed digits, {where}: " + "; ".join(x.strip() for x in loose))
        slide = TOKEN.sub(lambda m: fill(m, where), slide)
        if "{{" in slide:
            stops.append(f"deck-token: {where} holds a token that names no figure")
        slide = re.sub(r'(<span\b[^>]*\bclass="page"[^>]*>)\s*(</span>)', rf"\g<1>{index}\g<2>", slide)
        if idea.get("draft") is True:
            slide = slide[:-len("</section>")] + f'<span class="draft-mark">{DRAFT[words]}</span></section>'
        pages.append(f'<div class="frame">{slide}</div>')
    board = json.dumps(data["board"])
    left = set(re.findall(r"\{\{\s*([A-Z]+-\d+)", board)) | set(re.findall(r'"ref": "([A-Z]+-\d+)"', board))
    if left - used:
        notes.append("note: left out, figures of the board data not on a slide: " + ", ".join(sorted(left - used)))
    if stops:
        return None, stops, notes
    fonts = "\n".join(FACES.findall(shared_css))
    csp = ("default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; font-src data:; "
           "base-uri 'none'; form-action 'none'")
    block = raw.rstrip("\n").replace("<", "\\u003c")
    page = (f'<!DOCTYPE html>\n<html lang="{html.escape(lang)}">\n<head>\n<meta charset="utf-8">\n'
            f'<meta http-equiv="Content-Security-Policy" content="{csp}">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{html.escape(str(idea["title"]))}</title>\n<style>\n{fonts}\n{BASE}\n{style}\n</style>\n</head>\n<body>\n'
            + "\n".join(pages) + f'\n<script type="application/json" id="vibebiz-data">{block}</script>\n'
            f"<script>{SCRIPT}</script>\n</body>\n</html>\n")
    return page, stops, notes
