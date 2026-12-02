#!/bin/zsh
# README layout gallery: capture every board slide and every tech block of the pages that
# `python3 scripts/readme_gallery.py sources <work>` wrote to <work>/src, into <work>/png.
# Development tool; never shipped. Uses the shared headless Chromium at 127.0.0.1:9223 through
# agent-browser ($AGENT_BROWSER_CDP) and never launches a browser of its own.
# Board: one PNG per slide at 1440 px wide, light theme, "<doc>-board-<slide>.png". The first element
# screenshot after a page opens is shifted by a few pixels, so each page starts with a throwaway shot, and
# the first slide is cropped from a viewport screenshot.
# Tech: one PNG per block of sections 0-8, "<doc>-tech-<section>-<block>.png" (headings, text and meta skipped).
set -u
W=${1:?usage: readme_gallery_shoot.sh <work>}
mkdir -p "$W/png"
curl -s -m 5 http://127.0.0.1:9223/json/version >/dev/null || { echo "shared Chromium at 127.0.0.1:9223 not answering; not launching one"; exit 2; }
SES=vibebiz-readme-gallery-$$
A(){ agent-browser --session $SES "$@"; }
A tab new about:blank >/dev/null 2>&1
trap 'A tab close >/dev/null 2>&1' EXIT
open_page(){ A set viewport 1440 900 >/dev/null; A set media light >/dev/null; A open "file://$W/src/$1" >/dev/null 2>&1; A wait 1200 >/dev/null 2>&1; }
for doc in example w1 w2 w3; do
  open_page $doc-board-deck.html
  pos=$(A eval "(function(){scrollTo(0,0);var r=document.querySelector('.slide').getBoundingClientRect();return Math.round(r.x)+' '+Math.round(r.y)})()" | tr -d '"')
  A wait 300 >/dev/null 2>&1
  A screenshot "$W/png/$doc-board-00.png" >/dev/null 2>&1
  sips -c 720 1280 --cropOffset ${pos#* } ${pos% *} "$W/png/$doc-board-00.png" >/dev/null
  maxh=$(A eval "Math.ceil(Math.max.apply(null,[...document.querySelectorAll('.slide')].map(function(s){return s.getBoundingClientRect().height})))" | tr -dc 0-9)
  A set viewport 1440 $(( maxh + 40 > 900 ? maxh + 40 : 900 )) >/dev/null; A wait 600 >/dev/null 2>&1
  n=$(A eval "(function(){var a=document.querySelectorAll('.slide');a.forEach(function(s,i){s.setAttribute('data-shot',i)});return a.length})()" | tr -dc 0-9)
  A screenshot '[data-shot="1"]' "$W/png/.warmup.png" >/dev/null 2>&1
  for i in $(seq 1 $((n-1))); do A screenshot "[data-shot=\"$i\"]" "$W/png/$doc-board-$(printf %02d $i).png" >/dev/null 2>&1; done
  echo "$doc board slides=$n errors=$(A errors 2>&1 | grep -vc '^\s*$')"; A errors --clear >/dev/null 2>&1

  open_page $doc-tech-prd.html
  A set viewport 1440 2400 >/dev/null; A wait 500 >/dev/null 2>&1
  list=$(A eval "(function(){var out=[];[...document.querySelectorAll('section')].slice(0,9).forEach(function(s,i){var k=0;[...s.children].forEach(function(c){var cl=(c.className&&c.className.baseVal!==undefined?c.className.baseVal:c.className)||'';if(c.tagName==='H2'||/^(text|section-meta|section-gaps)\\b/.test(cl))return;var id=String(i).padStart(2,'0')+'-'+k++;c.setAttribute('data-tb',id);out.push(id)})});return out.join(' ')})()" | tr -d '"')
  A screenshot "[data-tb=\"${list%% *}\"]" "$W/png/.warmup.png" >/dev/null 2>&1
  for id in ${=list}; do A screenshot "[data-tb=\"$id\"]" "$W/png/$doc-tech-$id.png" >/dev/null 2>&1; done
  echo "$doc tech blocks=$(echo ${=list} | wc -w | tr -d ' ') errors=$(A errors 2>&1 | grep -vc '^\s*$')"; A errors --clear >/dev/null 2>&1
done
rm -f "$W/png/.warmup.png"
