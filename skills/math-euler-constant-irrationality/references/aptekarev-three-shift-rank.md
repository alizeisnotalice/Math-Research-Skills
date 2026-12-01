# Finite Aptekarev three-shift rank

`scripts/certify_aptekarev_shift_rank.py` generates the three public
recurrence sequences `q`, `p`, and `r` from the initial triples

\[
(p_0,p_1,p_2)=(0,2,31),\quad(q_0,q_1,q_2)=(1,3,50),\quad
(r_0,r_1,r_2)=(0,1,24).
\]

For three specified indices it forms the evaluation matrix with rows
\((q_n,p_n,r_n)\). The certificate gives its integer determinant and rank
over \(\mathbb Q\). It also performs exact elimination over the supplied
prime field. The reported recurrence-leading coefficients state whether the
displayed forward recurrence can be divided at every step modulo that prime.
A nonzero evaluation determinant can reduce to zero modulo a prime. A
finite-field rank drop is only a property of these unreduced values.

```sh
python3 scripts/certify_aptekarev_shift_rank.py \
  --input examples/aptekarev-shift-rank-positive.json
python3 scripts/certify_aptekarev_shift_rank.py \
  --input examples/aptekarev-shift-rank-singular-step.json
```

The recurrence and its printed initial triples are from A. I. Aptekarev,
*On linear forms containing the Euler constant*, physical p. 3, equation
(8), [arXiv:0902.1768v2](https://arxiv.org/abs/0902.1768). The certificate
does not use equations (9)--(11).
The local six-page preprint has SHA-256
`84f09b5f2122f9fe01ce1fd9e75fe6c7bdbcbb322c8b24912b485fc45ddffa16`.
This finite calculation is not a gcd or valuation theorem. It supplies no
reduced-form information, asymptotic estimate, or irrationality conclusion.
