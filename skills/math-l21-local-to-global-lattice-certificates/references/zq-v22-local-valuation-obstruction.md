# Version 22 local valuation obstruction (soundness half only)

## Frozen source and adopted statement

The checked private archive artifact is *Z is Diophantine in Q, Version 22*,
SHA-256 `11b5217654f5f1f9476b19fcb387fc90498509ca62ad637a1b8bdf85274ef264`,
physical pp. 13--14, Lemma V22.2.1.  The artifact is a GitHub-release
manuscript, not a published or refereed theorem source; its source-side
locator is [the Version 22 release](https://github.com/elliotglazer/diophantine-z-q/releases/tag/quartic-175-version-22).

Only this elementary implication is adopted:

\[
 d\in\mathbb Q^\times,\qquad
 e^2+dp^2=1,\quad UV=e(1-d),\quad U^2-V^2=dq^2
 \quad\Longrightarrow\quad
 v_\ell(d)\notin\{-1,-3,-5,\ldots\}
\]

for every rational prime \(\ell\), including \(\ell=2\).  There are no
sign, positivity, denominator-square, or squareclass hypotheses in this
forward implication.  All six displayed variables are rational; the letter
\(p\) is a variable, not the prime \(\ell\).

## Independent proof

Assume \(v_\ell(d)<0\) is odd. If \(e=0\), then \(dp^2=1\) forces
\(v_\ell(d)=-2v_\ell(p)\), a contradiction. If both \(p\) and \(e\) are
nonzero, the valuations of \(e^2\) and \(dp^2\) have opposite parity and hence differ.  Their sum is
one, so neither can have negative valuation and \(e\) must be a unit.  If
\(p=0\), the first equation gives \(e^2=1\), with the same conclusion.
Thus \(v_\ell(1-d)=v_\ell(d)\), and the second equation gives
\(v_\ell(U)+v_\ell(V)=v_\ell(d)\).  In particular \(U,V\ne0\) and their
valuations differ.  Therefore
\[
 v_\ell(U^2-V^2)=2\min(v_\ell(U),v_\ell(V))
\]
is finite and even.  But \(v_\ell(dq^2)\) is odd if \(q\ne0\), and the
right-hand side is zero if \(q=0\); both contradict the third equation.

## Exact finite gate

Run:

```bash
python3 -B scripts/check_zq_v22_local_valuation.py \
  examples/zq_v22_local_valuation_positive.json
```

The JSON object must have exactly `d`, `e`, `p`, `U`, `V`, `q`; values are
integers or `numerator/denominator` strings.  The checker evaluates all three
identities with `fractions.Fraction`, factors numerator and denominator of
`d` deterministically up to absolute value \(10^{12}\), and reports its full
finite valuation support. To check parity without factoring, pass
`--denominator-only`. All negative prime valuations are even exactly
when the reduced denominator is a perfect square. In this mode the
per-prime fields are null. A zero exit means the supplied tuple satisfies the
three identities and has no negative odd valuation.  It is not a solver and
does not turn failed searches into a proof.

## Explicit exclusions

The source's converse has the additional conditions \(0<d<1\), square
reduced denominator, a squareclass condition, and \(v_2(d)\ge4\); its proof
calls Bhargava--Burungale, arXiv:2611.16130v2, Theorem 2.3.  That converse is
not adopted or checked here.  Neither the claimed 175-variable quartic, the
global definition of \(\mathbb Z\) in \(\mathbb Q\), nor any Lean replay is
certified by this component.

已给曲线点时，参见[原生极点换元](zq-v22-native-pole-transfer.md)构造并复算三条方程。
