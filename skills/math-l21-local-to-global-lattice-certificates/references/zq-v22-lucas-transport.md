# Transporting the scaled Lucas congruence in V22

The shared-product extraction in the [frozen manuscript](https://github.com/elliotglazer/diophantine-z-q/blob/eb618fce9aac93acc9eafdafcaa6dd3ead0a3d8f/manuscripts/quartic_v22.tex) gives hypotheses at one place above an odd consumed prime. In lines 479–486, divide the three homogeneous rows by the now nonzero \(s_4\). The variables are
\[
 T=2S_H/s_3,\quad B=1+4S_H/s_4,\quad
 \mathcal A/s_4=(A-1)B,\quad \mathcal P/s_4=T,\quad \mathcal Q/s_4=(A+1)T.
\]
Thus \(\mathcal H/s_4^2=F(A,T,B)\), where
\(F(A,T,B)=T^2-(A^2-1)TB+(A-1)^2B^2-1\).
This is the retained `q198:lucas-test` in the actual affine labels, including the offset \(1\) in \(B\) of the fourth block. The cleared equations and index conventions appear at lines 10878–10896.

Set \(\Delta=F(a,t,b)\). The ordinary third and fourth ratio tests, relative order-four logarithm estimates, and integral labels of lines 548–553 and 11131–11169 give \(v(T-t),v(B-b)\ge4\). The scalar calculation of lines 555–571 gives \(v(a(A-a))\ge3\). When \(v(a)\ge3\), integrality of \(\Delta\) gives the desired divisibility directly. Otherwise \(A\) is integral at the place. The other approximate labels are integral by their congruences. Polynomial substitution gives
\[
\begin{aligned}
F(A,T,B)-F(A,t,b)
 &= (T-t)(T+t-(A^2-1)B)\\
 &\quad+(B-b)((A-1)^2(B+b)-(A^2-1)t),\\
F(A,t,b)-F(a,t,b)
 &= (A-a)((A+a-2)b^2-(A+a)tb).
\end{aligned}
\]
Each parenthesized multiplier is integral. Because \(v(F(A,T,B))\ge4\), multiplying by \(a\) proves \(p^3\mid a\Delta\). This argument works in the relevant valuation ring and uses one common place throughout. For the separate input residual \(J_X\), lines 548–553 give \(v(L_1-\beta)\ge3\), where the ordinary ratio relation gives \(L_1\equiv n\pmod p\). The resulting \(v(\beta-n)\ge1\) implies divisibility of its reduced numerator. These finite congruence transfers consume the formal-ratio and reference-domain hypotheses of the manuscript.

## Rational replay

From the skill directory run:

~~~sh
python3 -B scripts/check_v22_lucas_transport.py examples/zq-v22-lucas-scaled-clause.json
~~~

The replay checks the divisibilities for one rational specialization. Its \(p=31\) case uses \(a=31\) and has \(31^3\mid a\Delta\) with \(31^4\nmid a\Delta\). Its \(T,B\) are nonintegers with locally invertible denominators. These supplied labels exercise the polynomial step. To use this step on V22, obtain the labels and their local precision from the curve charts and shared comparison slot.
