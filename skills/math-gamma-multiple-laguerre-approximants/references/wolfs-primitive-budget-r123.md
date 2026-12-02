# Primitive HNF prime-power budget

Use this finite audit after a four-jet calculation has already supplied a
primitive Hermite normal form
\[
 (Q,P)=(Gk,Sk+H\ell),\qquad \gcd(G,H,S)=1.
\]
It controls which rational slopes this lattice can produce before any
continued-fraction reduction.

For a positive integer \(B\), factor \(H\) completely and put
\[
 Z(B)=\prod_{\substack{p\mid H\\p^{v_p(G)}>B}}p^{v_p(H)},
 \qquad c=H/Z(B).
\]
If \(0<k<Z(B)\), the slope \(P/Q\) cannot equal a reduced rational
\(a/b\) with \(1\le b\le B\). At every eligible prime,
\(Ga/b-S\) is a unit, so equality
\((Ga/b-S)k=H\ell\) forces the full \(H\)-prime-power into \(k\).
The product \(Z(B)\) then divides \(k\), a contradiction.

The checker takes the HNF and complete factorisation of \(H\) as explicit
input. It selects eligible full prime powers and checks a supplied
\((d,k,\ell)\) with \(d\mid k<Z(B)\). It computes
\[
 D=\gcd(Gk,Sk+H\ell),\quad q=Gk/D,\quad p=(Sk+H\ell)/D
\]
and requires \(d\mid D\). With a supplied exact rational reference \(y\),
it also checks \(\lvert Gky-(Sk+H\ell)\rvert\le dc\), hence the reduced
reference residual is at most \(dc/D\).

~~~sh
python3 -B scripts/check_wolfs_primitive_budget.py \
  --input examples/wolfs-primitive-budget-n16.json
~~~

The reproduced round-123 \(n=16\) case has
\((G,H,S)=(21621600,2402400,99751)\), \(B=5\), \(Z=2402400\),
\(k=2052352\), and \(D/d=32\). The rejected example omits factors of \(H\).

This original project derivation builds on the published finite
Wolfs–Van Assche type-I pair. The four-jet HNF is a supplied input to
this checker. To certify the true integer form, transform a certified
interval \(I\) for \(\gamma\) into \(qI-p\). In this example the Brent–McMillan
enclosure at index 138 proves
\(-9136797/10^9<q\gamma-p<-9136796/10^9\). Rationality would force a
denominator at least 110 for this finite example. An irrationality proof
via the displayed bound needs a sequence with \(D/(dc)\) tending to infinity
and the transferred reference error tending to zero. [Published finite pair](https://doi.org/10.2140/cnt.2025.14.141)

The round-123 report, proof, script, and frozen certificate have SHA-256
values a98d871092018086ffcaf37c0940e3bb6c83287e2a954759f64395e81eae3ead,
4643edff3c364d67bbe29261eb4d129c68e36f6f1550963318d9eade015597e9,
f203ffb33bee4be6d1cd20345a537ad67395e3ffcd850b833fb351502f4294b3,
and 9fd70701eda48e8dcb2477658809b14bcbf05ae663c697b176a3d117641ad43e.

## The least lift of a reduced slope

Given a reduced \(p/q\), \(q>0\), set \(w=\gcd(G,q)\) and
\(h=\gcd(H,(Gp-Sq)/w)\). Lifting the first coordinate forces
\(k=(q/w)i\). The second coordinate requires \(H\mid i(Gp-Sq)/w\).
Thus the least lift has
\[
k_{\min}=(q/w)(H/h),\qquad \ell=(Gp-Sq)/(wh).
\]
It is admitted exactly when \(k_{\min}<Z\). Equality is outside the
strict budget. Use the three input fields `HNF`, `B` and
`H_factorisation`. An existing candidate example also works as a budget
input.

~~~sh
python3 -B scripts/check_wolfs_primitive_budget.py \
  --input examples/wolfs-primitive-budget-n16.json --slope 127/220
~~~

For the \(n=16\) bounded-search winner, \(k_{\min}=218400\) and
\(Z=2402400\). In this same lattice slope zero first lifts at \(k=Z\).
For an admitted slope, there is an eligible prime dividing \(h\). At
each such prime \(r\), its valuation in \(q\) equals its valuation in
\(G\), since \(S\) is a local unit and \(p/q\) is reduced. Proving
nonvanishing across indices requires a further argument.

The local source is the R124 least-lift derivation, proof SHA-256
`c0604ef347562bbe2f22fcea7f148726e577de0bfb8adee4ae9805833e6695df`.
