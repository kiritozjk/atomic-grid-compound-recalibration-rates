# Sharp compound recalibration rates on balanced atomic output grids

Research note v0.1, December 2, 2026. Jingkun Zhang (Independent Researcher, ORCID 0009-0002-5055-2527).

We establish the sharp support-size order for Li and Yang (2026), Section 6.2 problem 3, in their fixed-effects model on balanced finite output grids and in the worst case over laws with L atoms. The pooled term is min(L/(mn),(mn)^(-2/3)); local variation is capped at L/n. For arbitrary atomic laws we prove mass-sensitive upper and effective-dimension lower bounds. Identical support sizes can yield minimax rates differing by a factor of order (mn)^(1/3). Exact law-specific rates for general unbalanced designs and unknown-radius adaptation remain open here. No external peer review, empirical validation or certified global priority is claimed.

Source problem: X. Li and C. Yang, *Recalibrating Many Questions with Few Labels: Minimax Rates and Identification Limits*, [arXiv:2610.18488v1](https://arxiv.org/abs/2610.18488v1), Section 6.2 problem 3. We credit their non-atomic pooling and bounded-variation lemmas and Assouad proof strategy, and Hamers and Kohler's 2004 finite-support random-design regression work.

- main.pdf and main.tex: proof and source.
- verify.py: standard-library Python 3 finite corroboration; run `python verify.py`.
- CHECKS.txt and PRIOR_ART.md: check scope and provenance.
- SHA256SUMS: payload hashes, excluding itself and ZIP.

The minimax estimator is allowed to use the design and class radii. The finite checks are not a universal proof. ChatGPT assisted with proof development, verification and manuscript preparation; AI systems are not scholarly authors. Original scholarly text CC BY 4.0; original code MIT, to the extent of rights held.

## Published archive (2026-12-01)

- Version DOI: [10.5281/zenodo.24735666](https://doi.org/10.5281/zenodo.24735666)
- Concept DOI: 10.5281/zenodo.24735665
- [GitHub v0.1](https://github.com/kiritozjk/atomic-grid-compound-recalibration-rates/releases/tag/v0.1), immutable commit `98b9542961608e8a4e0f39d127a2c2cf7e9dced6`.
- Actual Zenodo ZIP: 175409 bytes; MD5 `76b4b58307f00ca5dfc371b9452fa207`; SHA256 `61a2bf28e93df5d9ff8e1101b03dfa567d5ca0f5a2f15862b4f2221247328b8c`; 12/12 exact tagged blob matches. No missing, extra or changed files.
- Post-release DOI entry only; tagged README and SHA256SUMS unchanged.
