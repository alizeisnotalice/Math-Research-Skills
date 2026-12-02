# Sondow--Andersen cubic half-prefix certificate

Use `check_sondow_andersen_half_prefix.py` for a finite, exact calculation
at an odd prime (p), height (h\geq1), and

\[
 N=(p^h-1)/2,\qquad C_n=\binom{2n}{n},\qquad
 P_N=\sum_{k=0}^{N}(21k+8)C_k^3.
\]

It certifies the two equal finite residues

\[
 K_{p,h}\equiv \frac{P_N/p^h}{8C_N^2}
 \equiv C_N^{-1}\sum_{j=0}^{N}\binom{N+j}{j}^2\pmod {p^h}.
\]

The first expression deliberately divides the integer (P_N) by (p^h)
before any modular inversion. Since (C_N) is a (p)-adic unit, both
displayed inverses are defined. When `convolution_max_n` is positive, the
checker also verifies, exactly over the rationals for all requested (n),

\[
 P_{n-1}=4nC_n\sum_{j=0}^{n-1}\binom{n-1+j}{j}^2,
\]

the triangular harmonic first-difference, and its finite convolution.

Run from this skill directory:

~~~sh
python3 -B scripts/check_sondow_andersen_half_prefix.py \
  --input examples/sondow-andersen-p5-h3.json
python3 -B scripts/check_sondow_andersen_half_prefix.py \
  --input examples/sondow-andersen-rejected-full-cutoff.json
~~~

For (p=5,h=3), the certified residue is (K_{5,3}=41\pmod {125}) and

\[
 K_{5,3} C_{62}^2-1\equiv25\pmod {125}.
\]

This is a regression witness for the *half-prefix*. It is not a reformulation
of Sun's theorem: that theorem has the full upper cutoff (p^h-1), which the
checker rejects as a substitution request. Do not use either finite certificate
as a proof that Euler's constant is irrational. In particular, the rounded
logarithm/tower criterion in round 136 needs a separately validated Arb
interval computation and an infinite sequence of violations.

## Provenance and replay

| source | SHA-256 |
| --- | --- |
| `euler-gamma-irrationality/rounds/137.md` | `e6cbe6d2463e5845bb6d14c04a3cd15a57f3e3eba30c0df53e8ebccd080655f6` |
| `euler-gamma-irrationality/proofs/sondow-andersen-identity.md` | `8fadd28296c7f761ffbf36b663f1c99c25183e7a5fed6b867c478df4f64799cc` |
| `euler-gamma-irrationality/computation/formal/sondow_andersen_identity.py` | `ceccd585903e8ac9badc5a37076df8dd2099fbfc353f45b09abe340a425de82c` |
| `euler-gamma-irrationality/computation/formal/sondow_andersen_identity.json` | `91286c70bcb3a94d86e05f0c623295eb94d857b58a51b321a0c5e2fdaee37b14` |
| `euler-gamma-irrationality/computation/formal/sondow_prime_tower_center.py` | `c506578706688fc1e50953b3da5b2e132d800637373556e5dc61a908865aa50a` |
| `euler-gamma-irrationality/computation/formal/sondow_prime_tower_center.json` | `3f803247d589b41344152d179dea02db9ae4fca185aebccf46b2d1bc589b2135` |
| `euler-gamma-irrationality/computation/formal/sondow_prime_square_center.py` | `7192a9e9e5e0db301ad59938402e876a9310994d0504d18305858ce80e36f23` |

The original round-137 program was replayed with Python 3.13 standard-library
arithmetic: its JSON output matched the stored fixture byte-for-byte, covering
101 rational indices with four exact identities each and 29 prime-power cases.
Its prerequisite tower program also matched byte-for-byte (63 shifted cases,
16,226 complete-prefix checks, and 33 independent rational comparisons).
This card records a finite implementation check, not an independent proof
audit of every source argument. The relevant published context is
[Sondow (2003)](https://doi.org/10.1090/S0002-9939-03-07081-3) and
[Sun (2010), Lemma 4.1 / Theorem 1.3](https://arxiv.org/pdf/1001.4453).
