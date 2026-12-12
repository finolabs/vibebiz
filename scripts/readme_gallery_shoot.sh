#!/bin/zsh
# README layout gallery: capture every board slide and every tech block of the pages that
# `python3 scripts/readme_gallery.py sources <work>` wrote to <work>/src, into <work>/png.
# Development tool; never shipped. Uses the shared headless Chromium at 127.0.0.1:9223 through
# agent-browser ($AGENT_BROWSER_CDP) and never launches a browser of its own.
# Board: one PNG per slide at 1440 px wide, light theme, "<doc>-board-<slide>.png". The first element
# screenshot after a page opens is shifted by a few pixels, so each page starts with a throwaway shot, and
# the first slide is cropped from a viewport screenshot.
# Tech: one PNG per block of sections 0-8, "<doc>-tech-<section>-<block>.png" (headings, text and meta skipped). Each block
# keeps its page width (46rem) inside an 832 x 468 (16:9) frame or taller, padded and centred, so every tech image has
# the same width and a margin like the board slides.
# PNGs of an earlier run are removed first, and the script stops with exit 1 at the first step that fails, naming it.
set -u
# Close inherited descriptors (a lock held by heavy_run among them) so the agent-browser daemon this script starts,
# which outlives it, never keeps the heavy-job lock.
for fd in {3..20}; do { exec {fd}>&- } 2>/dev/null; done
W=${1:?usage: readme_gallery_shoot.sh <work>}
W=${W:A}
[[ -d $W/src ]] || { echo "no $W/src; run readme_gallery.py sources first" >&2; exit 2; }
mkdir -p "$W/png" && rm -f "$W"/png/*.png(N) "$W/png/.warmup.png" || exit 2
curl -s -m 5 http://127.0.0.1:9223/json/version >/dev/null || { echo "shared Chromium at 127.0.0.1:9223 not answering; not launching one" >&2; exit 2; }
SES=vibebiz-readme-gallery-$$
STEP=start
A(){ agent-browser --session $SES "$@"; }
die(){ echo "capture failed at $STEP: $1" >&2; exit 1; }
# run <command...>: output goes to $OUT; a failure stops the script.
run(){ OUT=$(A "$@" 2>&1) || die "$OUT"; }
shot(){ local file=${@[-1]}; run screenshot "$@"; [[ -s $file ]] || die "no file $file"; }
run tab new about:blank
trap 'A tab close >/dev/null 2>&1' EXIT
open_page(){ STEP=$1; run set viewport 1440 900; run set media light; run open "file://$W/src/$1"; run wait 1200; }
done_page(){ run errors; local n=$(print -r -- "$OUT" | grep -vc '^\s*$'); (( n == 0 )) || die "page errors: $OUT"; echo "$1"; }
for doc in w1 w2 w3 example sample; do
  open_page $doc-board-deck.html
  run eval "(function(){scrollTo(0,0);var r=document.querySelector('.slide').getBoundingClientRect();return Math.round(r.x)+' '+Math.round(r.y)})()"
  pos=${OUT//\"/}
  run wait 300
  STEP=$doc-board-00
  shot "$W/png/$doc-board-00.png"
  sips -c 720 1280 --cropOffset ${pos#* } ${pos% *} "$W/png/$doc-board-00.png" >/dev/null || die "crop"
  run eval "Math.ceil(Math.max.apply(null,[...document.querySelectorAll('.slide')].map(function(s){return s.getBoundingClientRect().height})))"
  maxh=${OUT//[^0-9]/}
  run set viewport 1440 $(( maxh + 40 > 900 ? maxh + 40 : 900 ))
  run wait 600
  run eval "(function(){var a=document.querySelectorAll('.slide');a.forEach(function(s,i){s.setAttribute('data-shot',i)});return a.length})()"
  n=${OUT//[^0-9]/}
  (( n > 1 )) || die "found $n slides"
  shot '[data-shot="1"]' "$W/png/.warmup.png"
  for i in $(seq 1 $((n-1))); do STEP=$doc-board-$(printf %02d $i); shot "[data-shot=\"$i\"]" "$W/png/$STEP.png"; done
  done_page "$doc board slides=$n"

  open_page $doc-tech-prd.html
  run set viewport 1440 2400
  run wait 500
  run eval "(function(){var out=[];[...document.querySelectorAll('section')].slice(0,9).forEach(function(s,i){var k=0;[...s.children].forEach(function(c){var cl=(c.className&&c.className.baseVal!==undefined?c.className.baseVal:c.className)||'';if(c.tagName==='H2'||/^(text|section-meta|section-gaps)\\b/.test(cl))return;var id=String(i).padStart(2,'0')+'-'+k++;var f=document.createElement('div');f.setAttribute('data-tb',id);f.style.cssText='position:relative;z-index:1;box-sizing:border-box;width:832px !important;max-width:none !important;min-height:468px;margin:0 -48px;padding:48px;background:var(--surface);display:flex;flex-direction:column;justify-content:center';c.replaceWith(f);f.appendChild(c);out.push(id)})});return out.join(' ')})()"
  list=(${=OUT//\"/})
  (( $#list )) || die "found no blocks"
  shot "[data-tb=\"$list[1]\"]" "$W/png/.warmup.png"
  for id in $list; do STEP=$doc-tech-$id; shot "[data-tb=\"$id\"]" "$W/png/$STEP.png"; done
  done_page "$doc tech blocks=$#list"
done
rm -f "$W/png/.warmup.png"
