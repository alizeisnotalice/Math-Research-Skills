# Two-source lens obstruction for a single radius field

Fix the centered open Euclidean ball maximal operator and one threshold
with \(\lambda\omega_n=1\). Put unit atoms at \(\pm a e_1\), where
\(R=2^{1/n}\), \(\delta=R-1\), and \(a=(1+R)/2\).
Let \(K=B(ae_1,R)\cap B(-ae_1,R)\). The strict maximal level set \(E\)
is the disjoint union of the two open unit balls and \(K\).
The proof lists every capture count and its radius cutoff: below \(1\)
for a single atom and below \(R\) for two. The centre spacing \(1+R\)
separates the single-atom balls from \(K\).

For a positive Euclidean 1-Lipschitz field \(r(x)\), keep only those
\(x\) where its radius is a strict witness. Let \(V\) be the supremum
of the covered volume over such fields. The round-311 estimate is
\[
 |K|/2000\ \le\ |E|-V\ \le\ |K|\qquad(n\ge32).
\]
The upper bound comes from constant radii approaching \(1\) from below.

## Check the obstruction

Put \(T=\delta/n\), \(t=\delta-T\), and
\(H^2=R^2-a^2=\delta+3\delta^2/4\).
For \(x\) an axial coordinate and \(u\) orthogonal, select the belt
\[
 A=\{(x,u):2T<x<3T,\ (R-T)^2-(a+x)^2<|u|^2<R^2-(a+x)^2\}.
\]
This is inside \(K\). Every legal radius there exceeds \(R-T\)
because the far atom must be included. At the translated point in
\(A+t e_1\), the squared distance to \(a e_1\) is bounded above by
\[
 1+\delta^2+(2a-2\delta)T+T^2-(4a-2t)x<1 .
\]
Use \(\delta\le1/n\), \(2a-2\delta\le2\), \(T\le1\),
\(4a-2t\ge4\) and \(x>2T\). These translated points now belong
to a single-source component, with legal radius below \(1\).
The required change exceeds \(R-T-1=t\) over distance \(t\).
A field misses at least one point of every pair, and integrating
the disjoint pairs gives a loss of at least \(|A|\).

For the volume comparison set \(p=(n-1)/2\) and
\(S(x)=H^2-2ax-x^2\). The lens volume is
\(2\omega_{n-1}\int_0^{\delta/2}S(x)^p\,dx\).
The upper bound \(S(x)^p\le H^{2p}e^{-2apx/H^2}\) gives
\(|K|\le3T\omega_{n-1}H^{2p}\). On the belt,
\(S(x)\ge H^2(1-7/n)\), and the removed disk leaves at least
\(1-e^{-0.45}\) of each section. The section factor
\((1-7/n)^p\) is at least \(e^{-4.5}\). Thus
\[
 |A|/|K|\ge e^{-4.5}(1-e^{-0.45})/3>1/2000.
\]
For the final comparison, \(e<11/4\) implies \(e^{4.5}<128\),
and \(e^{0.45}\ge29/20\) gives the rational lower bound
\(9/(29\cdot 384)>1/2000\).

The lost fraction here is measured against the added lens.
Indeed \(K\subset B(0,H)\), so \(|K|/|E|\le H^n/2\to0\)
for this family. A conclusion about an arbitrarily small best covered
fraction of the full maximal level set requires another family and
a proof that its conflicting windows carry a large fraction of the
total volume.

Source is round 311 at commit
3c34cac512262dde89e888f1e30c0431093d672c.
The finite quadrature run uses normalized sections at
\(n=32,64,128,512\), and estimates the belt-to-lens ratio near
\(0.0273\). The displayed loss bound comes from the analytic comparison.
