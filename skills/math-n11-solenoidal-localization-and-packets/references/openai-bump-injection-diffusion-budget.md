# Bump injection and diffusion budget

Source 1. OpenAI, *Velocity-Field Detection of Computation in Forced Navier–Stokes Flows*, physical pp.5–10 and 16, SHA-256 `a69fca6b458f542aefe5d21cd36fef355f37d7b22dc517474304888b847f00bc`.

For a supplied compact smooth bump and each finite block, record `b_n`, its derivative bound, `D_n`, and duration `delta_n`. In the displayed construction, `b_n=10^-6(2R)^(-n)`, `D_n=2 C b_n^(-2)(1+nL)R^(3n)`, and `delta_n=[100(1+D_n)]^(-1)`. Check periodic support separation, the transported finite Hessian budget bounded by `D_n`, and `2 delta_n D_n<1/16`. `scripts/check_packet_budget_gate.py` performs exactly these rational checks for supplied finite parameters.

This is finite bump/diffusion bookkeeping only, with no computation or detection application.

## 固定来源

- 物理页 5, 6, 7, 8, 9, 10, 16。Finite bump injection bounds, block diffusion budget, and local-finite evaluation. SHA-256 `a69fca6b458f542aefe5d21cd36fef355f37d7b22dc517474304888b847f00bc`。[Velocity-Field Detection of Computation in Forced Navier–Stokes Flows](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Velocity-Field-Detection-of-Computation-in-Forced-Navier-Stokes-Flows-September-27-2026/manuscript.pdf)
