# Walsh degree and polynomial degree on the sign cube

Index the sign cube by bit masks, where bit \(i=1\) means \(x_i=-1\). In the uniform law, \(\chi_S(x)=\prod_{i\in S}x_i\) satisfies \(\mathbb E\chi_S\chi_T=\mathbf1_{S=T}\). The \(2^n\) characters form an orthonormal basis of all real functions on the cube. Consequently
\[
P(X)=\sum_S{\widehat f(S)}\prod_{i\in S}X_i
\]
evaluates to \(f\). It is the unique multilinear polynomial representative. If another polynomial \(Q\) represents \(f\), replacing each exponent by its parity preserves all cube evaluations and cannot increase the total degree. By uniqueness this reduction is \(P\). Thus the Walsh degree is the least total degree among polynomial representatives, with constants assigned degree zero. Positive variance forces a nonzero nonconstant coefficient, so the dimension and the degree bound are both at least one.

Evaluation preserves the range and the uniform variance. Coordinate flipping negates exactly the characters containing that coordinate, so
\[
\operatorname{Var}f=\sum_{S\ne\varnothing}\widehat f(S)^2,\qquad
\mathbb E[((f(x)-f(x^{(i)}))/2)^2]=\sum_{S\ni i}\widehat f(S)^2.
\]
These formulas identify the mathematical inputs of the paper's Theorem 1.1 and the polynomial version in Lean. The current paper and Lean declaration mapping are recorded together. [Statement and Lean replay](../../math-research/references/aa-formal-replay.md)

On the Boolean input cube, set \(f(x)=2p((1+x)/2)-1\). This affine substitution preserves the degree upper bound, multiplies the variance by four, and gives exactly the forced-flip influence of the unrecentered \(p\). With \(\epsilon=\operatorname{Var}f>0\) the epsilon-parameterized version yields the variance form. Conversely \(s\mapsto s^{5/2}\) is increasing for \(s>0\), so the variance form implies the epsilon version for \(0<\epsilon\le\operatorname{Var}f\).

For \(p\in[0,1]\) one has \(\operatorname{Var}p\le \mathbb E p(1-\mathbb E p)\le1/4\). In Corollary 1.2, the explicit \(C=8\sqrt{15}/(125\pi^4)\) exceeds \(1/512\), using \(\sqrt{15}>15/4\) and \(\pi<22/7\). Thus \(Cd>\epsilon^{9/2}\) if \(d\ge1\) and \(0<\epsilon\le1/4\), which gives the exponent-seven comparison. The inequality on \(\pi\) follows from the positive integral \(\int_0^1x^4(1-x)^4/(1+x^2)\,dx=22/7-\pi\).

Run the finite rational replay from the skill directory:
~~~sh
python3 -B scripts/check_walsh_multilinear.py examples/walsh-multilinear-bridge.json
~~~
It uses an exact Hadamard transform, reconstructs the full table and cross-checks influences by direct flips. The example has degree two, variance \(1/8\), and influences \(1/8,1/16\). The mathematical equivalence above is an ordinary proof. The separate Lean exercise checks the exported theorem interfaces.
