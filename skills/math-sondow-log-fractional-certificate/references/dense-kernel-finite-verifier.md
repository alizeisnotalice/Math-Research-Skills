# Finite dense Sondow-kernel verifier

The checker recomputes the prime-exponent vector of λ_j = log S_j from the
integer weights in Theorem 1 of [J. Sondow, *Criteria for Irrationality of
Euler's Constant*, arXiv:math/0209070v2](https://arxiv.org/abs/math/0209070v2),
published in *Proceedings of the American Mathematical Society* 131 (2003),
3335–3344:

\[
w_{j,k}=2d_{2j}\sum_{i=0}^{\min(k-1,j-k)}\binom ji^2(H_{j-i}-H_i),\qquad
\log S_j=\sum_{k=1}^{j}w_{j,k}\log(j+k).
\]

It factors every `j+k` with multiplicity and checks cancellation of every
prime exponent in a supplied integer combination.  The row is computed twice:
once after clearing harmonic denominators and once with exact rational
harmonic sums.  This is an implementation cross-check, not an independent
proof of Sondow's theorem.

For a range `j=start,...,end` with `start >= N`, the Abel gate is

\[
s_k=\sum_{j=start}^{k} v_jd_{2j}16^{N-j}.
\]

Nonnegative `s_k` with one strictly positive term is a sufficient sign
condition for the intended normalized kernel.  Failure of this test is
reported as *undecided by this sufficient condition*; it is not a proof that
the integral has a negative value.  For a nonzero supplied combination the
tool records the published-term triangle estimate
\( |R|<\sum_j|v_j|2^{-j}\).  A listed finite `q` passes the displayed
smallness gate exactly when `q * bound <= 1`.

Neither finite cancellation, a finite sign check, nor a passing `q` gate
proves a relation for infinitely many indices or the irrationality of
Euler's constant.

## 整系数与有限分母门槛

令 \(A=\sum_j v_jd_{2j}A_j\)、\(B=\sum_j v_jd_{2j}\binom{2j}{j}\)。
使用整数调和前缀计算 \(A\)，并输出 \(A,B\)。素数行相消后，
\(R=B\gamma-A\)。若 Abel 部分和同号且至少一项严格，则 \(R\ne0\)，
正负方向分别记录。若另有
\(q\sum_j |v_j|2^{-j}\le1\)，则 \(0<q|R|<1\) 与
\(\gamma=p/q\) 时 \(qR\) 为整数矛盾。仅在这三项同时通过时，分母排除标记才为真。

~~~sh
python3 -B scripts/sondow_dense_kernel.py examples/dense-nonzero-relation.json --require-exact-cancellation --require-nonzero-abel
~~~

这里从公开素数指数公式独立生成 \(N=30\) 的本原整数核向量。
31 列、30 个素数行的精确核维数为 1。这个向量的 \(\ell^1\) 长度有
1,257 位十进制数，故通过非零与定号的演示仍达不到短关系预算。
