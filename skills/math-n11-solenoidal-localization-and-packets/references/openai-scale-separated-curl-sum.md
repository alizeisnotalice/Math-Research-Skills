# Scale-separated curl packet sum

Source 1. OpenAI, *Computation under Rapidly Vanishing Navier–Stokes Forcing*, physical pp.7–8 and 13–18, SHA-256 `931c07840228968ba5c7531964bb51266bdfc50915baa7f20b8ce15a57a6c551`.

For a supplied scale-separated list of compact curl packets with the stated amplitude, displacement, collar, and support bounds, determine the finitely many packets meeting a given compact time window. The finite arithmetic interface uses `s_n=C 2^((n+2)^2)`, `delta_n=2^(-s_n)`, `D_n=2^(s_n)`, and `b_n=delta_(n+1) M_(n+1)`: it checks the old-scale divisibility, `b_n<delta_n/8`, the resulting adjacent-strip gap, and the displayed derivative exponents for specified finite orders. `scripts/check_packet_budget_gate.py` performs that exponent ledger without expanding enormous rationals.

This is packet bookkeeping, not a computational-realization or Navier–Stokes claim.

## 固定来源

- 物理页 7, 8, 9, 13, 15, 18。Separated curl supports, local finiteness, and derivative-summability assembly. SHA-256 `931c07840228968ba5c7531964bb51266bdfc50915baa7f20b8ce15a57a6c551`。[Computation under Rapidly Vanishing Navier–Stokes Forcing](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Computation-under-Rapidly-Vanishing-Navier-Stokes-Forcing-September-27-2026/manuscript.pdf)
