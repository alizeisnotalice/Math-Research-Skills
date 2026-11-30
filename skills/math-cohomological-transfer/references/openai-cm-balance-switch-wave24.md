# Finite CM sign and determinant balance gates

The two finite gates in `scripts/check_cm_balance_switch.py` preserve the
arithmetic preconditions used by two reductions in the current OpenAI CM
papers.

For a Galois CM field \(E\), the four-factor gate receives a finite list of
embeddings, their complex-conjugation involution, and four odd sign functions.
It checks

\[
 v_1+v_2=v_3+v_4
\]

at every listed scalar conjugate. The 2026 CM paper uses this equality to
identify a \((2,2)\) four-factor line. The equality is only the finite sign
gate. The surface period, theta construction, rational Hodge maps, and the
cycle realizing that line require the paper's additional construction.

The determinant gate implements the simultaneous condition

\[
 \sum_j \epsilon_\gamma(W_j)+\sum_a\epsilon_\gamma(\ell_a)=0
\]

for every supplied scalar conjugate \(\gamma\). Its integer vectors are
caller-supplied imbalances, so it does not decide whether spaces are
admissible, whether pair tensors exist, whether the derived Hodge-group image
is the prescribed classical group, or whether a CM line is supplied.

## Sources and scope

- OpenAI, *The Rational Hodge Conjecture for CM Abelian Varieties*, SHA-256
  `6e3e66a407773ad5091d4cb48d9b4dc55a69c58fb0948a88daf19f3bb21bf27b`,
  physical PDF pp. 3 and 8, Theorem 2.5 and equation (2.5). The theorem uses
  odd functions and the four-factor equality.
- OpenAI, *Weil Classes and Hodge Classes on Abelian Powers*, SHA-256
  `c035db86eb70657344f5b43f1a1b9a39952b946a9dca4cde21cf047300dfdbde`,
  physical PDF pp. 9--10, Theorem 2.5 and equation (2.3). It requires the
  balance at every scalar conjugate in addition to its listed geometric and
  representation-theoretic hypotheses.

Both sources remain current OpenAI preprints. The local replay certifies the
displayed finite combinatorial hypotheses and does not assert a Hodge
conjecture, a CM period construction, an algebraic correspondence, or a
stable chromatic conclusion.
