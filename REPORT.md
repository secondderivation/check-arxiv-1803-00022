# Fitting the radial acceleration relation to individual SPARC galaxies

[1803.00022v2](https://arxiv.org/abs/1803.00022v2) · Review 0.1.0-rc2

**Reproduced in scope.** The catalogue and appendix agree for 175 galaxies. Four quantities differ between the two example figures and Table A.1.

**Limit:** One visual reading identified the differences. Their origin and any effect on the radial acceleration relation remain unknown.

## Checked scope

- SPARC · Match rotation files by name and distance, then intersect intervals implied by the printed precision. Test example fits inside the rounding box. The later continuity argument is separate from the planned grid.

Not checked: A new fit of the galaxy population or its intrinsic scatter

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Table A.1 — All 175 table rows match the catalogue under the rounding checks. All rotation files use the catalogue distance. The appendix agrees across the preprint and journal. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Figures 1 and 2 — Allowed parameters can give the printed reduced chi-squared values of 1.515 for NGC 2841 and 1.440 for IC 2574. The latter follows from a later continuity argument after 125 trial points missed it. Original fit parameters remain unknown. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-3: Example panels and Table A.1 — For NGC 2841 the inclination and distance error differ. For IC 2574 the distance and disk mass-to-light error differ. This is one minor reporting discrepancy without external confirmation. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Check 175 distance headers and interval overlaps for the appendix ratios and luminosities. The full analysis and documentary observations are outside this replay.
