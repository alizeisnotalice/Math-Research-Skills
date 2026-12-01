# Critical-neighbor potential certificate

For one finite weighted query source, this reference implements the exact
finite gate from local Euclidean-ball project round 240.  It is a conditional
route to the weighted score, not a solution of the unrestricted ball-maximal
problem.

Let `P` be the normalized atom weights in a closed query ball of squared
radius `r2`, and let `G` be the supplied symmetric relation.  Write

\[
B_{wy}=\max_{z:(y,z)\in G}\left(|w-z|^2-\frac{|w-y|^2}{2}\right).
\]

The checker generates the difference constraints

\[
b(w)-b(y)\ge B_{wy}-r^2.
\]

For every directed cycle, the potential cancels.  Thus its exact necessary
and sufficient radius is the maximum directed-cycle mean of `B`; self-loops
are included.  Karp's recurrence is evaluated with Python `Fraction`, so the
reported `exact_required_radius_squared` has no floating-point component.
At a feasible radius the output contains a rational potential.  At an
infeasible radius it contains an oriented positive-increment cycle, stated
also as a negative cycle for the conventional inequalities
`b(from)-b(to) <= -increment`.

For relation mass
\(A=(P\otimes P)(G)\), round 240 proves
\(\lambda|\{H_\mu>\lambda\}|^*\le2\mu(\mathbb R^d)\) for the score
\(mA/(\omega_d r^d)\).  Consequently `2/A` is available only after a
separate proof that every ordinary witness in the intended family has such a
certificate with pair mass at least `A`.  The script prints that statement as
a conditional bound; it never upgrades one finite relation into a global
weak-type theorem.

The adjacent cone/block routes have different hypotheses.  Round 237 needs
convex local ball-mass superlevel sets (for example, a log-concave local
source).  Round 238 needs a quantitative half-space mass condition inside a
concentrating ball.  Round 239 needs separated compact blocks, total diameter
`D`, separation `l`, and `D^2-r^2 <= l^2/2`; its `b=0` block relation is a
special case of the R240 inequality.  Do not invoke any of these routes for a
general finite graph merely because a potential is feasible.

## Replay

```sh
python3 -B scripts/check_ball_critical_neighbor_potential.py --input examples/critical-neighbor-potential-feasible.json
python3 -B scripts/check_ball_critical_neighbor_potential.py --input examples/critical-neighbor-potential-rejected.json
```

The first example has the nonconstant potential `(0, 0, 5/2)` up to an
additive constant, relation mass `2/9`, score numerator `2/3`, and exact
required squared radius `1`.  The second deliberately exits nonzero and
prints a self-loop/positive cycle witnessing that `3/4` is too small.

Source replay (2026-12-01):

```text
round 237: report 49a69eec56b65b5dd9bc3922ac4b6868713c97212994dff5c13d71849e6e8497
           verify f5aa911f282b1fe38645c3a10b77185376d7544ee94a67dc07c4f26d08347808
round 238: report b843abea660a1cfa357bba4d4c06e2c4a93369e3e3cd08130b438df4cea8bf0f
           verify 63409bfd58bf0d76f54ec21ab1d23ec3e5c70b26e9907ae3e646e98da39e94cf
round 239: report 7ae4e129fb55cad3f5d70c7941ba8461de44a1a4c610e5c2b0000d913fa5dd15
           verify 053119a113aa1dc716a9bc95331e2cf518f9db0684a389134488936c2c207af9
round 240: report ecd4729ccf8a27ce513ab5ccf36cfb3c9949b6c3a0432ad06dd20e7b6a1d8152
           verify 8b3b3a4a092200d2915b4bb4a3e5cd2ad4b84db3876fbfdea2e5d974ec2fe4d9
round 241: report e90001da00eaf4eff8eb6f388ddb397380e5d9b709e41e1f9361c447ca3b480d
           verify 310f8a62cd6f1c413c003fc5ed928ea712d50cea290037ed5fdfd6f8cc81dd9a
```

Round 241 is deliberately not inferred from this checker: its cube barrier
optimizes jointly over arbitrary submeasures and relations and requires its
own argument.
