# Discriminant support for the split-sextic lift

Bhargava–Burungale v2 §3, proof of Proposition 3.1 under *Lifting rational
points* and *The Faltings height*, supplies the following conditional
arithmetic interface. The geometric input is the
[finite étale cover](bhargava-burungale-ramification-crosswalk.md)
extended over the complement of a fixed finite set \(S_0\) containing 2.

## From a rational point to discriminant support

For \(x=a/b\) in lowest terms with \(G(x)\ne0\), put
\[
 G(x)=\frac{(a^2-b^2)(a^2-9b^2)(a^2-25b^2)}{b^6}.
\]
The denominator is a square. Form the signed squarefree representative
\(D_x\) from the numerator, so \(G(x)=D_x c^2\) with rational \(c\).
The fundamental discriminant of \(K_x=\mathbb Q(\sqrt{D_x})\)
is \(D_x\) when \(D_x\equiv1\bmod4\) and \(4D_x\) otherwise.
For \(D_x=1\), take \(K_x=\mathbb Q\), discriminant 1.

The point of the proper curve over \(K_x\) extends over its valuation
rings away from \(S_0\). Pull back the finite étale cover at this section.
A chosen field factor \(L_x\) is unramified over \(K_x\) there and has
\([L_x:K_x]\le\deg(Z/C)\). Discriminant transitivity gives
\[
 |\operatorname{disc}(L_x)|=
 |\operatorname{disc}(K_x)|^{[L_x:K_x]}
 \left|N_{K_x/\mathbb Q}\mathfrak d_{L_x/K_x}\right|.
\]
The relative factor contributes only primes in \(S_0\). The base
factor contributes primes dividing \(D_x\) and possibly 2. Put
\(N_0=\prod_{p\in S_0}p\) and
\(U_x=\operatorname{Spec}\mathcal O_{L_x}[1/N_0]\).
The product of the omitted place norms \(N_{U_x}\) has prime support
exactly \(S_0\). Therefore
\[
 \operatorname{rad}(N_{U_x}|\operatorname{disc}(L_x)|)\mid N_0|D_x|.
\]
The proof uses this support inclusion. Wild ramification at primes
already in \(S_0\) does not require a uniform bound on their exponents.

## Height theorem used by the preprint

Von Känel–Kret v1 Theorem 7.1(i) concerns abelian schemes over an open
number-ring base of product GL2-type with \(G_{\mathbb Q}\)-isogenies.
Definition (7.1) requires a field \(F\subset\operatorname{End}^0(A)\) of
degree \(\dim A\) and isogenies from each conjugate intertwining the
actions of \(F\). In the B–B application, the quaternionic action
contains \(F_0=\mathbb Q(\sqrt2)\), and Lemma 3.2 provides the
\(\mathcal O\)-linear conjugate isogenies. The statement immediately
after Theorem 7.1 sharpens its exponent \(24g\) to \(\max(24,5g)\).
For \(g=2\) this is 24, and the uniformly bounded field degree makes
the theorem's prefactor uniform. The construction still needs the
integral models, extension of the action, and a comparison of the
theta height with \(h(x)\). V22 has a different modular-height proof
with its own private sources.
[Bhargava–Burungale v2 §3](https://arxiv.org/html/2611.16130v2#S3) ·
[von Känel–Kret v1 §7](https://arxiv.org/html/2307.06944v1#S7)

## Reproduce the finite arithmetic

~~~sh
python3 -B scripts/check_bb_lift_radical.py --input examples/bb-lift-radical-x2.json
python3 -B scripts/check_bb_lift_radical.py --input examples/bb-lift-radical-x3-over-2.json
python3 -B scripts/check_bb_lift_radical.py --input examples/bb-lift-radical-rejected.json
~~~

The examples illustrate the arithmetic for the quadratic base field
itself, with an illustrative exceptional set. For \(x=2\) the radical
is 210 and divides 1050. For \(x=3/2\) it is 2730 and divides 40950.
The rejected record introduces a prime 11 outside the supplied support.
The verifier checks exact integers and the supplied lift data. The
actual \(S_0\) and the field factor over the geometric point still come
from the finite étale construction.
