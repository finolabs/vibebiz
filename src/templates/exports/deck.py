#!/usr/bin/env python3
"""Make exports/board-deck.html from the designed exports/deck.src.html and exports/data.json."""
import argparse
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOKEN = re.compile(r"\{\{\s*([A-Z]+-\d+)\s*(?:\|\s*(v|tr|tỷ)\s*)?\}\}")
SCALE = {"tr": 1e6, "tỷ": 1e9}
BASE = """*{box-sizing:border-box;margin:0;padding:0}
html{background:#d9d9de;scroll-snap-type:y proximity}
body{font-family:"VB Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.frame{width:calc(1280px*var(--z,1));height:calc(720px*var(--z,1));margin:0 auto 24px;overflow:hidden;scroll-snap-align:center}
.slide{position:relative;width:1280px;height:720px;overflow:hidden;background:#fff;transform:scale(var(--z,1));transform-origin:0 0}
.foot{position:absolute;left:64px;right:64px;bottom:28px;display:flex;justify-content:space-between;gap:32px;font-size:13px;line-height:18px}
svg{display:block;overflow:visible}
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


def build(idea):
    data = json.loads((idea / "exports/data.json").read_text(encoding="utf-8"))
    src = (idea / "exports/deck.src.html").read_text(encoding="utf-8")
    src = re.sub(r"<!--.*?-->", "", src, flags=re.S)
    lang = data["idea"].get("language", "vi")
    figures = {n["id"]: n for n in data["numbers"]}
    stops, notes, used = [], [], set()
    if re.search(r"<script|<iframe|<link|\son\w+\s*=|@import|(?:src|href)\s*=\s*[\"'](?!#|data:)|url\(\s*[\"']?(?!#|data:)", src, re.I):
        stops.append("outside: the source holds a script or an outside address")
    style = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", src, re.S))
    slides = re.findall(r"<section\b[^>]*\bclass=[\"'][^\"']*\bslide\b.*?</section>", src, re.S)
    if not slides:
        stops.append("no-slides: no <section class=\"slide\"> found")

    def fill(match, where):
        fig, form = figures.get(match[1]), match[2]
        if fig is None or fig.get("value") is None:
            stops.append(f"no-figure: {where} {match[1]}")
            return match[0]
        used.add(match[1])
        value = fig["value"]
        if isinstance(value, str):
            return html.escape(value)
        if form in SCALE:
            scaled = round(value / SCALE[form], 2)
            if abs(scaled * SCALE[form] - value) > 0.5:
                notes.append(f"note rounded: {where} {match[1]} prints as {number(scaled, lang)}")
            return number(float(scaled), lang)
        text, unit = number(value, lang), str(fig.get("unit") or "")
        if form == "v" or not unit:
            return text
        return text + ("" if unit == "%" else " ") + html.escape(unit)

    pages = []
    for index, slide in enumerate(slides, 1):
        where = f"slide {index}"
        bare = html.unescape(re.sub(r"<[^>]+>", " ", TOKEN.sub(" ", slide)))
        bare = re.sub(r"\b\d{1,2}/\d{1,2}(?:/\d{4})?\b|\b\d{1,2}/\d{4}\b|\b(?:19|20)\d\d\b|(?i:quý|tháng|tuần|ngày|bước|[TQ])\s?\d+(?:\s?[–-]\s?\d+)?", " ", bare)
        loose = re.findall(r"\d+(?:[.,]\d+)*\s?\S{0,8}", bare)
        if loose:
            notes.append(f"note typed digits: {where} " + "; ".join(x.strip() for x in loose))
        slide = TOKEN.sub(lambda m: fill(m, where), slide)
        slide = re.sub(r'(<span class="page">)\s*(</span>)', rf"\g<1>{index}\g<2>", slide)
        pages.append(f'<div class="frame">{slide}</div>')
    on_board = set(re.findall(r"\{\{\s*([A-Z]+-\d+)", json.dumps(data["board"]))) | set(re.findall(r'"ref": "([A-Z]+-\d+)"', json.dumps(data["board"])))
    if on_board - used:
        notes.append("note left out: " + ", ".join(sorted(on_board - used)))
    if stops:
        return None, stops + notes
    fonts = (HERE / "fonts.css").read_text(encoding="utf-8")
    csp = "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; font-src data:; base-uri 'none'; form-action 'none'"
    page = (f'<!DOCTYPE html>\n<html lang="{html.escape(lang)}">\n<head>\n<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="{csp}">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{html.escape(data["idea"]["title"])}</title>\n'
            f"<style>\n{fonts}\n{BASE}\n{style}\n</style>\n</head>\n<body>\n" + "\n".join(pages) + f"\n<script>{SCRIPT}</script>\n</body>\n</html>\n")
    return page, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--idea", required=True, type=Path, help="the idea folder")
    idea = parser.parse_args().idea
    page, lines = build(idea)
    print("\n".join(lines))
    if page is None:
        sys.exit(1)
    out = idea / "exports/board-deck.html"
    out.write_text(page, encoding="utf-8")
    print(f"ok board-deck {len(page.encode())}")


if __name__ == "__main__":
    main()
