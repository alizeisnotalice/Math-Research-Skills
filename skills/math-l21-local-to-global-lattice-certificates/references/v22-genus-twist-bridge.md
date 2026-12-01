# Genus bracket and quadratic twist in the V22 point-supply argument

The source in use is Bhargava–Burungale arXiv:2611.16130v2, physical
PDF p. 7, equation (2.4). It calls the published Tian–Yuan–Zhang,
*Asian Journal of Mathematics* 21(4) (2017), 721–774,
Theorem 3.5(1) and (2), printed p. 740, Lemma 3.18 and the second
bracket in the proof of Theorem 3.5(2), p. 760.
[Preprint v2](https://arxiv.org/abs/2611.16130v2) ·
[Published TYZ](https://doi.org/10.4310/AJM.2017.v21.n4.a5) ·
[Author-hosted published version](https://web.math.princeton.edu/~shouwu/publications/cn.pdf)

## Point-supply premises

For the preprint's positive squarefree \(D\equiv5\pmod8\), the second
bracket has \(d_0\equiv7\pmod8\) and \(d_i\equiv1\pmod8\) for \(i\ge2\).
Its \(d_1\) is forced to be \(3\bmod8\) by the product \(D\). The
coefficient is the class-group genus sum over that bracket, including
the factor at \(d_0\). Use the
[two-star Rédei checker](two-star-redei-genus.md) for the restricted
finite construction.

The published argument imposes evenness of both bracket sums under
\(P(D)\in A(K_D)^-+A[4]\). The preprint uses the contrapositive of the
second bracket implication. An odd second sum excludes membership.
The torsion containment in Lemma 3.18 then shows that \(P(D)\) is
non-torsion. Apply Theorem 3.5(1) to move \(2P(D)\) by a 2-isogeny
into \(E_1(K_D)^-\). The kernel is finite, so the image also has
infinite order. The paper's analytic rank-one conclusion separately
uses the nonzero vector in the opening statement of Theorem 3.5
and the root number. Identification of a specified \(x\)-squareclass
uses the descent argument in the preprint after (2.5).

## Finite coordinate interface

Let \(s^2=-D\), \(K_D=\mathbb Q(s)\) and \(\sigma(s)=-s\). For
\((X,Y)\) supplied on \(E_D:Y^2=X^3-D^2X\), the twist into
\(E_1:y^2=x^3-x\) is
\[
 (x,y)=(-X/D,\; Ys/D^2).
\]
The inverse is \(X=-Dx,\ Y=-Dsy\). When \(y=c s\) this gives \(Y=D^2 c\).
Substitution gives \(y^2=-Y^2/D^3=x^3-x\). Conjugation fixes
\(x\) and negates \(y\), so the image lies in \(E_1(K_D)^-\).
Conversely a point in that subgroup has \(x\in\mathbb Q\) and
\(y\in s\mathbb Q\), giving rational inverse coordinates.
The point at infinity maps to itself.

~~~sh
python3 -B scripts/check_v22_genus_twist_bridge.py --input examples/v22-genus-twist-d21.json
python3 -B scripts/check_v22_genus_twist_bridge.py --input examples/v22-genus-twist-d2373.json
python3 -B scripts/check_v22_genus_twist_bridge.py --input examples/v22-genus-twist-wrong-radicand.json
~~~

For the printed \(D=21\) point \((28,98)\), the exact image is
\((-4/3,(2/9)s)\). The second fixture uses the printed \(D=2373\)
point. The rejection changes \(-D\) to \(D\). The executable scope
is the bracket residues and coordinates of supplied finite points.
Applying the genus-point theorem still requires squarefreeness,
oddness of the specified genus sum, and the stated isogeny and descent
inputs.
