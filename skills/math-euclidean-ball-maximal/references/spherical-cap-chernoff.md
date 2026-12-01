# Spherical-cap hit-count Chernoff certificate

For unit vectors \(v_1,\ldots,v_q\) in \(\mathbb R^d\), suppose the
frame/Bessel condition

\[
\sum_{i=1}^q v_i v_i^{\mathsf T}\preceq B I
\]

has already been checked.  Let \(U\) be uniform on the unit sphere, and let
\(N\) be the number of the corresponding caps hit at one fixed threshold.  If
each cap has probability at most \(p\), the spherical Brascamp--Lieb product
inequality gives the moment-generating-function premise used here.  For
\(k>qp\), the standard Chernoff choice yields

\[
 \Pr\{N\ge k\}\le \left(\frac{e q p}{k}\right)^{k/(2B)}.
\]

`scripts/certify_spherical_cap_chernoff.py` turns this into a reproducible
rational certificate for every rational \(k/(2B)=a/b>0\).  It computes an
upper Taylor enclosure for \(e\).  To establish a proposed rational cap
\(c\in(0,1)\), it checks exactly

\[
  (e_+qp/k)^a\le c^b.
\]

It thereby avoids a floating-point real power.  If the base is at least one,
the probability cap clips to one without evaluating a power.  A zero cap
probability or a request for more hits than directions gives the exact zero
bound.  The optional `--frame` argument invokes the adjacent exact
common-line checker and requires its line count and Bessel cap to agree with
the tail input.

The script has no direction-vector input.  Use it only after an independent
frame certificate has established the displayed matrix inequality and an
independent spherical-cap calculation has established \(p\).  It neither
derives the MGF premise nor proves a centered-ball maximal weak-type theorem.

The source is F. Barthe, D. Cordero-Erausquin and B. Maurey, *Entropy of
spherical marginals and related inequalities*, Journal de Mathématiques Pures
et Appliquées **86** (2006), 89--99, especially its spherical functional
inequality discussion in §§3--4.  The author-hosted published PDF is the
version used for this reference. [Published PDF](https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/JMPA06.pdf)

The current local archive inventory does not contain a hash-matched copy of
this article.  This card records the published citation and the conditional
finite consequence without promoting a local source identity.

## Reproduction

```sh
python3 scripts/certify_spherical_cap_chernoff.py \
  --input examples/spherical-cap-chernoff-positive.json
python3 scripts/certify_spherical_cap_chernoff.py \
  --input examples/spherical-cap-chernoff-rejected.json
python3 scripts/certify_spherical_cap_chernoff.py \
  --input examples/spherical-cap-chernoff-fractional.json \
  --frame examples/spherical-cap-chernoff-fractional-frame.json
python3 scripts/certify_spherical_cap_chernoff.py --self-test
```
