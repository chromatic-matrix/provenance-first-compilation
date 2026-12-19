# Book Mining S — Witchcraft / Wicca / Pagan Practice

Date: 2026-12-19 · Wave: automated mining cycle, Cluster S (new practice-schema coverage; extends earlier ritual/pentacles cluster B, does not duplicate it)
Method: structured facts only, short labels, no copyrighted prose. Every JSON record carries source filename, page/section location, and epistemic tag (HISTORICAL / SYMBOLIC / RITUAL / SPECULATIVE). Rival schemes preserved side by side. Toxic items are labels only — no preparation or use instructions.
Data: `witchcraft_wicca_pagan_extracted.json` — 159 records, validated with `python3 -m json.tool`.

## Sources read (12, all readable .md editions; deduped against PDF twins)

Index search (witch|wicca|pagan|druid|sabbat etc.): 568 hits, 549 book-format. This wave read 12 diverse sources (~842k words total); the rest remain unmined — not exhausted.

| # | Source (Drive filename, abbreviated) | Tradition / role | Size |
|---|---|---|---|
| 1 | WICCA — Guide for the Solitary Practitioner, Cunningham | Eclectic/solitary Wicca | 364 KB |
| 2 | Buckland's Complete Book of Witchcraft | Gardnerian/Saxon-leaning Wicca course | 749 KB |
| 3 | Seasons of Witchery, Dugan | Garden/eclectic witchcraft, sabbat appendix | 411 KB |
| 4 | Druid's Primer, Eastwood | Druidry, Celtic sources | 540 KB |
| 5 | Druid Magic Handbook, Greer | AODA Druid magic | 408 KB |
| 6 | Pagan Spirituality, Higginbotham | Developmental/integral Paganism | 553 KB |
| 7 | Book of Candle Magic, Pamita/Illes | Folk/candle magic | 333 KB |
| 8 | "Grimoire for the green witch — Ann Moura" ⚠ content is actually *All One Wicca Book Two: A Grimoire* (41 pp.) — index mislabel | Universal Eclectic Wicca grimoire | 115 KB |
| 9 | Living Folk Magic, Fahrun (2025) | Italian/Catholic folk magic | 391 KB |
| 10 | Veneficium — Magic, Witchcraft and the Poison Path | Traditional/sabbatic witchcraft | 291 KB |
| 11 | HedgeWitch, RavenWolf | Hedge/herbal witchcraft | 476 KB |
| 12 | Supermarket Sabbats, Furie | Kitchen/sabbat folk magic | 311 KB |

## Record counts by category (159 total)

Color systems dominate (directly textile-relevant): All-One-Wicca candle/cloth/robe colors 23, Furie colors 16, Pamita candle colors 14, Greer color symbolism 7. Sabbats/stations: Cunningham 8, Dugan correspondences 8, Greer Druid stations 8. Elements/quarters/shapes: Greer 5, Cunningham gestures 4, Buckland wall colors 4, Higginbotham magic types 4, RavenWolf shapes 9. Tools/altar/garment 13, moon/timing 6, circle/power schemas 3, folk/classification/deity schemas 5, calendar history 4, safety/toxic labels 12.

## Key tables & schemas extracted

**Wheel of the Year — three full rival schemes kept separate:**
- Cunningham (Wicca): Yule c.Dec 21, Imbolc Feb 2, Ostara c.Mar 21, Beltane Apr 30, Midsummer/Litha c.Jun 21, Lughnasadh Aug 1, Mabon c.Sep 21, Samhain Oct 31; cross-quarter vs solar split; 12–13 full-moon esbats; Goddess/God myth cycle per sabbat (themes as labels).
- Dugan appendix: per-sabbat theme, deities, colors, crystals, herbs, flowers, scents, full-moon names, decorations, foods (8 records). E.g. Samhain colors orange/black/white, deities Hecate/Cerridwen/Morrigan/Anubis/Nephthys/Herne; Beltane green/white/rose-pink, Flora/Green Man.
- Greer Druid stations: Samhuinn Nov 1 → Alban Elued Sep 23, each with planet, element/current (nwyfre/gwyar/calas), color pair, emblem, time-of-day and moon-phase analogy (Tables 2-3/2-4). E.g. Alban Heruin = Mars/Fire/red+yellow/three-rays/noon/full-moon.

**Calendar history (HISTORICAL, conflicts preserved):** Greer: eightfold wheel is a 1950s Gardner/Nichols fusion of Druid solar four + cross-quarter four, no ancient eight-only trace. Eastwood: Coligny calendar (5-year lunar + intercalary month) start disputed (winter solstice vs May 1 vs Samhain); Celtic solar-festival observance disputed. Buckland: greater (cross-quarter) vs lesser (solar) sabbats, Samhain+Beltane most important.

**Quarters/elements:** Consensus Western scheme E-Air-yellow-dawn, S-Fire-red-noon, W-Water-blue-dusk, N-Earth-green-midnight, +Spirit-center-white (Greer Table 2-1 with animals hawk/stag/salmon/bear/human, seasons, qualities). Cunningham quarter gestures; Buckland temple wall colors (N green/E yellow/S red/W blue); Higginbotham magic-type mapping (conscious creation N, divination E, energy work S, communing W). AODA seven-element variant (Spirit Above/Below/Within = nwyfre/gwyar/calas). Celtic three realms land/sea/sky + three cauldrons (Eastwood).

**Tools & altar (textile-relevant):** Cunningham tool-element map: broom=Water, wand=Air (some), censer=Air (some), cauldron/cup=Water, athame=Fire, pentacle=Earth, bolline practical, crystal sphere lunar. Buckland: Gardnerian vs Saxon tool sets; altar center facing east, enter circle from east, avoid steel in altar. All-One-Wicca altar cloth schema: circular/square, hangs halfway to floor, usually white (black/deep-blue lunar, star-studded night-sky variant), colored-cloth/white-candles XOR white-cloth/colored-candles pairing rule, cloth color meaning = candle chart = robe colors, cotton + glass-top fire safety. RavenWolf HedgeWitch garment scheme: black/green/gold/white with robe/trim/sash combinations and embroidered serpent/signature-herb motif.

**Circle casting schema (labels only):** sweep/purify → set altar → consecrate salt+water → cast circle → call quarters (pentagram gestures) → invoke deities → working → thank (not command-dismiss) → break circle matching method. Variants: visualized sphere, standing-stones/trilithon, outdoor simplified. Power-raising types: drumming, dancing, chanting schools, etc.

**Moon/esbat timing:** esbat = full-moon rite, triple-Goddess waxing/full/waning; waxing = attraction/invocation, waning = clearing/banishing, full = positive/psychic/scrying work, new = temple purification. Pamita color+phase pairing example.

**Color magic — four rival tables:** Pamita candle colors (14, incl. metallic gold/silver, white as all-purpose substitute, multi-color/double/triple/reverse-action candle schemas, rainbow=chakra sequence); Furie appendix colors (16, planet/element tagged, substitution rules yellow→gold, gray→silver); All-One-Wicca chart (23 colors/shades with sabbat, weekday, element, purpose — explicitly for candles, altar cloths, robes); Greer 7-color symbolism. RavenWolf shape correspondences (9 shapes with element/colors/directions/purposes — directly usable as textile motif schema).

**Folk/classification schemas:** Fahrun four pillars (cleansing, blessing, protection, defense) + animism/saints/ancestors/spirit-court context, mundane-action-first rule. Higginbotham four magick types (communing, energy work, divination, conscious creation) with developmental-perspective caveat (SPECULATIVE). Furie ingredient table schema (ingredient/element/planet/yin-yang/uses).

**Safety (labels only):** wolf's bane, hellebore, foxglove, rue, wormwood, mistletoe/holly, belladonna/henbane/mandrake and other "bane" plants, fly agaric, lead/mercury — all flagged TOXIC in JSON with no use/preparation detail. Historical fumigation recipes in Veneficium contain toxic/psychoactive plants: app must flag/block, never reproduce. Fire safety: glass over cloth, cotton over velvet, extinguisher/water nearby.

## Conflicts preserved (do not collapse in app)

1. **Element-direction:** Western consensus vs RavenWolf shape system (Water=north, Earth=east/SE, Metal=west/NW) vs Eastwood Kondratiev/Boutet treasure models (spear/stone element swap, water east-vs-west) vs Greer's Taoist contrast (water=north/black). Greer's principle: correspondence meaning is system-contextual.
2. **Sabbat dates/names:** Beltane Apr 30 (Cunningham/Dugan sundown) vs Belteinne May 1 (Greer); Samhain Oct 31 vs Samhuinn Nov 1; Ostara c.Mar 21 vs Alban Eiler Mar 22; Mabon c.Sep 21 vs Alban Elued Sep 23.
3. **Sabbat colors:** Midsummer green/white (Dugan) vs red/yellow (Greer) vs yellow/gold/orange (All-One); Samhain orange/black/white (Dugan) vs violet/silver (Greer); Imbolc white/purple (Dugan) vs brown/black (Greer).
4. **Color meanings:** black = banishing (Pamita) vs drawing-in/Pluto (Furie) vs earth/grounding (All-One) vs earth/birth (RavenWolf); white = air/Uranus (Furie) vs water (RavenWolf) vs all-purpose (Pamita).
5. **Tool-element:** wand/censer = Air only "to some" (Cunningham); treasure-tool directions disputed (Eastwood).
6. **Antiquity claims:** Cunningham's old-folk framing vs Greer's 1950s-fusion account vs Eastwood's disputed Celtic evidence.

## Blockers / OCR queue

- Eastwood pp.68, 70, 98: element-direction diagrams missing from .md text layer — needs image/OCR extraction to recover Kondratiev/Boutet model tables.
- Higginbotham Fig. 3.1 (p.109) OCR-garbled; quadrant mapping recovered from p.108 text only.
- Moura-named file is mislabeled in Drive (content = All One Wicca grimoire); true Moura Green Witch text not yet mined.
- 549 book-format hits in cluster; 12 read. Remaining ~537 (incl. traditional witchcraft, Strega, Heathen, Egyptian/Kemetic, Greek-gods, Hekate, green-witch titles) unmined — future waves.
- PDF-only duplicates should be deduped against .md twins before any OCR queueing.

## App-tool implications (CHROMATIC ALCHEMY)

- **Sabbat altar-cloth/garment designer:** pick tradition scheme first (Wiccan Cunningham/Dugan, Druid Greer, eclectic All-One), then auto-palette from that scheme's colors — never merge palettes across schemes; show conflict badge when schemes disagree.
- **Quarter-aware cloth layout:** E/S/W/N color quadrants (yellow/red/blue/green) with center Spirit white; alternate RavenWolf shape-motif layout as a rival mode.
- **Color-intention picker:** four rival color tables selectable by source, with substitution rules (white/yellow/gray) and weekday/sabbat filters from the All-One chart.
- **Wheel-of-Year planner:** eight stations with date variants (Apr 30 vs May 1 etc.), moon-phase timing layer (waxing attract / waning banish), esbat layer.
- **Motif library:** RavenWolf shapes, Greer emblems (cauldron, crown, dragon, three rays, silver branch), HedgeWitch serpent/signature-herb embroidery.
- **Safety firewall:** toxic-herb labels hard-blocked from dye/incense suggestions; altar-cloth fire-safety note (cotton, glass top) in workshop panel.
- **Provenance UI:** every palette/motif shows source + page + epistemic tag; historical-antiquity claims tagged HISTORICAL-disputed where Greer/Eastwood contest them.
