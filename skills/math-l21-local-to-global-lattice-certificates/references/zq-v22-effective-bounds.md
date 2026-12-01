# V22 effective bounds: finite arithmetic audit

## Source and boundary

`quartic_v22.tex`, frozen in the Wave 42 source copy with SHA-256
`15576881d6ff053ebac0a064820486d3878b67a809837defe18e85dcbc3d7193`,
contains an unrefereed V22 argument.  The source states a scalar-anchor
calculation at 331, explicit contact-height constants, and two final numerical
contradictions.  This reference records only the exact finite arithmetic and
one-sided rational logarithm comparisons used in those displays.

It does not establish the source's reference recovery, formal isometry,
H4-style height supplier, point construction, divisibility transfer, or Lucas
descent.  Passing this checker therefore does not prove a global V22 theorem
or any irrationality statement.

## Checked finite claims

`scripts/check_v22_effective_bounds.py` uses exact integer and rational
arithmetic, together with the directed rational bounds supplied by
`math-l03-rational-and-interval-certificates/scripts/rational_log_bounds.py`.
It checks the following source-side arithmetic claims.

- The scalar anchor has the stated factorization and real margin.  All 331
  residue classes for an integral scalar input have nonzero required factors.
  The leading cubic coefficient is a 331-unit for a negative 331-valuation.
  Together with the separately supplied source argument, these are the local
  ingredients for \(v_{331}(R)=43\).
- The integral scalar specialization gives \(v_2(R)=12\) and the displayed
  odd-unit conditions for \(R\) and \(R+9792\).
- The product \(J_*\), the exact height coefficient, its binary enclosure,
  the finite Euler product below 1000, and the stated large-prime start pass
  their exact comparisons.
- The explicit weighted-height, scalar absorption, and two terminal numerical
  inequalities pass with rational interval bounds.  These are arithmetic
  checks of their printed constants only.

## Replay

Run from the skill directory:

```bash
python3 -B scripts/check_v22_effective_bounds.py --x 0 --x=-927 --x 1/331
```

The three samples exercise an integral origin, a second integral input, and a
negative 331-valuation input.  The checker reports \(v_{331}(R)=43\) for all
three.  Its certification status has the deliberately narrow scope `finite
arithmetic and exact analytic comparison constants`.

The retained H4 arithmetic also checks the ten-prime product, the small-prime ramification-degree bookkeeping, the Jacobian and CM absorption, and the logarithmic bounds \(C_2<2^{7557/32}\) and \(\theta_0+1/\log B_S<55/1024\). Its geometric and conductor interfaces are recorded in the [dependency audit](zq-v22-dependency-audit.md).
