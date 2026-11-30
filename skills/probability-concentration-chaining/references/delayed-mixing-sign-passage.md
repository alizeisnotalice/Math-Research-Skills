# Delayed-mixing sign passage

## Source and scope

OpenAI, *Stretched-exponential barriers for typical SK initial states* (2026), Section 8.1, especially (8.1)--(8.3), PDF p. 44, pinned manuscript SHA-256 `7bc4d5a64b6465feb0a32de1a322204f0c8f1a1def6e5e4830ba71608b5ebfda`, [official PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Stretched-exponential-barriers-for-typical-SK-initial-states-September-24-2026/paper.pdf).

This is a conditional finite-time reduction.  It can turn a total-variation mixing event and a separately established reference-selection event into a lower bound for crossing an opposite-sign half-space.  It does not prove mixing, establish reference selection, or provide a barrier estimate.

## Interface

Condition on a frozen environment `J`.  Let `(x_k)_{k>=0}` be a stationary discrete-time path with invariant law `pi_J`, and let an independent rate-`n` Poisson clock `N` realize the continuous-time state `x_{N(t)}`.  A bank and a reference `v` are selected using only `J`, `x_0`, and bank randomness that is independent of all future path updates.  Its orientation is fixed once selected.  Write `S` for successful selection and

\[
 A=S\cap\{\text{there is }0\le k\le m\text{ with }h(v,x_k)\le0\}.
\]

The following conditions are all required.

1. On an event `M`, the conditional law at time `t` satisfies
   \(\lVert P^J_t(x_0,\cdot)-\pi_J\rVert_{TV}\le1/4\).
2. For every fixed oriented reference `v`, the stationary target has the opposite-sign mass
   \(\pi_J\{z:h(v,z)\le0\}\ge1/2\).  In the SK application this follows from spin-flip symmetry.
3. A valid external estimate gives \(\Pr\{N(t)>m\}\le\delta\).

Then

\[
 \Pr(A)\ge \frac14\Pr(M\cap S)-\delta.
\]

The finite helper `scripts/stationary_sign_passage.py` checks the rational arithmetic after the two probabilistic bounds have been independently supplied.  It does not inspect a Markov kernel, establish stationarity, prove the total-variation estimate, or validate the measurability/independence condition.

## Derivation

After conditioning on `J`, `x_0`, and a successful reference selection, the reference is fixed while future updates retain their conditional law.  On `M`, total variation gives probability at least \(1/2-1/4=1/4\) for the opposite-sign half-space at time `t`.  If `N(t)<=m`, that state is one of the discrete path points counted by `A`.  Integrating on `M cap S` and subtracting the clock-overrun event yields the displayed inequality.

## Boundary

Selection after observing future updates invalidates the reduction.  A total-variation estimate outside `M`, a one-sided stationary mass statement for only a random reference without the stated conditioning, or an uncontrolled clock tail is insufficient.  The result is a crossing lower bound for the declared path and observable only.  It is not a spectral-gap bound, a generic conductance theorem, or a proof that SK barriers exist.
