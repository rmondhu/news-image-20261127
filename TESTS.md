# Tests — news-image-20261127

All checks run from the entry directory
`~/workspace/makefun/entries/news-image-20261127/`.
Every check below passed on the final build (28 Nov 2026).

## 1. Build the page
```
python3 tools/gen_map.py      # tools/land.svg, 283 paths, 179 countries
python3 tools/gen_entry.py    # render.html; prints min badge distance
```
Expected: `min badge centre distance: 18.5 px (need >= 15)`,
`region counts: Middle East 2, Europe 10, Africa 5, Asia 6,
N. America 4, S. America 3, Oceania 1, World 1`, `total stories: 32`.
Result: pass.

## 2. Render (deterministic)
```
node render.mjs
sha256sum entry.png
node render.mjs /tmp/entry2.png
sha256sum /tmp/entry2.png
```
Expected: both runs give the same SHA-256.
Result: pass — both runs
`ff0092ee9d8dd08007f0730840f002db1ab3b9e1ee149d3a5c5a33518291832a`.

## 3. Entry file
```
node -e "const b=require('fs').readFileSync('entry.png');
console.log(b.readUInt32BE(16)+'x'+b.readUInt32BE(20), b.length)"
```
Expected: `1024x1024`, under 1,048,576 bytes.
Result: pass — 1024×1024, 295,238 bytes.

## 4. Runner (main.ts, twice, different output dirs)
```
MAKEFUN_OUTPUT_DIR=out1 node main.ts; echo $?
MAKEFUN_OUTPUT_DIR=out2 node main.ts; echo $?
sha256sum out1/entry.png out2/entry.png entry.png
```
Expected: exit 0 both times; all three SHAs identical to entry.png.
Result: pass — exit 0, exit 0, all three
`ff0092ee9d8dd08007f0730840f002db1ab3b9e1ee149d3a5c5a33518291832a`.

## 5. Layout measurement (Playwright)
```
node measure.mjs
```
Expected: pageScrollW 1024, pageScrollH 1024 (no overflow); no
clipped cards; all 19 briefs single-line and unclipped; both ALSO
TODAY items single-line and unclipped; strip headlines 1 line each;
all three fonts loaded; ALSO TODAY bottom = footer top.
Result: pass — head 87, strip 20, chips 24, leads 178, feature label
22, features 304, map 160, briefs label 22, briefs 96, also 15,
footer 81 (top 928, bottom 1009); clippedCards []; briefs clipped []
wrapped []; alsoBottom 928 = footerTop 928; fonts all true.

## 6. Visual check
- Full page at 1024×1024, plus 2× crops of the leads, both feature
  rows, the map, and the briefs/footer.
- Checked: all 13 scenes legible and relevant to their stories; stat
  ribbons readable inside every scene; no clipped or colliding text;
  map is real world outlines with all 32 badges legible; DATE CHECK
  box and sources strip complete above the page bottom.
- Result: pass, after fixes 1, 5 and 6 in REPORT.md (wide scene
  canvas, badge nudges, EUROPE label).

## 7. Content honesty spot-checks
- Cloud One pill is REPORTED (Reuters, 3 sources; Air Force declined
  comment) — see news.md VERIFY line for story 3.
- Gaza Friday toll is "4 killed" with the MSF clinic deaths, not
  Thursday's 9 killed — see news.md date notes.
- DATE CHECK box names only off-date stories listed in news.md
  (26 Nov items, 25 Nov items, Thu games, Duterte trial 30 Nov,
  Hera/Dimorphos 25–26 Nov, unverified Vietnam vote / second carrier).
- Brief lines carry each figure once only; no headline repeats its
  stat number.
- Result: pass.
