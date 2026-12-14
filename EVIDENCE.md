# SPARC | Evidence and limits

[Reviewed preprint 1803.00022v2](https://arxiv.org/abs/1803.00022v2) · [Journal record](https://doi.org/10.1051/0004-6361/201732547) · [Source versions, input URLs and checksums](SOURCES.json)

Figure values followed by Table A.1 values: NGC 2841 inclination 82.2 ± 5.3 vs 81.9 ± 5.2 degrees and distance uncertainty 0.7 vs 0.6 Mpc. IC 2574 distance 3.77 vs 3.78 Mpc and disk mass-to-light uncertainty 0.01 vs 0.00. The captions do not establish which estimator produced the boxes. The IC 2574 distance shift is 0.65 standard deviations, compatible with whole-number rounding. NGC 2841 sits on the displayed one-sigma boundary. The first catalogue reader failed and was corrected before the second attempt.

## Source comparisons and saved results

The ten printed fields agree across all 175 appendix rows in the preprint and journal. In the two example panels compare the boxes with the same galaxy names in Table A.1. The four differences above come from one visual reading. For NGC 2841 the saved reduced chi-squared of 1.515175, with four parameters deducted from the bin count, rounds to 1.515. For IC 2574 none of 125 distinct grid points reached [1.4395, 1.4405]. A later compatibility argument held distance and inclination at 3.785 Mpc and 64.55°. With 34 bins, disk mass-to-light ratios 0.065 and 0.075 gave 1.336966 and 1.820710. The baryonic acceleration stays positive along this segment, so continuity allows 1.440 between the endpoints. This leaves the original grid miss intact. Neither example identifies the authors’ actual parameter vector.

## What the code checks

Check 175 distance headers and interval overlaps for the appendix ratios and luminosities. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. All other comparisons are documentary here.

[Original method excerpts](METHOD.md) · [Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. A new fit of the galaxy population or its intrinsic scatter remain outside the checked scope.
