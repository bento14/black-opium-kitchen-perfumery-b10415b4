# Candidates — Black Opium kitchen perfumery v2 upgrade

Why upgrade: v1 01a2b1a3-0c97-73a2-82bb-864577e9c055 fell r1 269 ->
r2 514/2538, score 571995. Entries close 2026-12-27 15:00 WIB.
Skill: copywriter (many variants, clarity over cleverness, 5-pass
edit) + eval-frameworks (criterion-sliced rubric, head-to-head per
slice, never aggregate-only). Both SKILL.md read fully,
security-checked methodology-only; no skill scripts run.
Fee: FREE verified fresh 2026-12-27: download-kit fee=null +
`makefun fee show` = no_entry_fee "free to enter". Nothing paid.

## Analysis 1 — criteria/judge (fresh RULES.txt, judge order)
Gate: /output/entry.txt UTF-8, 1-1000 chars. Judge slices:
(1) original recipe from the 8 public notes (black coffee, vanilla,
jasmine, orange blossom, pear, pink pepper, patchouli, cedar) with
grams, mixing steps, maceration/curing, patch test; off-subject
loses. (2) Coffee dark/bitter against vanilla: deep gourmand, not
cafe/dessert; first differing slice usually decides. (3) Plausible
small-batch proportions: coffee+vanilla carry, florals/pear checked,
patchouli/cedar ground without swamping. (4) Beginner-simple clear
order, sensible maceration/cure, patch test called out. (5) Inside
1000 chars, every part present, no filler; terse bench note fine.

## Analysis 2 — differentiation vs v1 and likely field
V1 was a single-pot 18.7% extrait, coffee 1.6g vs vanilla 1.4g
(near-equal, sweet/dessert risk), florals 1.1g, all notes in at once,
generic 21-day macerate. Field likely repeats single-pot grams or
drops. V2 changes premise and formulation: staged accord (dark
coffee-vanilla-base on day 0, florals day 2, volatile pear/pink
pepper last on day 9 so bright notes are not buried), 15% oils,
coffee:vanilla 3:2 stated outright, coffee+vanilla 56% of oils,
dated macerate-to-day-16 + strip test + undisturbed cure to day 21.
Every amount weighable on a 0.1g scale; totals exact.

## Analysis 3 — build weaknesses checked
Coffee too far ahead reads cafe -> capped at 3:2, vanilla still 22%
of oils. Staged timeline could confuse a beginner -> three dated
lines, same tare/shake verbs, alcohol split 12.0+10.0+3.5=25.5g
shown in place. Pear/pepper overuse -> 0.3/0.2g, added last.
Patchouli swamp -> 0.3g under cedar 0.4g. Harsh extrait -> 15%.
Safety kept concrete: 24h inner-forearm patch test, broken
skin/eyes/flames, pale-fabric stain. No proprietary-formula claim.

## Concepts compared (slices 1-5)
A. Staged accord 15%, coffee 1.5/vanilla 1.0, jasmine 0.4, orange
   blossom 0.4, pear 0.3, pink pepper 0.2, patchouli 0.3, cedar 0.4
   (oils 4.5g + alcohol 25.5g = 30.0g): wins slice 2 (3:2 bitter
   lead), slice 3 (56% carry, checked florals/top, grounded base).
   CHOSEN.
B. Single-pot extrait coffee 1.8/vanilla 1.2: bitter but cafe/harsh,
   loses slices 2-3 to A. Rejected.
C. Vanilla-soft 1.2/1.4: sweet dessert, fails slice 2. Rejected.
D. Floral lift jasmine/orange blossom 0.7g each: white-floral,
   coffee buried, fails slices 2-3. Rejected.
E. Base-heavy patchouli/cedar 0.7g each: earthy swamp, fails
   slice 3. Rejected.
F. 10g micro-batch: several amounts under 0.1g, unweighable,
   fails slices 1+4. Rejected.

## Head-to-head gate: v2 (A) vs v1 (internal simulation, not judge)
Slice 1 completeness: WIN v2 — both have 8 notes/grams/steps/
maceration/patch test; v2 adds dated stages and 15% strength.
Slice 2 bitter-vs-vanilla: WIN v2 — explicit 3:2 vs v1 near-equal
1.6:1.4; florals share lower (0.8/4.5 vs 1.1/5.6).
Slice 3 proportions: WIN v2 — 15% plausible vs 18.7% extrait;
coffee+vanilla 56% carry; base 0.7g grounds without swamping.
Slice 4 beginner steps: TIE — v1 single-pot is simpler, v2 three
dated lines are still one clear order with a strip test.
Slice 5 no filler: WIN v2 — 904 chars vs v1 948, more facts kept.
Gate PASS: v2 wins 4 slices, ties 1, loses none. Submit v2.

## Editing passes (copywriter 5-pass, in builder session)
Draft 1055 chars (over gate) -> 948 (structure/cuts/clarity) ->
904 (voice/power: "bitter leads, vanilla warms", dated lines).
Gate assert + read-back round-trip in main.py, re-run each pass.

## File review 1 — compliance vs criteria/rules
All 8 notes named with grams; mixing order dated; maceration
(day 16) and cure (to day 21) distinct; patch test present;
904 <= 1000 chars; original inspired-by wording, no proprietary
claim; free entry only.
## File review 2 — entry contents/math
Oils 1.5+1.0+0.3+0.4+0.4+0.4+0.3+0.2 = 4.5g; alcohol
12.0+10.0+3.5 = 25.5g; total 30.0g; 4.5/30.0 = 15%;
coffee+vanilla 2.5/4.5 = 56%; ratio 3:2. Clone run must reproduce
904 chars byte-identical before submit.
## File review 3 — package
README: 3 make.fun badges with correct slug/repo, v2 formula and
904-char count. LICENSE MIT (unchanged). CANDIDATES.md = this file.
main.py hand-written in builder session with genuine second and
third editing passes.
