# Version 22 evidence and the checked Lean statement

The local Version 22 PDF and the release PDF digest are
`11b5217654f5f1f9476b19fcb387fc90498509ca62ad637a1b8bdf85274ef264`.
The release tag resolves to
`eb618fce9aac93acc9eafdafcaa6dd3ead0a3d8f`.
The finite method checks the identity between
`research/version22/construction/inputs/quadrics.json` and the exact
decimal expansion. The distinguished input is the first coordinate in
the release statement. Use the
[sparse sum of squares checker](sparse-quartic-sum-of-squares.md)
to verify the expansion.

## Arithmetic dependency

V22 physical pp. 13–14 give the local pole lemma. The integer completeness
argument on physical p. 20 uses that lemma on three comparison inputs and the
scalar input. Theorem V22.9.1 on physical p. 32 describes the two directions
and their dependencies. The point-supply step uses Bhargava–Burungale
arXiv:2611.16130v2, Theorem 2.3. The p. 13 application takes
\(j=\operatorname{sqf}(A)\) and \(k=\operatorname{sqf}(D^2-A)\) for
\(d=A/D^2\). The dyadic square class of \(d\) gives \(j\equiv7\pmod8\).
Oddness of \(D\) and \(16\mid A\) give \(k\equiv1\pmod8\). In lowest terms
\(\gcd(A,D^2-A)=1\). At each prime dividing one square class, the other
rational parameter is congruent to one, giving the mutual residue conditions.
The branch \(k=1\) provides an explicit witness.

The source proof of the point-supply theorem uses a binary 2-descent system,
a genus parity calculation, and the Tian–Yuan–Zhang genus point criterion.
The part used by V22 is the existence of rational points on both twists with
the specified abscissa square class and nonzero ordinates. The rank and
Tate–Shafarevich assertions advertised by Theorem 2.3 are surplus to this
application. The finite tools verify the
[2-descent data](monsky-finite-checker-usage.md) and the
[point-to-pole conversion](zq-v22-native-pole-transfer.md). The full integer
characterization additionally uses the manuscript's global height, modular
contact and scalar constructions. [Bhargava–Burungale v2](https://arxiv.org/abs/2611.16130v2) · [Tian–Yuan–Zhang, Asian J. Math. 21 (2017)](https://web.math.princeton.edu/~shouwu/publications/cn.pdf)

## Lean evidence

The fixed contract names a five-premise implication to `ZInQ.FrozenTarget`.
That proposition concerns the earlier bounded existential polynomial with
292,890,231,905 variables. The contract locks 1,000 files and lists 180 exports.
Its verification checks the hashed inputs. The hosted Lean run at the fixed
commit took 46m57s and reported success for the scope of this contract.
A replay of the 175-variable theorem would require an exported statement
that binds the explicit quartic's coefficients and first coordinate.

The local
[Lean sum of rational squares lemma](../examples/FiniteRationalSumSquares.lean)
checks the algebraic step from a sum of squares equal to zero to vanishing of
its component residuals, and the reverse implication. Lean 4.35.0 compiled the independent statement audit and replayed the lemma with its kernel checker. Its axiom closure contains only the standard three Lean axioms. The arithmetic expansion,
the reusable algebra lemma and the complete integer characterization are separate
claims. [Fixed Lean contract](https://github.com/elliotglazer/diophantine-z-q/blob/eb618fce9aac93acc9eafdafcaa6dd3ead0a3d8f/KERNEL_CONTRACT.json) · [Hosted run](https://github.com/elliotglazer/diophantine-z-q/actions/runs/46133152001)

Read the [V22 dependency audit](zq-v22-dependency-audit.md) for the checked height, valuation, projective and Lucas transfers and their remaining premises.
