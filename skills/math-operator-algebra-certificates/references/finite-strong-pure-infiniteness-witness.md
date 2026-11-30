# Finite strong-pure-infiniteness three-error witness

**Pinned source.** OpenAI, *Weak pure infiniteness and \(O_\infty\)
absorption* (25 September 2026), physical PDF pp. 1--2, especially (1.1),
SHA-256
`2de287a58acb717007da6bbb6085d3150fba826131877a26c4328565c9208aca`,
[official PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf).

## Finite exact specialization

For supplied rational real matrices \(X,Y,S,T\) of the same square size,
the script treats transpose as the adjoint.  It first proves that \(X\) and
\(Y\) are positive semidefinite, and then certifies supplied rational strict
bounds \(r_X,r_Y,r_{XY}<\varepsilon\) for

\[
 \lVert S^T X^2 S-X^2\rVert,
 \qquad \lVert T^T Y^2 T-Y^2\rVert,
 \qquad \lVert S^TXYT\rVert.
\]

The norm certificates are exact: for each error matrix \(E\), the script
checks every principal minor of \(r^2I-E^TE\) is nonnegative.  Since this
matrix is positive semidefinite, \(\lVert E\rVert\le r\), and the declared
strict inequality \(r<\varepsilon\) proves the corresponding instance of
(1.1).  This is a coupled three-entry certificate, unlike the existing
single-corner polar transport or a finite Pimsner/star-map calculation.

```sh
python3 scripts/certify_finite_strong_pure_infiniteness_witness.py --case valid
python3 scripts/certify_finite_strong_pure_infiniteness_witness.py --case rejected
```

The `valid` case uses
\(X=\operatorname{diag}(1,1/3)\),
\(Y=\operatorname{diag}(1/3,1)\),
\(S=\operatorname{diag}(1,0)\), and
\(T=\operatorname{diag}(0,1)\).  Both diagonal errors have norm \(1/9\),
the mixed term is zero, and \(\varepsilon=1/8\).  The `rejected` case sets
\(\varepsilon=1/9\), so equality at the claimed upper bound cannot certify
the strict source inequality.

## Boundary

This checks an already supplied finite-dimensional witness only.  It neither
finds coefficients \(s,t\), transfers a Cuntz comparison witness, nor proves
condition (P), weak/ordinary/strong pure infiniteness, exactness, nuclearity,
or \(O_\infty\)-absorption.  It is deliberately a real rational specialization;
complex inputs require an exact Hermitian implementation rather than silently
discarding imaginary parts.
