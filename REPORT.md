# Report — news-image-20261127 (28 Nov 2026)

**Entry:** `~/workspace/makefun/entries/news-image-20261127/entry.png`
**Size:** 295,238 bytes · PNG 1024×1024 RGB · SHA-256
`ff0092ee9d8dd08007f0730840f002db1ab3b9e1ee149d3a5c5a33518291832a`
**Status:** Built, verified, pushed to GitHub, NOT submitted — awaiting Hap's check.

## The 32 stories — why these

All events happened, or were first reported, on Friday 27 November
2026. Sources: Reuters, AP, CBS, Al Jazeera, BBC, The Guardian, AP
via PBS, Kyiv Post, Africanews via AFP, CNBC, France 24, One Turn
day digest, Open Chronicle, Dawn, AFP, Japan Times, Euronews,
Le Monde, RFI, Phys.org, ANSA. Full notes in `news.md`.

**Leads (the three stories a picture editor would lead with):**
1. **GULF OF OMAN** — The US military disables a second ship trying
   to breach its blockade of Iranian ports, firing on the
   Palau-flagged vessel's stern; the crew is unharmed. The day's
   sharpest escalation at sea.
2. **BRUSSELS** — EU leaders end their summit with no deal on the
   2028–2034 budget or a €45bn loan for Ukraine after 12+ hours of
   talks; 24 of 27 states back the loan. The day's biggest
   institutional failure.
3. **WASHINGTON** — Hackers breached the US Air Force's flagship
   Cloud One platform, reaching its control plane and putting
   tactical, personnel and logistics data at risk. The day's biggest
   breach, honestly pill'd REPORTED (Reuters, 3 sources; Air Force
   declined comment).

**Grid (breadth across 6 continents + World):**
- Middle East (4): Gaza strikes kill four on Friday; MSF loses two
  staff in a clinic hit.
- Europe (2, 5, 15, 24, 25, 26, 28, 29, 31): 155 Russian drones at
  Ukraine; nine children returned from Russia; Germany's biggest
  defence rise since the Cold War; Estonia shutting its Russia
  crossings; Norse Atlantic bankrupt; Forest beat Chelsea 3-2;
  Batumi fan arrests; Spain's snap vote eve.
- Africa (9, 10, 16, 17, 19): South Sudan lifts its emergency
  before its first elections; Mackenzie guilty over 123 more deaths;
  Mashaba elected Johannesburg mayor; 13 soldiers killed in Sanam,
  Niger; the twice-yearly HIV prevention shot reaches Africa.
- Asia (6, 11, 13, 18, 23, 27): the Mecca pact trio pledges Saudi
  defence; Karachi collapse toll rises to eight with a survivor
  freed after 54 hours; Shanghai stocks jump 3.74%; Bogor mine
  search ends; Tokyo core inflation 2.9%; Malinin's 114.81 world
  record.
- Americas (3, 7, 12, 20, 21, 22, 32): Cloud One breach; Canada's
  top court upholds the Quebec symbols ban; FCC approves a million
  SpaceX satellites; Argentina bars money-printing; Mexico complains
  over DEA tip lines; Venezuela to repeal its opposition ban; IDB
  pledges $10bn for Peru.
- Oceania (8): New Zealand's final count leaves Luxon one seat
  short; the Opportunity Party is kingmaker.
- World (30): Earth stays above 2°C for seven straight days, a first.
- **Also today:** Brent crude near $97.71, first weekly gain in
  four weeks; S&P 500 up 1.6% in its best week in a year;
  Thanksgiving storm clean-up, hundreds of thousands still without
  power, nearly 400 flights cancelled.

**What was left out (alternates and date notes in `news.md`):**
the Jazan refinery strike, Kuwait drone strike, Gaza's nine killed,
Ebola passing 12,021 cases, Kim's nuclear tour, the EU summit
opening, the ECB president pick, UK net migration, the Bangkok
refinery fire, Odesa grain ships, Zelensky's BBC interview, the
Thanksgiving nor'easter, Myanmar's ICJ refusal and the Ibiza tanker
— all Thursday 26 November, yesterday's edition; the Cairo tanker
fire and Poundland — Wednesday 25 November; Bears–Lions and
Eagles–Cowboys — Thursday games; the Duterte trial (opens Monday
30 November); Hera/Dimorphos (25–26 November); the Vietnam
death-penalty vote and a second Trump carrier deployment — date
unverified. All are named in the DATE CHECK box.

## Design decisions
- Same winner system as the 26 November edition: navy header + gold
  kicker, red headline strip, region colour system, framed cards,
  stat ribbons inside code-drawn scenes, real world map, red DATE
  CHECK footer + navy sources strip, three fonts. See `DESIGN.md`.
- All 13 scenes are new, written fresh from the ILLUSTRATION lines
  in `news.md` — nothing copied from yesterday's scenes. Similar
  scenes are kept apart on purpose (two Washington scenes; Gaza
  street vs Karachi street; Brussels vs Islamabad vs Ottawa).
- Verification pills set honestly: Cloud One = REPORTED (Reuters, 3
  sources; Air Force declined comment); Gaza = REPORTED (Al Jazeera /
  Middle East Eye); Juba = REPORTED (SSBC via Africanews / AFP);
  Chernihiv = OFFICIAL (ombudsman / Zelensky); Tokyo inflation and
  the IDB pledge = OFFICIAL.
- Map rebuilt from fresh data: Natural Earth countries.geo.json
  (180 countries) downloaded for this edition; `tools/gen_map.py`
  written fresh (283 paths); badge positions chosen fresh for this
  edition's 32 locations (Kyiv/Chernihiv dots are 2.4px apart, so
  their badges fan in opposite directions).
- The two Washington stories and the two Tokyo stories share one dot
  each with two fanned-out badges.

## Fixes found in the first renders
1. **Scene crop (the big one):** the first scenes used a 100×62
   viewBox in a 322×78 / 190×52 slot, so `slice` cropping cut every
   scene to a middle band — ships, tables and ambulances vanished.
   Rewrote all 13 scenes in a 200×48 viewBox matching the slot
   aspect, and raised every subject into the top ~34 units because
   the stat ribbon covers the slot's bottom.
2. **Horizontal overflow:** the strip headlines and the USA also-today
   item blew the page out to 1108px wide — shortened the strip
   headlines and the USA line; page scrollWidth is now exactly 1024.
3. **All 13 cards clipped** (leads by 5px, features by 16px) —
   feature bodies were 3 lines; trimmed every feature body to ≤ 74
   characters (2 lines), cut the lead scene 82px → 78px and the
   feature scene 60px → 54px → 52px, tightened headline/meta
   padding. Two cards (Ottawa, Shanghai) still clipped by 6px —
   their bodies trimmed once more.
4. **Six briefs clipped** (too long for the column) → trimmed to fit
   ~64 characters including number, city and source.
5. **Badge collision:** Kyiv/Chernihiv badges were 2.4px apart —
   retuned every nudge by hand; minimum badge centre distance is now
   18.5px (need ≥ 15).
6. **EUROPE map label overlapped badge 26 (London)** → moved the
   label into the Atlantic.
7. **Header 91px tall on the first render** → padding tightened to
   8px/6px; footer bottom now y=1009, inside the 1024 page.

## Verification
- PNG 1024×1024, 295,238 bytes (< 1 MiB). ✔
- `main.ts` run twice (two output dirs) → identical SHA-256
  `ff0092ee9d8dd08007f0730840f002db1ab3b9e1ee149d3a5c5a33518291832a`,
  matching entry.png. Deterministic. ✔
- Re-render via `node render.mjs` → identical SHA-256 again. ✔
- `python3 tools/gen_entry.py` → render.html 231,175 bytes; badge
  check: minimum badge centre distance 18.5px (≥ 15). ✔
- Layout measurement (Playwright, `measure.mjs`): head 87, strip 20,
  chips 24, leads 178, feats 304, map 160, briefs 96, also 15,
  foot 81; all 19 briefs visible, 0 wrapped, 0 clipped; no clipped
  cards; no horizontal overflow; ALSO TODAY bottom y=928 = footer
  top. ✔
- Visual inspection at full size + 2× leads zoom + 2× features zooms
  + 2× map zoom + briefs/footer zoom: all 13 scenes legible and
  relevant; similar scenes read as different; stat ribbons readable
  inside every scene; no clipped or colliding text; map is real world
  outlines with all 32 badges legible; DATE CHECK box and sources
  strip complete above the page bottom. ✔

## Files
- `entry.png` — the image for Hap to grade.
- `render.html`, `render.mjs`, `measure.mjs`, `main.ts`, `news.md`,
  `DESIGN.md`, `REPORT.md`, `TESTS.md`, `LICENSE`, `README.md`
- `.makefun/owner.json` — payout wallet
- `tools/gen_entry.py` — builds render.html from the story data
- `tools/scenes.py` — the 13 rich vector scenes (one function per scene)
- `tools/gen_map.py` — builds tools/land.svg from Natural Earth data
- `tools/countries.geo.json` — 180-country outlines (source data)
- `tools/land.svg` — 283 country paths embedded in render.html
- `fonts/` — PlayfairDisplay-700.woff2, LibreFranklin-400.woff2,
  Oswald-600.woff2 (Google Fonts, SIL OFL 1.1)

## Not done (by design)
- Nothing submitted to make.fun.
