# Finite rational recovery certificate

**Source.** *Integrable Metrics and Effectivity with Controlled Boundary*,
Lemma 3.1, physical p. 7; SHA-256
`79cff3abcc899987e13e6669facada18a66322a0b10b9453e5568088ec5537d4`.

For a rational divisor \(D\), fix the finite support of \(D\) and of every
displayed \(\operatorname{div}(f_j)\).  If the real effective representative
\[
D+\sum_j a_j\operatorname{div}(f_j)\geq 0
\]
is already known, its coefficient inequalities form a finite rational
polyhedron.  Lemma 3.1 obtains a rational point by passing to the relative
interior of the smallest supporting face and approximating in its rational
affine space.  Thus the resulting rational coefficients give a rational
effective representative.

Use `scripts/check_rational_divisor_recovery.py` only to check a supplied
finite rational candidate.  Its JSON has one base-coefficient vector and one
support-length, integral principal-divisor column per coefficient.  Every
displayed effective coefficient is evaluated using `fractions.Fraction`; a
negative one is a rejection.

```
python3 scripts/check_rational_divisor_recovery.py \
  examples/rational-divisor-recovery-positive-wave20.json
```

The checker is not a real-feasibility oracle.  A floating-point or symbolic
claim that a real representative exists, an omitted support component, or a
metric/nonvanishing assertion does not meet the input premise of Lemma 3.1.
It also does not establish the controlled-boundary hypotheses of the source.

The pinned source is available at
<https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integrable-metrics-and-effectivity-with-controlled-boundary-September-26-2026/main.pdf>.
