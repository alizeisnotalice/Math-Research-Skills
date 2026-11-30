# Finite Kummer-annulus weight gate

Source checked: OpenAI, *Failure of finite assembly for a chromatic overlap
at the prime three*, PDF p. 27, Lemma 6.2; local PDF SHA-256
`b1e58a49eb364dd8e29c4f4b78717cdceb6275f4d7f0f888b3759c0bc67167b7`
(72 pages).  The pinned manuscript is [the PDF at openai/math commit
3344da59991ed94f9ba711217b29c1d760badfa6](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-finite-assembly-for-a-chromatic-overlap-at-the-prime-three-September-25-2026/paper.pdf).

## What the finite gate checks

In the notation of Lemma 6.2, let \(0<\theta<1\), \(u=a/p^v\ne0\),
with \(v\ge0\) and (when \(v>0\)) \(p\nmid a\).  The source uses
\[
 |\epsilon^u-1|=\theta^{p^{-v}},\qquad p^{-v}\le |u|,
\]
and the shrink conditions \(b'/b\le\theta\) and
\(r'/r\ge\theta^{-1}\).  Thus the exponent remaining after division is
\[
 |u|-p^{-v}\ge0
\]
on the outer side for \(u>0\), and on the inner side for \(u<0\).
The resulting coefficientwise operator bound is at most one.

`scripts/check_kummer_weight_gate.py` accepts a finite list of such monomials
and exact rational lower bounds \(\lambda_\mathrm{out},\lambda_\mathrm{in}\)
for the two shrink exponents.  It verifies
\[
 \lambda_\mathrm{out}u-p^{-v}\ge0\quad(u>0),\qquad
 \lambda_\mathrm{in}|u|-p^{-v}\ge0\quad(u<0),
\]
and rejects non-prime \(p\), noncanonical \(p\)-power denominators, zero
monomials, or a shrink exponent below one.  This is an exact rational
arithmetic certificate for a *finite* coefficient list; it does not estimate
an infinite Laurent series numerically.

For example:

```bash
python3 scripts/check_kummer_weight_gate.py examples/kummer-weight-positive.json
python3 scripts/check_kummer_weight_gate.py examples/kummer-weight-rejected.json
```

## Boundary of the transfer

The gate is available only after the caller has separately supplied the
annulus radii and the valuation identity above.  Passing it does **not**
establish that a Kummer cover is affinoid perfectoid, that its higher
structure-sheaf cohomology vanishes, that the indicated mapping spaces are
complete, that uniform \(c_0\)-tails are preserved, or that a Čech/Kummer
descent comparison applies.  In particular it cannot prove the manuscript's
cohomology, support, or thick-closure conclusions.
