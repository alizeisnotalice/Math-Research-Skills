# Exact finite certificate

## Scope and source

This is a direct finite-dimensional certificate inspired by Culiuc and Treil,
*The Carleson Embedding Theorem with matrix weights*, IMRN (2019),
[DOI 10.1093/imrn/rnx222](https://doi.org/10.1093/imrn/rnx222), also
[arXiv:1508.01716v2](https://arxiv.org/abs/1508.01716v2), Theorem 1.1.
That theorem treats a finite/atomic filtration and states the analytic
equivalence between its embedding inequality and a matrix Carleson condition,
with quantitative factor \(4e^2d^2\). This skill neither reproves that result
nor infers it for another filtration.

For a finite rooted tree, its supplied leaf matrices \(W_\ell\succeq0\) and
node matrices \(\widetilde A_I\succeq0\) define

\[
 W(I)=\sum_{\ell\subseteq I}W_\ell.
\]

The checker tests, with exact rational matrix arithmetic, every node \(I_0\):

\[
 \sum_{I\subseteq I_0}W(I)\widetilde A_IW(I)\preceq B W(I_0). \tag{C}
\]

Independently, it expands the finite quadratic form on one vector per leaf.
With \(D=\operatorname{diag}(W_\ell)\), it forms block entries

\[
 T_{\ell m}=\sum_{I\supseteq\ell,m}W_\ell\widetilde A_IW_m
\]

and directly checks \(T\preceq A D\). This is an exact algebraic check for
the supplied finite data, including singular \(W_\ell\); it is distinct from
invoking the analytic theorem or its constant comparison.

## JSON input

All scalars must be JSON integers or strings accepted by `fractions.Fraction`,
such as `"-3/7"` or `"2"`. Matrices are real; each is required to be square,
symmetric, and PSD. Use this shape:

```json
{
  "dimension": 2,
  "A": "1",
  "B": "1",
  "nodes": [
    {"id": "root", "parent": null, "a_tilde": [["1", "0"], ["0", "1"]]},
    {"id": "left", "parent": "root", "a_tilde": [["0", "0"], ["0", "0"]]},
    {"id": "right", "parent": "root", "a_tilde": [["0", "0"], ["0", "0"]]}
  ],
  "leaf_weights": {
    "left": [["1", "0"], ["0", "0"]],
    "right": [["0", "0"], ["0", "1"]]
  }
}
```

`nodes` defines the entire hierarchy. There must be exactly one `parent: null`
root; no node may be duplicated or disconnected; every non-leaf must have at
least one child; and the keys of `leaf_weights` must be exactly the childless
node IDs. Thus leaf atoms partition every tree node by construction.

PSD is certified by exact symmetric Schur elimination: repeatedly eliminate a
strictly positive diagonal pivot. A negative residual diagonal, or a nonzero
off-diagonal after every residual diagonal is zero, is reported through the
corresponding negative principal minor of the original matrix. This accepts
singular PSD matrices and introduces no dimension cap. The output records
failed node IDs for (C), whether the direct block inequality passed, and
`accepted`, which requires both. A rejected mathematical instance returns
status 1; malformed input returns status 2.
