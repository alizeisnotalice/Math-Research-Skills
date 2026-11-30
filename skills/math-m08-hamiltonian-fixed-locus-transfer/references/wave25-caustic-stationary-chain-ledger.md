# Fixed-endpoint stationary twist-chain ledger

Source: OpenAI, *Continuous Phase Foliations Create Analytic Caustic Collars*, SHA-256 `357beeb0c0854e2643802e176bcd394c7875954f1f954f2c0d96a351ec0b31a6`, physical pp. 8–9, Lemma 2.3. Pinned snapshot: https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6

For a generating function `S`, retain only the finite algebraic part of the source's argument.  Given a chain with
\[
0<\theta_{j+1}-\theta_j<\kappa,\qquad
\theta_q=\theta_0+2\pi\ell,
\]
and interior stationarity
\[
S_2(\theta_{j-1},\theta_j)+S_1(\theta_j,\theta_{j+1})=0
\quad(1\le j<q),
\]
define
\[
p_j=-S_1(\theta_j,\theta_{j+1})\ (j<q),\qquad
p_q=S_2(\theta_{q-1},\theta_q).
\]
The identities give every finite pass-map transition \(\widetilde T(\theta_j,p_j)=(\theta_{j+1},p_{j+1})\).  Under the source's separately proved hypothesis that the initial state lies on its individually invariant unique rational graph, the endpoint angle forces \(p_q=p_0\).  Along a `C1` family with fixed `(q, ell)`, this equality and interior stationarity cancel the derivative of the finite action.

Run `scripts/check_stationary_twist_chain.py --case positive` for exact rational arithmetic after rescaling angles by `2*pi`.  The checker verifies the small-step, endpoint, stationarity, pass-map, and supplied endpoint-closure ledger.  It rejects an endpoint-sized step, a failed interior derivative equation, and an unclosed endpoint momentum.

## Scope boundary

The checker does **not** infer that a finite ledger lies on an invariant graph, that the graph is unique, or that a caustic is analytic.  Those are global hypotheses/proofs from the source.  It also does not infer a rational-rotation theorem from a closed finite chain.

## Independent comparison

- The same source's pp. 6–8 separation argument is a continuous argument-lift and recurrence mechanism.  It is needed to supply the graph and rational-rotation inputs, but is not replaced by this finite ledger.
- *Positive Metric Entropy for the Standard Map at Large Parameters*, SHA-256 `35559ad…e2ac`, physical pp. 27–28, uses maximally expanded directions and source-specific transfer scales.  Its four-point inequality is retained separately and is not claimed for arbitrary finite twist chains.
- *Weak mixing of triangular billiards with an irrational angle*, SHA-256 `2d03664…492`, physical pp. 5, 7–12, uses regular-double flow, angular tails, and an `L2` limit.  It provides no finite exact pass-map certificate adopted here.
