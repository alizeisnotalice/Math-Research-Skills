# Four-term reciprocal correction at a prime power

Use `check_wolfs_reciprocal_correction.py` for an exact finite replay of

\[
J(T)=\frac47\left[(R_T-R_{T-1})-(R_{2T}-R_{2T-1})\right],\qquad T=p^h,
\]

using the same finite type-I mixed-Laguerre pair (`V_n,U_n`) as
`check_wolfs_prime_digits.py`, with `R_n=V_n/U_n`.  It verifies, for a
submitted finite instance, the identity defining `J` and records the
observed valuation of the gap and the corrected denominator. The output
includes both exact rational values. The optional `index_budget`
defaults to 8,192 and bounds the largest finite-pair index required.
A larger submitted budget permits a larger exact calculation.

~~~sh
python3 -B scripts/check_wolfs_reciprocal_correction.py --input examples/wolfs-reciprocal-correction-p11-h2.json
python3 -B scripts/check_wolfs_reciprocal_correction.py --self-test
~~~

The accepted fixture is `p=11,h=2,T=121`.  It has exact
`v_11(J(T)-1/T)=0`, a corrected-denominator valuation of zero, and
`T*J(T) = 243 (mod 11^3)`.  These are finite replay facts, not a substitute
for a proof at arbitrary height. A second fixture uses \(p=11,h=3\),
with finite-pair indices 1330, 1331, 2661 and 2662.

For a cross-implementation replay, an input may also carry a `terms` object
with exact rational strings `R_T`, `R_T_minus_1`, `R_2T`, and
`R_2T_minus_1`.  The checker rejects it unless all four supplied values agree
with its direct finite-pair computation; the output then records
`independently_supplied_terms_checked: true`.  This comparison is still a
finite equality check, not new theorem evidence.

## Scope boundary

The local R108 record states the all-height congruence
`J(p^h)-1/p^h in Z_p` for `p>=11,h>=2`, a real-place smallness estimate, and
a finite-height denominator consequence.  The checker does **not** establish
those quantified statements, any uniform tail bound, or any irrationality
result for the Euler--Mascheroni constant.  In particular, `gamma`
irrationality remains open.

## Sources and replay provenance

The finite pair comes from Walter Van Assche and Thomas Wolfs, *Rational
approximation of Euler's constant using multiple orthogonal polynomials*,
arXiv:2404.09799v3, Propositions 2.5--2.6; published in *Combinatorial and
Number Theory* **14** (2025), 141--162, DOI
[10.2140/cnt.2025.14.141](https://doi.org/10.2140/cnt.2025.14.141).

The local R108 derivation and replay material were transcribed from the
following read-only project records at the listed SHA-256 values:

- `euler-gamma-irrationality/rounds/108.md`:
  `6ce56a8ed4672740d266d1b28101f37bee0c886fed112b374e93763533a0e591`
- `proofs/wolfs-reciprocal-correction.md`:
  `189b361227b22ac4ece854bff782f86a73ef26fca1f7b47f33302f7cd4154fbf`
- `computation/formal/wolfs_reciprocal_correction.py`:
  `db64653dca13def16fd2333803dea598607966e6a6676811b518364e55ee33c0`
- `computation/formal/wolfs_reciprocal_correction.json`:
  `acdcd21aa287a43120c846c95e5416a67014c6a9835ec0a47a680b5802bbbf6a`

The original script reports the same residue invariant for `p=11,h=2`; this
skill independently replays the four exact rational terms through the
existing finite pair, rather than importing the original research script.
