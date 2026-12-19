# Book Mining J — Divination beyond Tarot + Crystals

Sources accessed (markdown conversions / Tony engines in Drive): McElroy *I Ching for Beginners* (192k chars), Thorsson *Futhark* (290k), Hall *Crystal Bible* (524k), Lembo *Essential Guide to Crystals* (612k), Tony's `rune_futhark_armanen_engine.py`, `i_ching_hexagram_engine.py`, `geomancy_engine.py` (Roback 1854-based shield, exhaustive 2^16 test: 8 possible Judges, even parity [COMPUTATIONAL]).
Index: geomancy 31, runes 122, crystal 65, hexagram 7. `phase49_geomancy_correspondences.json` downloaded 0 bytes (retry queued).

## Extracted → divination_crystal_extracted.json
- **Geomancy**: 16 figures with traditional planet/element [SYMBOLIC/HISTORICAL], honestly flagged pending verification — Greer/Agrippa geomancy books are PDF-only in Drive, no md conversion. Shield derivation (Mothers→Daughters→Nieces→Witnesses→Judge, XOR combine) verified from Tony's engine.
- **I Ching**: 8 bagua trigrams (binary, nature, attribute) from Tony's engine; all **64 hexagrams** in King Wen order with upper/lower trigram pairing [COMPUTATIONAL] + McElroy modern titles from contents pp.ix–x (his titles, not translations — he states so p.xi). Yarrow-stalk casting in engine.
- **Runes deep**: full **24 Elder Futhark** from Tony's catalog (phonetic, aett, element, meaning keywords, galdr, posture) + **18 Armanen** (labelled modern Germanic revival system, separate tradition — never merged with Elder Futhark). Thorsson confirms galdr/stadha emphasis (galdr×131).
- **Crystals**: 14-stone sample with geology [EMPIRICAL] strictly separated from lore [SYMBOLIC]; Hall field schema (Appearance/Rarity/Source/Attributes/Position) and Lembo element/planet fields identified for full ingestion. Safety: malachite toxic dust, selenite water-soluble — grid cloth design only, no elixirs.

## Tools fed
Geomancy Shield v2 (16-figure planet/element dye zones), Hexagram Fold v2 (64 lookup, changing lines), Rune Deep Lab (aettir/galdr/posture, Armanen toggle labelled), Crystal Grid Cloth v2 (geology vs lore toggle, safety chips).

## Gaps
Greer geomancy PDF extraction; Hall/Lembo full stone ingestion (hundreds of entries, field-parseable); rune per-stave historical meanings vs modern galdr layer separation.
