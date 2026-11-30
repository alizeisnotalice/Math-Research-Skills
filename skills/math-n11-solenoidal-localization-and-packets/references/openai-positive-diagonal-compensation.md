# Positive diagonal compensation path

Source 1. OpenAI, *Prefix Instructions and Incompressible Flows*, physical pp.4–5, 14, and 28–29, SHA-256 `8cd581420ec9967ac33296ba4f91342cb275bd63db72d0db630139381d3aa59e`.

For a finite affine rectangle path with positive diagonal endpoint ratios and stated clearances, interpolate the translation/scaling schedule on padded slots. Apply the invariant-plane lift and record the compensating normal factor so that the advertised endpoint path and confinement hold.

For exact rational endpoint data, `../scripts/check_affine_instruction_gate.py sheet_normal <input.json>` verifies only the algebraic part of this interface: source and target families separately have positive gaps, every planar endpoint map matches, and the supplied normal factor is `(a*b)^(-1)`. Hence the associated three-dimensional diagonal determinant is exactly one. It does not construct the local curl field or certify the continuous path's collars.

This is finite geometric path bookkeeping; it does not detect computation or prove flow universality.

## 固定来源

- 物理页 4, 5, 14, 28, 29, 36, 37。Pressure cancellation, finite affine path, invariant-plane lift, and prefix-area compensation. SHA-256 `8cd581420ec9967ac33296ba4f91342cb275bd63db72d0db630139381d3aa59e`。[Prefix Instructions and Incompressible Flows](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prefix-Instructions-and-Incompressible-Flows-September-27-2026/manuscript.pdf)
