# Prime valuations after reducing Aptekarev approximants

For the integer Aptekarev pair ((P_n,Q_n)), define

\[
  g_n=\gcd(P_n,Q_n),\qquad p_n=P_n/g_n,\qquad q_n=Q_n/g_n.
\]

`scripts/aptekarev_reduced_prime_audit.py` computes the source recurrence and,
for every requested prime \(\ell\), checks exactly

\[
 v_\ell(g_n)=\min\{v_\ell(P_n),v_\ell(Q_n)\},\qquad
 v_\ell(q_n)=\max\{v_\ell(Q_n)-v_\ell(P_n),0\}.
\]

Thus a raw congruence \(Q_n\equiv0\pmod\ell\) only records an available
factor before reduction. The output distinguishes complete cancellation from
a factor that survives in \(q_n\). Even a surviving factor supplies only a
finite lower bound for that selected reduced denominator. It does not prove a
lower bound for all \(n\), a small linear form, or the irrationality of
\(\gamma\).

The recurrence is checked against the explicit finite sum through the input
bound `direct_check_through`, independently of the indices selected for
output. There is no artificial index cap: requesting a larger direct check is
an exact but increasingly expensive finite computation. At index zero the
tool emits JSON `null` for (v_\ell(P_0)=v_\ell(0)=+\infty); it still checks
the gcd and reduced-denominator identities exactly.

Normalization matters here. This component uses exactly the Euler-constant
integer pair with initial values

\[
 (P_0,P_1,P_2)=(0,2,31),\qquad (Q_0,Q_1,Q_2)=(1,3,50),
\]

and the recurrence displayed in the script. It cross-checks this pair with
the Euler-constant finite sum. It does **not** identify it with the separately
parameterized Jacobi--Laguerre gamma-quotient sequences; those must be
specialized and normalized before their coefficients or divisibility claims
can be compared.

```sh
python3 scripts/aptekarev_reduced_prime_audit.py \
  examples/aptekarev-reduced-prime-positive.json
python3 scripts/aptekarev_reduced_prime_audit.py \
  examples/aptekarev-reduced-prime-invalid.json
```

The recurrence, its Euler-constant specialization and the explicit
numerator/denominator formulas are in Kh. Hessami Pilehrood and T. Hessami
Pilehrood, *Rational approximations for the quotient of gamma values*,
arXiv:1010.0429v2, pp. 5 and 14. The source was published in *Indagationes
Mathematicae* **20** (2009), 583--601. [Preprint](https://arxiv.org/abs/1010.0429) · [Published record](https://doi.org/10.1016/S0019-3577(09)80027-X)
