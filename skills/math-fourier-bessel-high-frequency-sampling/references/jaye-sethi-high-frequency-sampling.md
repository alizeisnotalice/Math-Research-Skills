# Jaye–Sethi high-frequency sampling gate

Put \(d\mu_\alpha(t)=c_\alpha t^{2\alpha+1}\,dt\) on \(\mathbb R_+\), using the source's Fourier–Bessel normalization.
Jaye and Sethi prove a Fourier–Bessel Paneah–Logvinenko–Sereda inequality for
\(\alpha>-1/2\). If
\[
 \mu_\alpha(E\cap[r,r+1])\geq\eta\mu_\alpha([r,r+1])\quad(r\geq0),
 \qquad \operatorname{supp}\mathcal F_\alpha f\subset[R,R+1],
\]
then, for all sufficiently large \(R\),
\[
 \lVert f\rVert_{L^2_\alpha(\mathbb R_+)}
 \leq C_{\alpha,\eta}\lVert f\rVert_{L^2_\alpha(E)}.
\]
The source does not provide this skill with a numerical value of its threshold or
constant. When \(\alpha\geq0\), its discussion combines the low-frequency result
with this theorem to cover all \(R>0\), still without making a callable constant.

For a periodic set \(E\) whose one-period section is a finite union of intervals,
the script exactly computes
\[
 \gamma=\inf_{r\geq0}|E\cap[r,r+1]|.
\]
If \(\gamma>0\), Proposition 2.1 in the source yields the positive bound
\[
 \eta\geq \frac{\gamma}{2}
 \left(\frac{\gamma/2}{\gamma/2+1}\right)^{2\alpha+1}.
\]
It is enough for the script to evaluate window overlap at every interval endpoint
and every endpoint shifted by \(-1\), modulo the period. Between consecutive such
points the overlap is affine.

The finite-union extension requires \(\alpha-1/2\in\mathbb N_0\) and a union of
\(N\) disjoint unit intervals. Its constant depends on \(\alpha,\eta,N\), not on
their positions. It does not license arbitrary bands or arbitrary real \(\alpha\).

- Local source. Jaye and Sethi, arXiv:2509.25500v2, physical pp. 2–5 and 9–16,
  SHA-256 `d327d8a324d062693d23d742ade9307da898cbafb1685fbc57e8fa7596c2de9b`.
- Published source. Jaye and Sethi, *Journal of Fourier Analysis and Applications*
  32, Article 48 (2026), [DOI](https://doi.org/10.1007/s00041-026-10252-4).
