# Two-index primitive-lattice sum and rational-lookahead certificate

This component is a finite, exact audit of the two-index construction in
`euler-gamma-irrationality` round 128.  It combines two *supplied* primitive
HNF lattices

\[
 L_n=\{(Ak,Uk+B\ell):k,\ell\in\mathbb Z\},\qquad
 L_{2n}=\{(Dk,Vk+E\ell):k,\ell\in\mathbb Z\}.
\]

If \(g=\gcd(A,D)=uA+vD\), their sum has HNF

\[
 L_n+L_{2n}=\{(gk,sk+h\ell)\},\quad
 h=\gcd\!\left(B,E,\frac{D}{g}U-\frac{A}{g}V\right),\quad
 s\equiv uU+vV\pmod h,
\]

with \(0\le s<h\).  Given an exact rational lookahead \(y\) and a positive
denominator budget \(K\), the checker requires that \(\ell/k\) be the last
regular continued-fraction convergent of \((gy-s)/h\) with \(1\le k\le K\).
It then checks the exact residual

\[
 |(gk)y-(sk+h\ell)|\le h/(K+1),
\]

and emits an integer witness that \((Q,P)=(gk,sk+h\ell)\) is in the sum of
the two original input lattices.  Specified primes are accepted only if each
divides \(g\), does not divide \(P\), and hence survives in the reduced
denominator \(Q/\gcd(Q,P)\).

Run the representative original finite case (degree \(n=8\), with its
degree-\(16\) companion) by

```sh
python3 -B scripts/check_wolfs_two_index_lattice.py \
  --input examples/wolfs-two-index-lattice-n8.json
```

It reproduces the primitive sum HNF \((g,h,s)=(1008,1,0)\), the reduced pair
\((q,p)=(4183620,2414851)\), and the surviving vertical prime \(7\).
The companion invalid fixture changes the numerator of the asserted
convergent and must be rejected:

```sh
python3 -B scripts/check_wolfs_two_index_lattice.py \
  --input examples/wolfs-two-index-lattice-rejected-nonconvergent.json
```

## Provenance and boundary

The sum-HNF identity, rational lookahead at degree
\(\lceil n^{4/3}\rceil\), and finite 4096-bit interval experiments are from
the local research note `T2/euler-gamma-irrationality/proofs/wolfs-dilated-lattice.md`
and its replay program `computation/formal/wolfs_dilated_lattice.py`, round
128 (2026-12-02).  The underlying finite mixed Laguerre approximation is
Wolfs and Van Assche, arXiv:2404.09799v3, Proposition 2.5--2.6 and Theorem
1.2; the local source hash recorded by this skill is
`d56423c36c73e318ae6850d1c8a36a309766db668041d9c3161500c54adf9459`.

This checker does **not** derive either HNF from the published finite sums,
certify an interval for \(\gamma\), transfer a reference-error estimate, or
prove a growing sequence of surviving primes.  Thus it cannot establish
nonvanishing on infinitely many indices or irrationality of Euler's constant.
