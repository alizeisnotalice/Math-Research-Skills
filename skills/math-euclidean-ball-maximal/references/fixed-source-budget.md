# Fixed-source budget gate

This finite gate records the missing conditional interface isolated in T's
Euclidean-ball project, Round 73, sections 1 and 5.  It checks a *supplied*
family of fixed atomic restrictions; it does not produce one for arbitrary
Radon measures.

For atomic `P`, each owner supplies `R_j <= P` atom by atom and is tied to a
closed owner cluster.  The checker forms
\[
 P_j=\max(R_j,P|O_j)
\]
atomwise, exactly as the sufficient augmentation in Round 73 §5.  It verifies
positive associated owner mass, strict actual witness inequalities
`P(B)>tau*r^n`, strict retained capture
`R_j(B)>theta*eta*P(B)`, and the real aggregate source cost
`max_a sum_j P_j({a})/P({a})`.  A claimed finite budget passes only when it is
at least that exact value.

The task balls are open (`distance^2 < radius^2`); owner and support balls are
closed.  No floating point is used.  For the normalized critical radius
\[
r_j^*=(q_j/(theta*eta*tau))^{1/n},\qquad tau=alpha\,omega_n,
\]
the support condition is checked by its equivalent exact power inequality
\[
 rho_j^n(theta eta)tau\le(C delta)^nq_j.
\]

Thus a pass is an exact finite certificate for the listed data.  Together
with the separate Round-67 concentrated-source theorem it can support that
theorem's conditional estimate.  It neither establishes a universal `K` nor
turns a failed finite allocation into a lower bound for the original maximal
operator problem.

Run:

```sh
python3 scripts/check_ball_fixed_source_budget.py --input examples/ball-source-budget-positive.json
python3 scripts/check_ball_fixed_source_budget.py --input examples/ball-source-budget-source-reuse-rejected.json
```

The second fixture intentionally exits nonzero: two owners reuse the sole
source atom, so the strongest detected budget is `2`, exceeding claimed `1`.
