# Bounded Vilenkin prefix gate

## Published source and pinned local artifact

Anton S. Tselishchev, *A Littlewood--Paley--Rubio de Francia inequality for
bounded Vilenkin systems*, **Sbornik: Mathematics** 212(10) (2021), 1491--1502,
DOI [10.1070/SM9482](https://doi.org/10.1070/SM9482). The publisher's English
record gives the parallel Russian pagination 152--164 and identifies it as the
published version.

The staged local artifact is the 12-page `arXiv:2106.00071v2` PDF, attachment
`E0440`, SHA-256
`f1116e2ed1a8b6dc6415026b90eb9d5060cec7de800519e86eed788e90b2a186`.
The existing full-reading card records physical pp. 1--2, 6--7 and 10--11;
the relevant theorem and its bounded-Vilenkin hypotheses are on pp. 1--2, while
the martingale ingredient and proof are located on pp. 6--10. The local
preprint is used only to locate the model and proof architecture. The imported
premise below is the elementary finite-prefix orthogonality calculation, proved
independently by the accompanying script rather than by a transfer from the
preprint.

## Adopted component

For a finite Walsh prefix `G=(Z/2Z)^d` equipped with normalized counting Haar
measure, its characters are an orthonormal basis. If pairwise-disjoint
integer-frequency intervals partition the selected support, the corresponding
Fourier projections satisfy the exact `p=2` block-energy identity. The script
uses the finite character table directly and integer arithmetic, so its result
is a check of this finite statement.

This does **not** import Tselishchev's `p>2` LPR inequality, a Hardy-space
extension, arbitrary Vilenkin orders, or a spatial-tree theorem. Frequency
sets which are overlapping or non-interval are rejected by this interface
rather than being classified by a broader theorem.

## Reproduction

Run `python3 scripts/verify_vilenkin_prefix_gate.py --case positive` from the
skill directory. `--case overlap` and `--case noninterval` are expected to exit
2 and print an explicit rejection marker.

For a reusable finite instance, pass `--input path.json`, where the JSON object
has a nonempty dense `coefficients` array and an `intervals` array. The length
of `coefficients` must be a power of two; each coefficient is an integer or an
exact rational string such as `"-3/2"`; every interval is an inclusive
`[left,right]` integer pair. Intervals must be pairwise disjoint and together
cover every nonzero coefficient. A valid input emits
`VILENKIN_INPUT_PASS` and exact rational squared norms. An invalid input emits
`VILENKIN_INPUT_REJECT` and exits 2. This remains a finite binary-Walsh
`p=2` computation, not a result for general Vilenkin roots or (p>2).
