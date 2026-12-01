# Exact common ellipsoid certificate for a finite affine envelope

Use `scripts/certify_affine_envelope_ellipsoid.py` for an explicitly supplied finite function
\[
 g(u)=\max_{1\le i\le m}(a_i\cdot u+b_i)
 \quad\hbox{or}\quad
 g(u)=\min_{1\le i\le m}(a_i\cdot u+b_i),
\]
whose coordinates, intercepts, and symmetric matrix \(H\) are exact rationals.  The script checks
\[
 H-a_i a_i^{\mathsf T}\succeq0\qquad(1\le i\le m).
\]
Singular residuals are accepted: its exact Schur test allows a zero block, and rejects a nonzero cross term in such a block with an explicit two-coordinate failure witness.

## Global conclusion of the finite PSD gate

Put \(d=u-v\).  For a maximum envelope,
\[
 g(u)-g(v)\le\max_i a_i\cdot d,
 \qquad
 g(v)-g(u)\le\max_i(-a_i)\cdot d.
\]
Each residual condition gives \((a_i\cdot d)^2\le d^{\mathsf T}Hd\).  Both one-sided differences are therefore bounded in absolute value by \((d^{\mathsf T}Hd)^{1/2}\).  A minimum envelope follows by applying this to \(-g\), since its slope outer products are unchanged.  Thus
\[
 |g(u)-g(v)|^2\le (u-v)^{\mathsf T}H(u-v)
 \quad\text{for all }u,v\in\mathbb R^d.
\]
The optional `claimed_trace_cap` only checks \(\operatorname{tr}H\le T\) exactly.

Required JSON fields are `dimension`, `envelope` (`max` or `min`), nonempty `affine_pieces`, and `ellipsoid_matrix`.  Each piece has a distinct string `id`, `slope`, and `intercept`.  Optional `sample_pairs` record exact envelope values, ties, active-piece claims, and finite differences; they are diagnostics, not a substitute for checking every row.

```sh
python3 -B scripts/certify_affine_envelope_ellipsoid.py --input examples/affine-envelope-ellipsoid-max.json
python3 -B scripts/certify_affine_envelope_ellipsoid.py --input examples/affine-envelope-ellipsoid-min.json
python3 -B scripts/certify_affine_envelope_ellipsoid.py --input examples/affine-envelope-ellipsoid-residual-rejected.json
python3 -B scripts/certify_affine_envelope_ellipsoid.py --self-test
```

## Scope boundary

This is an exact graph-regularity certificate only for the supplied finite affine envelope.  It does **not** establish a continuum weak-type estimate, a covering lemma, an integration bound, or a fact about an unspecified graph.  Finite sample pairs check reported values and active rows only; the all-piece PSD test is the global proof gate.
