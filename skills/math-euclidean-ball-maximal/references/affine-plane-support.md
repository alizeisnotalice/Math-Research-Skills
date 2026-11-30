# Exact affine support and its weak-type consequence

Use `scripts/certify_ball_affine_support.py` when a finite positive atomic source is claimed to lie in an affine subspace of a specified dimension.  It accepts only rational coordinates, computes the affine rank by exact row reduction, and records a Gram-matrix formula for orthogonal projection.  This is useful before applying a plane-supported estimate; it is not a test for an arbitrary absolutely continuous input.

## Input and certificate

The required JSON fields are `ambient_dimension` and a nonempty `atoms` array.  Each atom has a positive rational `mass` and a `point` of that ambient length.  The optional `affine_dimension_cap` verifies `rank <= cap`; `claimed_affine_dimension` verifies equality.  Either failed assertion gives exit code 1.  Malformed data gives exit code 2.

With first point `p0` and selected independent differences \(b_1,\ldots,b_k\), the script emits
\[
 G_{ij}=b_i\cdot b_j,\qquad
 \Pi_P(y)=p_0+\sum_i c_i b_i,
 \quad c=G^{-1}\bigl((b_i\cdot(y-p_0))_i\bigr).
\]
All arithmetic, including \(G^{-1}\), is over the rationals.  Each source witness has zero residual exactly.  Optional probe points make the normal residual visible without changing the certified source plane.

Run the accepted and deliberately rejected fixtures with:

```sh
python3 -B scripts/certify_ball_affine_support.py --input examples/affine-support-positive.json
python3 -B scripts/certify_ball_affine_support.py --input examples/affine-support-dimension-cap-rejected.json
python3 -B scripts/certify_ball_affine_support.py --self-test
```

## Plane-supported centered-ball estimate

Let \(\mu\) be a finite positive Borel measure on \(\mathbb R^n\), of total mass \(s_0\), supported on an affine \(k\)-plane.  For the centered Euclidean-ball maximal operator
\[
 M_B^c\mu(x)=\sup_{r>0}\frac{\mu(B(x,r))}{\omega_n r^n},
\]
the following dimension-dependent bound is sufficient:
\[
 \alpha\,|\{M_B^c\mu>\alpha\}|\le C(k)s_0,
\]
where \(C(0)=1\), and for \(k\ge1\) one may take
\[
 C(k)=\max\!\left\{9^k,
 32^k\frac{e}{\omega_k}\frac{2^{2k-1}\Gamma(k/2)}{\log2}\right\}.
\]
This is a low-support-dimension result.  Its constant is not uniform in \(k\), and the certificate must not be used to infer a dimension-free weak \((1,1)\) estimate for general full-dimensional measures.

### Proof of the displayed estimate

For \(k=0\), the source is one point mass and the strict level set is a ball of volume \(s_0/\alpha\).  Suppose first \(n<2k\).  On any compact subset of the strict level set, choose finitely many strict witness balls and retain a decreasing-radius disjoint subfamily.  The original balls lie in the triples of the retained balls, so
\[
 \alpha |K|<3^n\sum_i\alpha\omega_n r_i^n
 <3^n\sum_i\mu(B_i)\le3^ns_0\le9^ks_0.
\]
Inner regularity finishes this case.

Now take \(n\ge2k\), move the supporting plane to \(\mathbb R^k\times\{0\}\), and write a witness center as \((u,v)\).  Let \(h=|v|\), \(s=(r^2-h^2)^{1/2}\), and choose uniquely \(a=2^{-j}\), \(j\ge1\), with \(a<s/r\le2a\).  At the dyadic tangential scale \(2s<\ell\le4s\), the section meets at most \(2^k\) cubes.  Hence one cube is qualified by
\[
 \mu(Q)>2^{-k}\alpha\omega_n\left(\frac{\ell(Q)}{8a}\right)^n.
\]
Raise it to its largest qualified ancestor \(Q^*\).  If its mass is \(q\), side is \(L\), and
\(t=(q/(2^{-k}\alpha\omega_n))^{1/n}\), then \(L<8at\) and the original witness has \(r<t\).  The associated centers lie in the cylinder of volume at most
\[
 (2L)^k\omega_{n-k}t^{n-k}(1-a^2)^{(n-k)/2}.
\]
For a fixed \(a\), maximal cubes are disjoint.  Summing them and using the two preceding inequalities gives the cost
\[
 32^ks_0\frac{\omega_{n-k}}{\omega_n}
 a^k(1-a^2)^{(n-k)/2}.
\]

Finally, slicing the unit \(n\)-ball at \(|u|\le n^{-1/2}\) gives
\[
 \frac{\omega_{n-k}}{\omega_n}\le\frac{e}{\omega_k}n^{k/2}.
\]
Put \(x=\sqrt n\,a\).  Since \(n-k\ge n/2\), the last two factors are at most \(x^ke^{-x^2/4}\).  The dyadic intervals \([x/2,x]\) have disjoint interiors, and
\[
 \sum_xx^ke^{-x^2/4}
 \le2^k\int_0^\infty z^{k-1}e^{-z^2/4}\,dz
 =2^{2k-1}\Gamma(k/2).
\]
This proves the second term in \(C(k)\).  The argument uses only strict witnesses and countable maximal cubes, so no maximizing radius is assumed.

## Scope boundary

The script is a finite exact gate; the proposition applies to any finite positive Borel measure already known to be supported on the certified plane.  A zero-thickness plane decomposition of a general \(L^1\) density does not supply positive-mass components of this kind.  For sources merely near a plane, the thickened-section geometry must be estimated separately.
