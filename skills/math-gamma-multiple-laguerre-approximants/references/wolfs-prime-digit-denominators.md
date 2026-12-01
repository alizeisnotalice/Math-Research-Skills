# Prime-digit audit for reduced Wolfs–Van Assche denominators

At \(x=1\), put \(U_n=n!F_{n;2}^{(I)}(1)\) and
\(V_n=n!F_{n;1}^{(I)}(1)\). Write \(q_n\) for the denominator of \(V_n/U_n\)
in lowest terms. The finite pair is the type-I mixed-Laguerre pair in
Walter Van Assche and Thomas Wolfs, *Rational approximation of Euler's
constant using multiple orthogonal polynomials*, arXiv:2404.09799v3
(15 April 2025), Propositions 2.5–2.6, physical pp. 9–10.
The journal reference is *Combinatorial and Number Theory* **14** (2025),
141–162. [Version 3](https://arxiv.org/abs/2404.09799v3) ·
[Journal record](https://doi.org/10.2140/cnt.2025.14.141)

The locally checked R97 source artifacts have SHA-256
2d5166cfff9c83e46ad2077b8ce2de77d5fac337d5aa12658a60120603073b18
for the round report,
c7083402e6a1916ffad77f343c77e4713bc248755fed5a336bcae51c1a35d212
for the proof note, and
607c07750a14e98c57bccd98dca2087cef4a24024e7d9a33cc27d7d5daa99a25
for its original finite checker. The exact replay covers 6,465
\((n,p)\) inputs, and matches the stored output byte for byte.

## Exact local residue rule

For a prime \(p\le n\), write the base-\(p\) digits as
\(n=(a,d_{h-1},\ldots,d_1,r)_p\), where \(h=\lfloor\log_p n\rfloor\).
Let \(H_j\) be the \(j\)-th harmonic number, including \(H_0=0\). Define
\[
 X=U_r\prod_{i=1}^{h-1}\binom{2d_i}{d_i},\qquad
 A=\binom{2a}{a},\qquad B=\binom{2a}{a}(4H_a-H_{2a}).
\]
The product \(B\) is \(p\)-integral, including when its two factors have
a \(p\)-factor and a \(p\)-pole. The finite digit calculation yields
\[
 U_n\equiv XA\pmod p,\qquad p^hV_n\equiv XB\pmod p.
\]
For \(XB\not\equiv0\pmod p\), exact cancellation in the quotient gives
\(v_p(q_n)=h+v_p(U_n)\).

- If also \(XA\not\equiv0\pmod p\), the exponent is exactly \(h\).
- If \(2a\ge p\) and \(X\not\equiv0\pmod p\), the leading digit has a carry.
  Then \(B\) is a unit and the displayed exact formula gives at least
  \(h+1\). The checker reports the observed finite valuation separately.
- If \(XB\equiv0\pmod p\), the rule leaves the valuation undetermined.
  The fixture \(n=65,p=5\) has two zero residues and the actual reduced
  denominator has \(v_5(q_{65})=5\).

## Reproduction

Run from this skill directory.

~~~sh
python3 -B scripts/check_wolfs_prime_digits.py --input examples/wolfs-prime-digits-exact.json
python3 -B scripts/check_wolfs_prime_digits.py --input examples/wolfs-prime-digits-carry.json
python3 -B scripts/check_wolfs_prime_digits.py --input examples/wolfs-prime-digits-degenerate.json
python3 -B scripts/check_wolfs_prime_digits.py --self-test
~~~

The fixtures compare the digit rule with exact reduction of the finite
rational approximants. The large-denominator asymptotics and the sign or
magnitude of \(\gamma-V_n/U_n\) require separate inputs.
