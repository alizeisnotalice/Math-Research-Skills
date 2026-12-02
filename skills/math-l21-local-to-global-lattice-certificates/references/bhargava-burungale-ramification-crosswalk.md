# Bhargava--Burungale split-sextic ramification crosswalk

This card records a finite, exact sub-check of Section 3 of Manjul Bhargava
and Ashay Burungale, *A Diophantine definition of \(\mathbb Z\) in
\(\mathbb Q\)*, arXiv:2611.16130v2 (19 November 2026), physical pp. 8--10.
The local PDF read has SHA-256
`11ab4dc80292a06dffedf5b3afadf5c11b5d56a0d916afb1910d1a04d62cf38f`.

It is an independent height route, not an audit or replacement of V22's
175-variable quartic. It does not establish V22's private-source H4
realization, conductor statement, or normalized trace bridge.

## Exact displayed crosswalk

Put \(C:w^2=G(x)\), where
\[
 G(x)=(x^2-1)(x^2-9)(x^2-25),\quad Y=(x+1)/2,
\]
and use the source's map
\[
 t=\frac{27Y^2}{4(Y^2-1)^3},\qquad
 1-t=\frac{(Y^2-4)(2Y^2+1)^2}{4(Y^2-1)^3}.
\]
The six finite branch points of \(C\to\mathbb P^1_Y\) are
\(-2,-1,0,1,2,3\), since
\[
 G(2Y-1)=64Y(Y-1)(Y+1)(Y-2)(Y+2)(Y-3).
\]
The sextic has even degree, so the fibre above \(Y=\infty\) has two
unramified hyperelliptic sheets.

| target \(t\) | point(s) on the \(Y\)-line | order on \(\mathbb P^1_Y\) | hyperelliptic index | local degree on \(C\) |
| --- | --- | ---: | ---: | ---: |
| \(0\) | \(0\) | 2 | 2 | 4 |
| \(0\) | \(\infty\) | 4 (in \(1/Y\)) | 1 | 4 |
| \(1\) | \(\pm2\) | 1 | 2 | 2 |
| \(1\) | \(2Y^2+1=0\) | 2 | 1 | 2 |
| \(\infty\) | \(\pm1\) | 3 (pole) | 2 | 6 |

Thus the three special local degrees are \(4,2,6\), with lcm \(12\).
The source separately invokes its moduli input: after fine \(V_1(5)\)-level
and finite étale theta choices, \(S\to X^*\) has those indices over
\(0,1,\infty\) and is étale elsewhere in characteristic zero. Given that
input, at the matched points the normalization of
\(C\times_{X^*}S\to C\) is étale: locally two tame maps with the same
index \(r\) normalize \(u^r=v^r\) into étale branches after finite factor
split.

There are branches of \(C\to X^*\) outside the orbifold triple. In
particular, \(Y=3\) is a branch point of \(C\to\mathbb P^1_Y\), while
\[
 t(3)=\frac{27\cdot3^2}{4(3^2-1)^3}=\frac{243}{2048}\notin\{0,1,\infty\}.
\]
This is harmless to the asserted base-change conclusion because
\(S\to X^*\) is étale at that value. This card does **not** say that
\(C\to X^*\) branches only over \(0,1,\infty\).

For an integral specialization diagnostic, the same value satisfies
\[
 t(3)-1=-\frac{1805}{2048}=-\frac{5\cdot19^2}{2048}.
\]
Thus the non-orbifold branch value reduces to \(1\) modulo \(5\) and
\(19\) (the denominator is a unit there). This is a separate finite
collision observation; it is neither the branch-parameter collision support
nor a determination of \(S_0\).

## Integral-model boundary and citation check

The source only says that outside an unspecified finite \(S_0\), containing
\(2\), suitable proper smooth models, the finite étale cover and the
abelian scheme extend. The displayed chart shows why no equality such as
\(S_0=\{2\}\) follows here:

- branch parameters collide modulo precisely \(2,3,5\);
- indices \(4,2,6\) are non-tame at \(2\) or \(3\);
- the named fine level is \(V_1(5)\).

The extra value above also meets the special value \(1\) modulo \(5\) and
\(19\). Whether that requires enlarging a chosen integral-model exclusion
set depends on the unreproduced global model, so it is recorded separately.

These are possible exceptional primes, not a proof that all or only they
occur in \(S_0\). Global integral models, theta choices and good reduction
remain retained inputs of the preprint.

For provenance only, the preprint cites Rafael von Känel and Arno Kret,
*Integral points on coarse Hilbert moduli schemes*, arXiv:2307.06944v1
(2023), Theorem 7.1(i) and its following sharpening. The arXiv record and
the authors' research pages identify it as a preprint/submitted work, not a
journal publication; this card does not substitute another von Känel--Kret
result. The citation identifies an input only and does not certify its use.

## Reproducible finite witness

~~~sh
python3 -B scripts/check_bb_ramification_crosswalk.py --input examples/bb-ramification-crosswalk.json
~~~

The checker proves only the displayed polynomial identity, branch arithmetic,
local-degree multiplication, lcm and candidate-prime support. It does not
prove the Shimura/theta cover, integral models, global normalization,
GL\(_2\)-type, the cited height theorem, or Proposition 3.1.
