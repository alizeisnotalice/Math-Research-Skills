# Phase-independent separation on fourth-power indices

Use this check when a Laguerre real-error argument must select an index of
the form \(n=M^{4k}\) and the phase offset is unknown. On earlier rounds
the adjacent-interpolation tool locates crossings as a function of general
degree. Here the question is whether an entire sparse exponent block can
sit close to those crossings.

## Finite certificate

Set \(T_k=4M^{3k}+3M^k/8\) and let \(E\) shift \(k\) by one. The
integer difference operators \(L_1=(E-M)(E-1)\) and
\(L_2=(E-M^3)(E-1)\) annihilate constants. If the three numbers
\((T_{k+i}+\phi)/\pi\), \(0\le i\le2\), all have distance at
most \(b\) to a half-integer, then
\[
  \operatorname{dist}(L_jT_k/\pi,\mathbb Z)\le \|L_j\|_1 b
\]
for both operators. This follows by subtracting the three chosen
half-integers and observing that their integer combination is integral.
Their coefficient norms are \(2(M+1)\) and \(2(M^3+1)\).

[The checker](../scripts/check_wolfs_power_phase.py) encloses \(\pi\)
by Machin's identity with alternating rational remainders. It computes a
lower bound for each distance and divides by the corresponding coefficient
norm. The larger bound applies to at least one phase for every \(\phi\).
The witness exponent can depend on \(\phi\). The distance is measured
after dividing the phase by \(\pi\).

~~~sh
python3 -B scripts/check_wolfs_power_phase.py 2 2
python3 -B scripts/check_wolfs_power_phase.py 2 6 --triple
~~~

The first command searches \([2,8]\) and gives the triple \(6,7,8\).
The second verifies only that triple. Both certify distance at least
\(82827951921/10^{12}\). The returned integer is rounded down. Exit 1
means the numerical certificate found no positive bound at the reported
resolution. Exit 2 indicates an invalid argument.

## Infinite exponent blocks

The two operator outputs are \(C M^{3k}\) and \(D M^k\), with
\[
 C=4(M^3-1)(M^3-M),\qquad
 D=\tfrac38(M-1)(M-M^3),\qquad
 3C=-32(M^2+M+1)D.
\]
For a fixed \(M\ge2\), set
\[
 \delta=\bigl(8(M+1)\max\{3M^2(M+1),
               32(M^2+M+1)(M^3+1)\}\bigr)^{-1}.
\]
If the whole block \([K,3K+2]\) lies within \(\delta\) of the
half-integers after phase normalization, apply both operators at each
\(k\in[K,3K]\). For \(x=3C/\pi\) this bounds the distance of
\(M^j x\) to an integer by \(1/[4(M+1)]\), first on \([K,3K]\)
from the second operator, then on \([3K,9K+2]\) by taking the first
operator and multiplying by \(3,3M,3M^2\). The nearest integers
\(z_j\) must satisfy \(z_{j+1}=Mz_j\), since the integer difference
has absolute value at most \(1/4\). Thus
\(0<|x-z_K/M^K|\le M^{-(9K+2)}\).
Infinitely many such blocks contradict
\(\mu(\pi)\le 7.103205334137\ldots<8\); reciprocal and nonzero
rational scaling preserve the irrationality exponent. The published
bound is used as a quoted theorem. [Zeilberger–Zudilin, 2020, pp. 407–419](https://doi.org/10.2140/moscow.2020.9.407)

The Möbius mixture for fixed squarefree \(M\) has nonzero coefficient
\(\mu(M)/\varphi(M)\) at its first scale. To pass from phase
separation to a real error lower bound, require an asymptotic with a
nonzero cosine coefficient at that scale and higher scales
\(O_M(A_{2n})=o(A_n)\), for
\(A_n=\exp(-4n^{3/4}+\sqrt n+3n^{1/4}/8)\). Then some index in
every sufficiently late block satisfies \(|X_M(n)-\gamma|\gg_M A_n\).
The gamma argument also needs separate estimates on the reduced
denominator at the selected indices. The phase certificate accepts every
integer \(M\ge2\); the stated Möbius-mixture consequence uses squarefree
\(M\).

The local derivation is T2 Euler gamma round 115, report SHA-256
`1c705f40a6d458bb52a5f16d690bf26122ffcd66853db411872887a06895f101`.
The original finite program replays all 24 saved blocks. The four-mode
expansion and growing coefficient come from the published Laguerre
construction, while the nonzero oscillatory coefficient uses the
project's independent signed inverse-transfer argument. See
[Wolfs–Van Assche, Propositions 2.7–2.10](https://arxiv.org/abs/2404.09799v3).
