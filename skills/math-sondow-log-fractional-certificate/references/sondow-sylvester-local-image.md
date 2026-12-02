# Consecutive Padé local Sylvester image

For the adjacent logarithmic Padé polynomials \(L_n,L_{n+1}\), take

\[
H=L_nV+L_{n+1}W,\qquad \deg V<n,\quad \deg W<n-1,\quad \deg H<2n-1.
\]

The coefficient map is invertible over \(\mathbb Q\).  If
\(n+1<p\le2n\) is prime and \(r=2n-p+1\), its image over \(\mathbb Z_p\) is exactly

\[
 \{H:(t-1)^r\mid H(t)\pmod p\}.
\]

Thus the first \(r\) Taylor coefficients
\([u^j]H(1+u)=\sum_iH_i\binom{i}{j}\) give a finite local gate.  If they all
vanish modulo \(p\), the degree-bounded weights admit a \(p\)-integral lift.
On failure, the **weight common denominator** has \(p\)-adic order exactly one.
A reduced denominator for the harmonic output requires a separate cancellation calculation.

The checker accepts \(1\le n\le80\) and integral coefficients of \(H\) in
increasing-degree order. It checks the entire indicated prime band. With `exact_lift: true`, it also
solves the rational coefficient system and checks the resultant

\[
\operatorname{Res}(L_n,L_{n+1})=
2(-1)^{n(n-1)/2}\frac{n!}{(n+1)^{n-1}}
\prod_{j=2}^n\binom{2j}{j}^2.
\]

```sh
python3 -B scripts/check_sondow_sylvester_image.py \
  --input examples/sondow-sylvester-image-failure-n3.json
python3 -B scripts/check_sondow_sylvester_image.py \
  --input examples/sondow-sylvester-image-pass-n3.json
```

The first example uses \(H=1\). Its constant Taylor coefficient causes failure at \(p=5\) and
forces a single factor 5 in the weight denominator. The second uses \(H=(t-1)^2\) and passes the
same gate. A profile with \(H(1)=1\) forces failure throughout the prime band.
For an irrationality application, check the reduced output denominator
and prove nonzero, denominator-scaled decay along an infinite index set.

## Provenance and replay boundary

This is a local distillation of T2 round 143 and its formal proof.  The
canonical source program checked 27 resultants, 89 local image/rank cases and
five finite dyadic profiles.  Its saved output was replayed byte-for-byte
under Python 3.13.18 with python-flint 0.9.0.  The replay checks the finite outputs of the original implementation.

| local source | SHA-256 |
| --- | --- |
| `euler-gamma-irrationality/rounds/143.md` | `1e62fe796b018442c16574c598a5f979b41b7f5b9e16ba91a3caceec1a9099bf` |
| `euler-gamma-irrationality/proofs/sondow-sylvester-profile.md` | `88183487ec1e62efb34e3c09f73ad946574588a5f025f3ae96a6a177ac3e845e` |
| `euler-gamma-irrationality/computation/formal/sondow_sylvester_profile.py` | `a2b076cbdc660b3d71683bbfea1faafe14ffe77ccb193bb3a3828b246b02727f` |
| `euler-gamma-irrationality/computation/formal/sondow_sylvester_profile.json` | `0895f0f64a4a51b61b2af6a4424de05786de0ed063b3630e175052e5140bf9c1` |
