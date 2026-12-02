# Sparse-power determinants for Wolfs--Van Assche mixtures

For squarefree \(M\), put

\[
X_M(n)=\frac{1}{\varphi(M)}\sum_{d\mid M}\mu(M/d)dR_{dn},
\qquad x_h=X_M(M^h)=p_h/q_h
\]

in lowest terms. The R114 project derivation combines the R111 local sieve
with two distinct heights. If \(k>h\) are in its eventual range, then for
every \(p\mid M\),

\[
v_p(p_hq_k-p_kq_h)
=2h+v_p(C_p)+v_p\!\left(\prod_{\ell\mid M}(\ell^2+\ell+1)\right).
\]

Once the local sieve supplies the two valuations
\(2h+v_p(C_p S_M)\) and \(2k+v_p(C_p S_M)\), require both to be
nonnegative. The reduced denominators are then units at \(p\), and the
valuation of the difference is the smaller of the two. Multiplying by the
two unit denominators preserves that valuation.

Thus the sparse-power tail is pairwise distinct. Given any fixed real target,
at most one member can equal it. This supplies eventual nonzero linear forms
once their integer normalisation is already fixed.

Run the finite exact audit on a pair whose largest expanded degree is at most
512.

~~~sh
python3 -B scripts/check_wolfs_power_determinant.py \
  --input examples/wolfs-power-determinant-m2-h3-k4.json
python3 -B scripts/check_wolfs_power_determinant.py \
  --input examples/wolfs-power-determinant-m3-h2-k3.json
~~~

The first input has `finite_formula_match` set to true. The second is accepted as
`accepted-pre-asymptotic`, because the exact determinant is nonzero but its
actual 3-adic order has not yet reached the eventual formula. A finite match
does not certify the unknown threshold \(H_M\), so the output never labels
a height as globally stable.

The same derivation uses the real envelope \(A_n\) to give

\[
q_hq_k\gg_M \frac{M^{2h}}{A_{M^h}}.
\]

This is a lower bound on a product. It supplies no upper bound for either
factor. A sufficient remaining arithmetic condition for the intended
irrationality route is \(\liminf_h q_h A_{M^h}=0\), which this checker does
not establish.

## Sources and scope

The finite type-I mixed Laguerre pair is Thomas Wolfs and Walter Van Assche,
*Rational approximation of Euler's constant using multiple orthogonal
polynomials*, arXiv:2404.09799v3, Propositions 2.5--2.6, physical pp. 9--10.
It appeared in *Combinatorial and Number Theory* **14** (2025), 141--162,
DOI [10.2140/cnt.2025.14.141](https://doi.org/10.2140/cnt.2025.14.141).

The sparse-power determinant argument is the local project derivation in
euler-gamma-irrationality/proofs/wolfs-power-determinants.md, whose source
scope is distinct from the paper's finite construction and real upper
envelope. It is included here as a conditional interface for the stated
local formula and not as a published irrationality result.
