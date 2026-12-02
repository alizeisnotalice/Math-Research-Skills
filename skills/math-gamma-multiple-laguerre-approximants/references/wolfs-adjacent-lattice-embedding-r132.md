# Adjacent primitive sum-lattices and one exact integer defect

Use this component after a Wolfs--Van Assche construction has already produced
two consecutive primitive sum-HNFs.  It verifies both directions of a stated
polynomial lattice inclusion, then derives one nearest-integer defect from the
published finite rational sums.  It is complementary to the two-index HNF
tool: this component does not construct an HNF or search a continued fraction.

For adjacent degrees (n,n+1), supplied HNFs have the form

\[
L_n^+=\{(G_nk,S_nk+H_n\ell):k,\ell\in\mathbb Z\}.
\]

The checker verifies from the two basis columns that a supplied integer
multiplier \(C\) gives both \(C L_n^+\subseteq L_{n+1}^+\) and
\(C L_{n+1}^+\subseteq L_n^+\). It sets

\[
A_n=\operatorname{lcm}(1,\ldots,n)G_n,
\quad y_n=F_{\lceil n^{4/3}\rceil;1}(1)/F_{\lceil n^{4/3}\rceil;2}(1),
\]

using the installed exact finite-sum implementation. It rejects a half-integer
tie before forming \(z_n=\lfloor A_ny_n+1/2\rfloor\). If the ratio
\(u/v=A_{n+1}/A_n\) is reduced, it emits

\[
J_n=u z_n-vz_{n+1}.
\]

The exact finite error budget is
\[
|J_n|\le (u+v)/2+u A_n|y_n-y_{n+1}|.
\]
The output also records whether the computed integer meets the smaller
\((u+v)/2\) bound. Accepted inputs have \(8\le n<n+1\le128\).

Run from the skill directory.

```sh
python3 -B scripts/check_wolfs_adjacent_lattice_embedding.py \
  --input examples/wolfs-adjacent-lattice-n15-n16-nonzero.json
python3 -B scripts/check_wolfs_adjacent_lattice_embedding.py \
  --input examples/wolfs-adjacent-lattice-n63-n64-zero.json
```

The rejected fixture has the same real HNFs but omits the required inclusion
multiplier:

```sh
python3 -B scripts/check_wolfs_adjacent_lattice_embedding.py \
  --input examples/wolfs-adjacent-lattice-rejected-inclusion.json
```

## Boundary and provenance

The scale and reference-error asymptotics in R132 imply that eventual
\(J_n=0\) is equivalent to \(\gamma\in\mathbb Q\). Its polynomial
bound on \(J_n\) also uses an explicit sequence of common multipliers.
Proving nonzero defects at infinitely many indices remains open.

| Local source snapshot | SHA-256 |
| --- | --- |
| `euler-gamma-irrationality/rounds/132.md` | `f6eacd4bbf58cf29d65e755628e44b5c8dff95b1d9e1db278e0cc06aaf57bca8` |
| `euler-gamma-irrationality/proofs/wolfs-adjacent-multiplier.md` | `b9d76dd2ecb9027c07efa1d4438484608919a78565ae1528937498ece430221f` |
| `euler-gamma-irrationality/computation/formal/wolfs_adjacent_multiplier.py` | `9f6644649996e4a447697589e854850d444e9ddc19af23a2177f3983f713144a` |
| `euler-gamma-irrationality/computation/formal/wolfs_adjacent_multiplier.json` | `b502377214353c7b62bdb21f17dc124c39e06258549709e352315ed6c5301b98` |

The finite rational sums are Wolfs--Van Assche, arXiv:2404.09799v3,
Proposition 2.5--2.6 and Theorem 1.2, as implemented in this skill's
`check_wolfs_power_determinant.py`.
