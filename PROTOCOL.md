# Review protocol for 1803.00022v2

Public edition of the first-pass protocol. The decision rules below are selected excerpts from the original records. Codes C1, C2 and so on refer to the original tests. S0 denotes a presentation issue, S1 a local calculation issue and V5 the later critique. Conditions describe planned tests, not outcomes. File names refer to the original analysis. The replay in this package uses saved summaries. [Source fingerprints](SOURCES.json) identify the original files and revisions.

Match rotation files by name and distance, then intersect intervals implied by the printed precision. Test example fits inside the rounding box. The later continuity argument is separate from the planned grid.

## PROTOCOL.md (2026-12-08)

SHA-256 `0f14b00eeefb77b996184d2ec23cc3bd5f6f7c67f993a6d246a959c3e4b09f04`

~~~text
- **C1.** All headers match: `reproduced` (files usable as catalogue geometry). Otherwise record which; affected galaxies are `not_checked` in C3.
- **C2.** All 175 rows overlap: `reproduced`. Isolated misses: S0 (transcription). A systematic miss (e.g. ratio defined the other way): S0 note on the definition, recorded.
- **C3.** Primary reading G1/F1. Overlap of the grid range with the printed interval for both galaxies: `reproduced` (the published fit follows from the stated transformations at the printed point). If only another reading overlaps: `reproduced under <reading>`, S0 on the description. If none overlaps: `not reproduced`; S1 candidate only if the discrepancy is larger than a factor 1.5 in chi^2_nu and is not explained by f, the gas sign or skipped non-positive g_bar points; else S0 with the readings listed. No reading changes the scatter claim.
- **C4.** Shifts (in catalogue sigma) within +/- 0.25 sigma of the stated 1 and 1.5 (IC 2574) and |shift| <= 1.05 sigma for NGC 2841: `reproduced`; otherwise S0 (wording).
~~~

## PROTOCOL-AMENDMENT-1.md (2026-12-08)

SHA-256 `c2fffa61c6a9743f2f2e60fb8d0256c969d31bc3fe01048d17c241224acef4be`

~~~text
- **Row count.** For each grid point, rows with g_bar <= 0 under the gas-sign reading are skipped; chi^2 sums over the used rows and dof = N_used - f with N_used = N - skipped at that point (F1: f = number of fitted parameters; F0: f = 0). The skipped count is stored per point.
- **Witness.** A grid point whose chi^2_nu lies inside the printed interval (printed value +/- half its last digit) is a witness: outcome `reproduced (witness)` for that reading, with the point and its skipped count recorded.
- **No witness.** `inconclusive`: the 5-point grid per parameter cannot exclude an interior solution of the rounding box, and no certified bound is computed. No severity follows from a miss, under any reading. Overlap of the sampled minimum-maximum range with the printed interval without a witness is reported descriptively and is not reproduction.
- **Readings.** Primary G1/F1. Witness only under another reading: `reproduced under <reading>`, S0 note on the description. No witness under any reading: `inconclusive` for that galaxy; at most a note for V5 (a denser grid or a certified bound would need a new gate).
- The scatter claim and C4 are unchanged.
~~~

## PROTOCOL-AMENDMENT-2.md (2026-12-09)

SHA-256 `a704fec833ccd55882edbc9b95d80cf718e9a5fff49b72a50ee5dcf6ef6c8908`

See the original revision fingerprint in SOURCES.json. No additional decision rule is quoted here.
