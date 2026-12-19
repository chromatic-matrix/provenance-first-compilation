# Proof 1 — Predicted vs. Actual Dyeing Protocol
### CHROMATIC ALCHEMY Ω∞ · the textile-compiler test · 2026-12-18

**Claim under test:** a design compiled in the studio (fold + tie map + dye plan)
predicts the finished piece closely enough that a stranger following the plan
lands recognisably on the prediction. This is the only test that matters for
the compiler claim. Three pieces, chosen from Tony's signatures (49-piece
visual audit): precision mandala, geode/honeycomb, fold fusion.

**Honest calibration unknowns (fill in before dyeing — predictions assume
defaults until answered):** dye brand/range, liquid vs ice per technique,
sinew vs 70 lb braid per technique, batching time/temperature, blank
brand/weight. Every unknown is a variable the log must capture; a miss caused
by an unknown is data, not failure.

**Safety (non-negotiable):** respirator for dye powder, gloves + eye
protection for soda ash, ventilation for discharge (none planned here),
never bleach with ammonia/acid.

---

## Piece 1 — Eight-Point Mandala (signature center)
- **Blank:** tee, size/weight logged. Prewash, soda-ash soak per dye brand.
- **Fold:** center pinch at chest center (mark with washable marker),
  fold in half vertically, then into 8-point wedge (3 successive half-folds
  of the half = 45° wedge). Marker lines: center cross + wedge edges.
- **Ties (70 lb braid or sinew — log which):** concentric arcs across the
  wedge at 2.5 cm, 5 cm, 8 cm, 12 cm from the point; petal curve between
  tie 2 and 3 (midpoint pushed 1 cm toward point). High tension, 3 wraps.
- **Dye (liquid, lightest→darkest):** wedge tip yellow → orange → red →
  magenta → violet → blue at outer arc; black/dark ground outside final tie.
  Record grams + water volume per color.
- **Batch:** log hours + temperature (target 24 h, ≥21 °C).
- **Predicted outcome:** 8-fold symmetric kaleidoscope, white resist rings at
  the four tie radii, rainbow sequence center-out, dark ground, clean white
  veins ≤3 mm if tension matches audit pieces.
- **Where simulation may lie:** bleed across ties (vein width), saturation
  drop after washout, wedge-point color pooling.

## Piece 2 — Geode with Honeycomb Field (diagonal split)
- **Blank:** tee or tapestry square (log). Marker: diagonal from left
  shoulder to right hem.
- **Fold/tie:** geode side — scrunch-pinch 3 concentric agate rings tied
  with sinew at irregular 1–2 cm spacing; honeycomb side — kenney-style
  cellular pinch grid, cells ~2 cm, each cinched. Diagonal boundary tied
  hard as a resist wall.
- **Dye:** geode turquoise → azure → blue → gold accent ring → black ground;
  honeycomb full spectrum cells on black. Ice or liquid — log; if ice,
  record ice mass, over/under, incline.
- **Predicted outcome:** mineral banding with white agate veins, cellular
  honeycomb opposite, hard diagonal split, turquoise-vs-orange axis.
- **Where simulation may lie:** honeycomb cell regularity, ice split
  unpredictability (pigment splitting is stochastic — prediction is a
  distribution, not a point), boundary bleed.

## Piece 3 — Fold Fusion (mandala wedge + accordion + honeycomb border)
- **Blank:** tee. Combo DNA recorded from Fold Fusion Lab before dyeing.
- **Fold sequence (order matters):** (1) mandala wedge center as Piece 1
  at reduced radius; (2) accordion pleats (2 cm) across lower third;
  (3) honeycomb pinch border along hem/sleeves.
- **Ties:** wedge arcs at 2.5/5/8 cm; accordion bound at 3 points;
  border cells cinched individually.
- **Dye:** mandala spectrum center, chevron rainbow through accordion,
  acid-green/black border (audit monochrome signature).
- **Predicted outcome:** three readable zones, symmetry in zone 1, repeating
  chevron in zone 2, cellular border zone 3; transitions at zone boundaries
  are the risk points.
- **Where simulation may lie:** interaction effects between stacked folds —
  this piece tests fusion specifically; zone-boundary bleed is expected and
  must be measured, not hidden.

---

## Photo protocol (all pieces)
1. **Before:** blank flat, marker lines visible, ruler in frame.
2. **During:** folded bundle, ties in place (close-up of one tie), dye applied.
3. **After:** washout, finished front + back flat on neutral ground.
4. **Lighting:** same window/daylight or same lamp, no flash, phone on tripod
   or marked position; include a white/gray card or coin for scale+color.
5. Export the studio prediction image **before** dyeing; timestamp both.
   No re-rendering the prediction after seeing the result.

## Scoring rubric (per piece, 0–5 each; score honestly, publish as-is)
| Criterion | 5 = | 0 = |
|---|---|---|
| Symmetry | fold symmetry exact, center true | symmetry lost |
| Resist lines | white veins clean, ≤3 mm, continuous | veins flooded/absent |
| Color placement | zones match plan boundaries | colors in wrong zones |
| Saturation | matches predicted chroma after wash | washed out / muddy |
| Overall recognisability | stranger matches plan to piece | no resemblance |

**Pass:** mean ≥3.5 across pieces with no criterion at 0, and every miss
explained by a logged variable. Publish side-by-side predicted/actual
regardless of score — the misses calibrate the simulator.

## Log template (copy per piece)
```
Piece: ___  Date: ___  Combo DNA / plan export: ___
Blank: brand ___ size ___ weight ___ fiber ___
Dye: brand/range ___ colors+grams ___ liquid/ice ___ ice mass/incline ___
Tie material: sinew / 70lb braid ___ wraps ___ tension notes ___
Soda ash: concentration ___ soak time ___
Batch: hours ___ temp ___ environment ___
Washout: protocol ___
Scores: symmetry _ resist _ placement _ saturation _ recognisability _
Where the simulation lied: ___
What to change in the app: ___
```

## Calibration answers this proof produces
Dye brand behavior, liquid-vs-ice signatures, sinew-vs-braid vein widths,
batching curve, blank effects — the five unknowns above, answered with
evidence instead of memory. Feed results back into simulator defaults
(dark ground, saturation, resist vein width, honeycomb spacing).
