# Complete two-atom strict superlevel volume in three dimensions

For

\[
 \mu=m_1\delta_{x_1}+m_2\delta_{x_2},\qquad m_i,\tau>0,
\]

write (r_i^3=m_i/\tau) and (R^3=(m_1+m_2)/\tau).  With the usual
normalization (M_B^c\mu>\tau/\omega_3), a one-source witness gives the
open ball (A_i=B(x_i,r_i)), and a two-source witness gives

\[
 B(x_1,R)\cap B(x_2,R).
\]

There are no other nonempty captured source sets.  Consequently the complete
strict superlevel set is

\[
 E=A_1\cup A_2\cup\bigl(B(x_1,R)\cap B(x_2,R)\bigr).
\]

Since (A_i\subset B(x_i,R)), inclusion--exclusion cancels
(A_1\cap A_2) and gives, up to null sphere boundaries,

\[
 \frac{|E|}{\pi}=V(r_1)+V(r_2)+L(R,R)-L(r_1,R)-L(R,r_2),
 \qquad V(a)=\frac{4a^3}{3},
\]

where (L(a,b;s)/\pi) is the three-dimensional lens coefficient.  It is
zero for (s\ge a+b), (4\min(a,b)^3/3) for
(s\le |a-b|), and otherwise

\[
 \frac{(a+b-s)^2\bigl(s^2+2s(a+b)-3(a-b)^2\bigr)}{12s}.
\]

The equalities include external and internal tangency.  When centers coincide,
the coefficient is the smaller ball volume.  These closed-ball formulas are
legitimate for the strict open-ball level set because the relevant boundaries
have Lebesgue measure zero.

`scripts/enclose_two_atom_superlevel_volume_3d.py` does **not** assume that
cube roots of (m_i/\tau) are rational.  It constructs directed dyadic square
and cube-root brackets.  Lens volume is monotone in each radius and antitone
in center separation, so substituting lower radii/upper separation gives a
lower lens bound and the reverse substitution gives an upper lens bound.  The
reported normalized weak quotient is rational because the factor of \(\pi\)
cancels with \(\omega_3=4\pi/3\).

For dimension one, use the already installed
`scripts/exact_line_atomic_superlevel.py`: it is exact for every finite
rational atomic input and hence also covers the two-atom case.  This component
therefore concentrates on the first nontrivial odd-dimensional volume formula.

Run a fixture and the internal geometry checks.

```sh
python3 -B scripts/enclose_two_atom_superlevel_volume_3d.py --input examples/two-atom-strict-superlevel-3d-overlap.json
python3 -B scripts/enclose_two_atom_superlevel_volume_3d.py --self-test
```

The self-test separately integrates cross-sectional disk areas for two proper
overlap cases, and checks tangent, contained, collocated, and separated cases.
This is only an exact finite two-atom computation in (\mathbb R^3); it does
not prove a general-dimensional centered maximal weak-type inequality.

The single-atom volume sum divided by $\pi$ is exactly $4(m_1+m_2)/(3\tau)$. Use this value directly even when one or both cubic radii are irrational. Coincident atoms give the same exact volume and normalized quotient one.

The above-one fixture has equal unit masses and separation two. Its exact rational quotient lower bound exceeds one. Use `strict_weak_quotient_above_one_certified` to check this comparison directly.
