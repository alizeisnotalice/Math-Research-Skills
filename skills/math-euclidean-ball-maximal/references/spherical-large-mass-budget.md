# Spherical large-mass selected weak ratio

`scripts/check_ball_spherical_large_mass_budget.py` packages the Round 242
large-capture-mass calculation as an exact-rational certificate.  It currently
accepts the balanced, origin-centred orthogonal-cube law

\[
 X=\frac{\rho}{\sqrt n}(\varepsilon_1,\ldots,\varepsilon_n),
 \qquad \Pr(\varepsilon_i=1)=\Pr(\varepsilon_i=-1)=\frac12,
\]

in any orthonormal frame.  This is a finite spherical measure with all signs
independent.  The program records the proof
\(\prod_i\cosh(t\rho e_i/\sqrt n)\leq
\exp(t^2\rho^2/(2n))\), so it does not merely assume the MGF hypothesis.

For a capture threshold \(0<\alpha\leq1\), put
\(a=\log(1/\alpha)\).  When its rational upper enclosure verifies
\(2a<n\), the checker returns a rational enclosure of

\[
 1\leq T_n(\alpha)
 \leq \exp\!\left(\frac {a^2}{n(1-2a/n)}\right).
\]

Here `T_n(alpha)` refers to the union of all strict centred-ball witnesses
capturing at least `alpha` mass.  It is already an all-radius conclusion, but
it is **not** the unrestricted weak-type endpoint: the mass restriction stays
in force.

For a cutoff \(r\leq L\rho\), the output also certifies the finite bound

\[
 T_n(\alpha,L)\leq
 \left(1-L^{-2}+\frac{2b}{1-b^2}\right)^{n/2},\qquad
 b=\sqrt{2a/n},
\]

using an upward dyadic enclosure of `b`.  If `L<1` and its rational radius
gate proves \(b^2<1-L^2\), it instead returns the exact zero bound.

## Rate boundary

For fixed \(L>1\), the upper rate only needs
\(\log(1/\alpha_n)/n\to0\), and its limiting nth root is
\(\sqrt{1-L^{-2}}\).  The matching lower construction additionally needs a
uniform mass gap \(\alpha_n\leq\alpha_0<1\).  The optional `alpha0` field
checks that inequality for the displayed finite term; a single JSON record
cannot certify either sequence limit.  At `L=1` the upper nth-root limit is
zero; for fixed `0<L<1`, qualified queries are eventually absent.

## Run

```sh
python3 -B scripts/check_ball_spherical_large_mass_budget.py \
  --input examples/ball-spherical-large-mass-positive.json
python3 -B scripts/check_ball_spherical_large_mass_budget.py \
  --input examples/ball-spherical-large-mass-short-cutoff.json
python3 -B scripts/check_ball_spherical_large_mass_budget.py --self-test
```

The first fixture uses `L=2`, \(\alpha=1/2\), and `alpha0=3/4`, so it
demonstrates the exact finite mass-gap check without claiming a sequence
lower bound.  The second proves an empty cutoff range.  The self-test also
checks rejection when the rational logarithm enclosure cannot pass the
Round-242 gate.

## Evidence and limits

- Local source: `Math-Research-euclidean-20261011/euclidean-ball-maximal/rounds/242/report.md`.
- Source replay: `python3 -B rounds/242/verify.py`, which exhaustively checks
  161 strict sign-cube cap queries in dimensions 2 through 8 and 87
  half-mass lower checks.  That is a finite consistency check, not a proof of
  the asymptotic theorem.
- The checker’s logarithm, square root, exponential, cutoff bracket and
  half-power are all rational upper enclosures.  It does not enumerate the
  maximal level set, treat arbitrary spherical measures, or prove a general
  Euclidean-ball weak-type bound.
