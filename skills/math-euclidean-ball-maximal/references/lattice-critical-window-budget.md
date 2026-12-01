# Critical nearest-neighbor lattice window

For an arbitrary nonempty finite subset \(A\subset d\mathbb Z^n\) with equal masses, and in particular the complete grid
\[
A=d\{0,\ldots,M-1\}^n,\qquad d=\sqrt2+\frac{s}{n},\qquad
\lambda=\frac1{|A|\omega_n},
\]
use [`check_ball_lattice_critical_window.py`](../scripts/check_ball_lattice_critical_window.py).
R270 itself allows arbitrary finite subsets, with the nearest-neighbor graph degree replacing the full-box degree. The checker accepts either `grid_side` for the complete grid or `lattice_sparse_indices` for an explicit arbitrary finite subset. It records the exact cardinality, nearest-neighbor edge count, and average degree. It also uses directed rational bounds for \(\log2\) and \(\sqrt2\) to separate the supplied \(s\) from
\[
s_c=\frac{3\log2-2}{2\sqrt2}.
\]

For fixed \(s>s_c\), the R269 nearest-neighbor term is eventually positive. For fixed \(s<s_c\), it is eventually negative. R270 puts every non-nearest-neighbor configuration into a remainder whose base is superexponentially small after the reported local-count gate. The source leaves the absolute remainder constant unspecified, so a finite invocation must not be read as a numerical weak-type ratio or as a finite-dimension sign proof.

The source theorem covers equal-mass arbitrary finite lattice subsets at the displayed normalized threshold. The CLI's finite geometry input is either a complete cubic grid or a supplied sparse-index subset. It excludes unequal masses, arbitrary non-lattice point sets, arbitrary physical thresholds, and any dimension-uniform weak \((1,1)\) conclusion.

## Source record

Replayed from local project revision `6566e5e71498366984bc274197acf0601e23fd17` with CPython 3.13.18.

| Source | SHA-256 | Replayed result |
| --- | --- | --- |
| `rounds/268/report.md` | `7dee5f7fd10b8bdef6933dcfd707767201146296258806c06b89956253a7631f` | Pair correction and fixed-spacing sign |
| `rounds/268/verify.py` | `6ec477001184c54f55d681f2149a11c1c852446c0db2c19e5475c27353659c9e` | Scaled integral and three-source sections |
| `rounds/269/report.md` | `380e046fff7573b6022d39cba31cedebb96d8e8d2a5f8167a9cd133bdc74e43e` | Critical-window expansion |
| `rounds/269/verify.py` | `a9c775b2372287e8b233f69049e2bdc51dda64c53d26a4d737446b39f38881d8` | Sign samples and chain identities |
| `rounds/270/report.md` | `7c3013d640650f18113ea9a242c04d44782ee30953138a919fdbddc200a3b8c3` | Lattice nearest-neighbor reduction |
| `rounds/270/verify.py` | `06b7077206f3b5af60098e2fd50bffbe1647b14c2db7712ed82e0fab456f40a4` | Exact outside-region and edge checks |
