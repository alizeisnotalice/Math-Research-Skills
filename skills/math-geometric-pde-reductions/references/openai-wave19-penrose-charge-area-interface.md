# Exact charged Penrose area-power interface (Wave 19)

## Sources inspected locally

| SHA-256 prefix | fixed PDF | checked statements |
| --- | --- | --- |
| `84ca5bc0` | [固定原稿](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-spacetime-Penrose-inequality-with-charge-and-original-data-rigidity-October-5-2026/paper.pdf) | Definition 2.2 and Theorem 2.3, physical pp. 5–6: full enclosing cuts, `r_A=sqrt(a_g(S)/(4π))`, `Q=sqrt(Q_E^2+Q_B^2)`, and the split conclusion `m>=Q` with `m >= (r_A+Q^2/r_A)/2` only when `r_A>Q`. |
| `3e5e445d` | [固定原稿](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Charged-Reduction-of-the-Spacetime-Penrose-Inequality-in-Spatial-Dimensions-at-Least-Four-October-5-2026/paper.pdf) | Definitions 2.1–2.3 and Theorem 2.5, physical pp. 4–7: in `n>=4`, `X_A=r_A^(n-2)`, conserved full-cut flux `ωQ`, and exactly the same branch split with `X_A`. |

The two papers use different field classes: the three-dimensional result allows electric and magnetic charge and uses `Q=sqrt(Q_E^2+Q_B^2)`; the high-dimensional result is explicitly *purely electric* with its stated normalization.  Do not identify their geometric hypotheses or equality/rigidity classes.

## Distilled, finite interface

For a theorem-qualified datum, pass only nonnegative rational `m`, `q=|Q|`, and positive area-power `x` to `check_wave19_penrose_charge_area_gate.py`:

* dimension 3: `x=r_A`;
* high-dimensional, purely-electric setting: `x=X_A=r_A^(n-2)`.

The gate verifies exactly:

* `0 < x <= q`: the supplied certificate is the mass-charge bound `m>=q`;
* `x>q`: the supplied certificate is `2*m*x >= x^2+q^2`, i.e. `m >= (x+q^2/x)/2`.

It uses `Fraction`, including the threshold comparison, and a SymPy symbolic check of the outer equality/root identity. It is not a proof of the cited theorems and cannot infer a full-cut infimum, area, flux, dominant energy condition, trapping sign, ADM quantities, dimension, or equality rigidity from finite input.

## Reproduction

```sh
python3 -B scripts/check_wave19_penrose_charge_area_gate.py --self-test
python3 -B scripts/check_wave19_penrose_charge_area_gate.py examples/wave19-penrose-charge-area-outer-valid.json
python3 -B scripts/check_wave19_penrose_charge_area_gate.py examples/wave19-penrose-charge-threshold-valid.json
python3 -B scripts/check_wave19_penrose_charge_area_gate.py examples/wave19-penrose-charge-area-outer-rejected.json
```
