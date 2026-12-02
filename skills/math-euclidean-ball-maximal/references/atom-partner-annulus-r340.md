# Atom-partner annulus upper bound (R340)

Use this route only after isolating a portion \(F_\theta\) of an actual
centered-ball level set whose selected critical balls satisfy all three gates:

1. each selected critical open ball has mass exactly \(\lambda V(r_x)\);
2. it has no \(\lambda/2\) diameter witness; and
3. a marked atom \(m\delta_y\le P\) has critical-ball share strictly above
   \(\theta\), while its partner annulus has certified mass at most \(p\).

With \(\lambda V(r_-)=m\), \(\lambda V(r_+)=m/\theta\), and

\[
A_y=\{z:r_-/2<|z-y|<2r_+\},
\]

Round 340 proves

\[
\lambda|F_\theta|^*\le \theta^{-1}\min\!\left\{m,
2P(A_y)\left(1-\frac{\theta^{2/n}}{16}\right)^{n/2}\right\}.
\]

The first term is direct containment in a radius-\(r_+\) ball. For the
second, every selected critical ball has at least \(m/2\) partner mass beyond
its half-radius around \(y\). The equal-radius midpoint lens container puts
the resulting centers in a ball with squared-radius loss
\(1-\theta^{2/n}/16\).

## Exact checker

The checker takes a rational `theta_root_lower` \(s\) with \(s^n\le\theta\).
For a proposed rational upper bound `U=lambda_volume_upper`, it accepts only
when one of the following sufficient comparisons holds:

\[
\theta U\ge m,
\qquad\text{or}\qquad
(\theta U)^2\ge4p^2(1-s^2/16)^n.
\]

`U` must dominate a known upper bound, not lie
below it. Equality \(s^n=\theta\) retains the displayed algebraic factor; a
strict lower root gives a conservative rational certificate.

Run from the skill directory.

```sh
python3 -B scripts/check_ball_atom_partner_annulus_r340.py \
  examples/ball-atom-partner-annulus-r340-mass-branch.json
python3 -B scripts/check_ball_atom_partner_annulus_r340.py \
  examples/ball-atom-partner-annulus-r340-lens-branch.json
```

The checker requires explicit `proof_gates` attestations for the critical-ball
identity, no-half-diameter condition, and annulus mass bound. It does not
derive any of them from an atomic configuration, nor does it combine several
atoms whose annuli overlap. It consequently gives no unrestricted weak
\((1,1)\) estimate.

## Source record

Distilled from local source
`Math-Research-euclidean-20261011/euclidean-ball-maximal/rounds/340/report.md`
and `verify.py`, source commit
`50c7a0ad75ac62bc17cc9eb3f2ab574596b44cb5`, read on 2026-12-02. The
report SHA-256 is
`a73aaad60bbce596716d51c82d6346ca45de8ca2bfff4e3cadc31576a74bc40c`;
the verifier SHA-256 is
`f1427d97afffd5a4a7a2cc4923388fc9a4dc31475d99816901f11da3ecad2e6c`.
The source verifier completed 21 continuous parameter pairs, 84 separated-copy
scalings, and four discrete margin sets. Those checks replay source examples;
the general bound above is the source report's analytic result.
