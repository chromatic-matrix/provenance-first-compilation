# Book Mining I — Sound / Music / Chant + Movement / Mudra

Mined 2026-12-18 from books/files already in Drive. Structured facts only, no verbatim prose.
Data: `sound_movement_extracted.json` (generated programmatically where computed).

## Corpus (filename stage)
- Sound/sonic/frequency/tone/music/chant/mantra/vowel: **46 hits** (26 md, 10 PDF)
- Movement/mudra/yoga/prana/chakra/breath: **86 hits** (48 md, 34 PDF)
- Mantra 19, cosmic-octave engine ×2, `planetary_7vowel_theurgic_drone_144hz.wav`, Godwin *Mystery of the Seven Vowels*.

## Actually accessed (content stage)
Opsopaus Greek music theory (183k chars), Goldman *Sound Healing for Beginners* (453k),
Baalkadmon *Chakra Mantra Magick* (30k), Carroll *Mudras of India* (355k, 422 page markers,
~250 mudra headings), Hirschi *Mudras* PDF text layer (343k, 233 pp), Pranayama handbook
(176k), Sharma *Eternity of Sounds* (322k, OCR-degraded), Galdr (34k), and Tony's engines:
`cosmicOctaveEngine.ts`, `pranic_chakra_mudra_engine.py`, `tantric_chakra_kundalini_engine.py`,
`chakra_114_engine.py`, `chakraMeridianEngine.ts`, `yantra_mantra_generator_engine.py`.

**Blocked, honestly:** Godwin *Seven Vowels* (107 pp), Buckland *Chant-O-Matics* (116 pp),
Frawley *Mantra Yoga* (200 pp) are scanned PDFs with **zero text layer** (`pdftotext` = form
feeds only) — OCR batch queued. Runic Yoga md conversion is garbled control characters.
`Harmonics.csv` is astrological longitudes, not acoustics — excluded.

## Extracted

### 1. Planetary tones — computed, epistemically split
Tony's engine implements Cousto: `f = (1/period_seconds) × 2^n`, raised to ≥128 Hz.
Computed from his period table (not hand-copied): Earth **136.10 Hz**, Mercury 141.27,
Venus 221.23, Mars 144.72, Jupiter 183.58, Saturn 147.85, Moon 227.43, Sun-rotation 244.83,
Uranus 207.36, Neptune 211.43, Pluto 140.52 (full table + nearest note/cents in JSON).
Tags: period **[EMPIRICAL]**, octave transposition **[COMPUTATIONAL]**, "this is Saturn's tone"
**[SYMBOLIC/INTERPRETIVE]**. The app must show that split, never "science proves planetary healing."

### 2. Greek seven vowels (Opsopaus, Omega-high)
Moon=Alpha/E, Mercury=Epsilon/F, Venus=Eta/G, Sun=Iota/a, Mars=Omicron/b, Jupiter=Upsilon/c,
Saturn=Omega/d (Planetary Spheres chart pp.19–21), sourced to Aristides Quintilianus II.13/III.25.
Relative pitch only — modern notes conventional. **Alpha-high rival arrangement preserved**
(p.21 nn.15–16). Pythagorean ratios: octave 2:1, fifth 3:2, fourth 4:3, tone 9:8,
semitone remainder 256:243. **[HISTORICAL]** attribution, **[SYMBOLIC]** planet mapping.

### 3. Elemental tetrachord vs modern rival
Greek: Epsilon/Earth/Dry/Autumn/West, Alpha/Water/Cool/Winter/North, Eta/Air/Moist/Spring/East,
Omega/Fire/Warm/Summer/South (Opsopaus p.9). Goldman authors' own system (pp.180–181):
Earth=Uh, Water=Ooo, Fire=Rah, Air=Ah, Ether=whispered breath. Two systems, side by side.

### 4. Chakra bija / solfeggio / mudra — with conflicts
Bija LAM/VAM/RAM/YAM/HAM/OM + element + color agree Baalkadmon (pp.7–15) vs Tony's tantric
engine, except crown: OM vs Silence/Visarga vs AH/OM — all three preserved.
Solfeggio 396/417/528/639/741/852/963 Hz, planet, vowel, mudra from Tony's `chakra_114_engine`
+ `chakraMeridianEngine` (Hz agree). **Warning:** solfeggio Hz are modern **[SYMBOLIC]**
attributions, not empirical measurements.
Mudra conflicts (pranic engine vs chakra114): Sacral Shakti vs Varuna, Solar Matangi vs Agni,
Crown Uttarabodhi vs Mahamayuri. Heart Padma/Lotus is same gesture, two names.

### 5. Mantra counts
108 = one mala, daily minimum (Baalkadmon; Tony engine: 108 bija cycles); 1,080 = 10 rounds;
1,000–10,000 single-sitting intensification **[RITUAL claims, not empirical]**.
Galdr work in multiples of nine (Wynn example). Existing 9/27/108 counter already matches.

### 6. Finger–element tables — Indian vs Chinese conflict
Indian (Carroll appendix): thumb=Fire, index=Air, middle=Ether, ring=Earth, little=Water.
Chinese Wu-xing (Carroll ch.1): thumb=Earth, index=Metal, middle=Fire, ring=Wood, little=Water.
Only little=Water agrees. Mudra operations: thumb-to-base strengthens, covering sedates,
tip-to-tip balances **[RITUAL/PRACTICE]**. Full ~250-mudra Carroll catalogue queued.

### 7. Breath ratios + safety
Box example 8-4-8-4, Vishama Vritti 1:2, equal 3-3-3 Om-counts 5–15 min (Pranayama handbook).
Safety **[EMPIRICAL]**: moderation, stop on lightheadedness, no counts beyond comfort.
Empirical acoustics (Goldman): hearing ~20–20,000 Hz, octave doubling, integer overtones.
Binaural implementation in Tony's engine is **[COMPUTATIONAL]**; therapy claims **[SPECULATIVE]**.

## Tools fed
Planetary Tone Player (computed Hz + Greek vowel, epistemic split) · Seven Vowels Chant
Sequencer (Omega/Alpha toggle) · Elemental Tone Pad (Greek vs Goldman) · Chakra Sonic
Session v2 (bija + mudra-conflict picker + 108 counter, solfeggio labelled symbolic) ·
Finger-Element Mudra Builder (Indian/Chinese toggle) · Breath Pacer · Galdr nine-counter.

## Queue
OCR Godwin/Buckland/Frawley · Carroll full mudra catalogue extraction · Hirschi mudra index ·
Sharma vowel-body table (OCR repair) · Runic Yoga re-conversion.
