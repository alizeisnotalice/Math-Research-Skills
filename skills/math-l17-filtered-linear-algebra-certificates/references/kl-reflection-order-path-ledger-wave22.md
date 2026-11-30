# Finite reflection-order path ledger

For a supplied finite interval `[x,y]` in a Coxeter system, retain the
left-labelled upward Bruhat edges and a supplied reflection order.  The finite
path polynomial is

```text
tilde_R(x,y;T) = sum_paths T^(number of edges),
```

where the sum runs over paths with strictly increasing labels.  With
`d = ell(y)-ell(x)`, the source's normalization is

```text
q^(-d/2) R(x,y;q) = tilde_R(x,y; q^(1/2)-q^(-1/2)).
```

`scripts/check_reflection_order_paths.py` expands this identity using integer
arithmetic.  Its input carries vertices with their supplied lengths, a numeric
label order, every relevant directed edge, and a claimed `R` polynomial.  It
checks strict length increase, enumerates increasing paths by dynamic
programming, performs the displayed substitution exactly, and rejects a
mismatched coefficient ledger.

The `A2` example uses the order `s < w0 < t` on the interval `[e,w0]`.  It
has `tilde_R = T + T^3`, hence

```text
R(e,w0;q) = q^3 - 2q^2 + 2q - 1.
```

The companion example intentionally claims `(q-1)^3` and is rejected.

## Admission gate

This checker does not determine whether a supplied directed labelled graph is
a Bruhat interval, whether label classes arise from reflections, or whether a
numeric total order is a reflection order.  Those are algebraic/Coxeter
hypotheses that must be established separately.  It also does not construct
Kazhdan--Lusztig polynomials from an arbitrary poset, establish the source's
moment-graph sheaf comparison, or prove combinatorial invariance.  The output
is only an exact verification of the displayed finite path identity for the
data supplied.

## Checked source passage

- OpenAI, *Combinatorial invariance of Kazhdan--Lusztig polynomials*,
  SHA-256 `7e1be2107a85e28d9ec339b4ee62d4efeb909968df6768368e2779710624e331`,
  physical p. 7, Theorem 2.2.  The source defines a reflection order, sums
  strictly increasing left-labelled Bruhat paths, and states exactly the
  normalization used above; it also says each interval path is finite.
  [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf)

The source is an OpenAI draft.  This distillation adopts only the finite
formula printed in Theorem 2.2 and rechecks its displayed algebra on concrete
input; its global comparison theorem and cited dependencies remain outside the
certificate.
