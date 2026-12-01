# Dai--Weiss three-buffer load gate

This is an executable *source-scope* gate for the three-buffer example in J. G. Dai and G. Weiss, “Stability and Instability of Fluid Models for Reentrant Lines,” *Mathematics of Operations Research* 21(1) (1996), 115--134, [DOI 10.1287/moor.21.1.115](https://doi.org/10.1287/moor.21.1.115). The checked local copy is the 20-page published article, SHA-256 `c6996d4db0bd840c13a0ee8b9d778d234291d311ffdf7b7f1bcabb84e2214706`.

## Exact model boundary

The model has one deterministic customer route through buffers `1 -> 2 -> 3`, not a station-expanded route. Buffers 1 and 3 are served by station 1; buffer 2 is served by station 2. Buffers are infinite and the theorem concerns work-conserving fluid models. With unit station capacity and an external arrival rate `lambda`, the offered loads are

\[
  \rho_1=\lambda(m_1+m_3),\qquad \rho_2=\lambda m_2.
\]

Thus the gate requires the strict, exact slacks

\[
1-\lambda(m_1+m_3)>0,\qquad 1-\lambda m_2>0.
\]

For the paper's arrival-rate-one normalization these reduce to `m1+m3 < 1` and `m2 < 1`. The script treats `lambda` as the corresponding rate scaling in unit-capacity time units; it uses `Fraction` arithmetic and never rounds a boundary case.

## What the gate permits

Theorem 3.1 (physical PDF pp. 6--8), via Lemmas 3.2 and 2.2, proves fluid stability for every work-conserving fluid solution under these conditions. The displayed source witness is

\[
\theta=\frac{m_1}{m_1+m_3},\quad
G_1=\theta Q_1^++(1-\theta)Q_3^+,\quad G_2=Q_2^+,
\quad G=\max(G_1,G_2).
\]

The checker reports that formula only after its finite input gate passes. It does **not** construct a fluid path, re-establish the source derivative inequalities, or identify a numerical drainage rate from the two load slacks.

Theorem 1.1 (physical PDF p. 5) is a separate forward transfer to positive Harris recurrence. Its relevant input conditions include IID primitive vectors across customers (while same-customer stage times may be dependent), finite means, unbounded and spread-out interarrivals, and a complete state containing residual arrival/service and discipline information. The JSON Booleans only record supplied claims about those conditions. A passed fluid gate plus true Booleans is not an independent proof that they hold in a new network.

## Rejection boundary

At either equality boundary, under an incorrect route/station map, or when a stated structural condition fails, the program returns `fluid_drainage_gate: not-certified`. That means only that this narrow theorem cannot be invoked. It does not assert fluid instability, stochastic transience, or failure of positive Harris recurrence.

Run it with, for example:

```sh
python3 -B scripts/certify_dai_weiss_three_buffer_load.py \
  --input examples/dai-weiss-three-buffer-load-positive.json
```
