# Centered short products on signed interpolation grids

Use `scripts/check_sondow_centered_telescope.py` for the R74 centered
short-product construction.  Its input is a degree `L` from 14 through 512.
The program constructs an integer vector with total weight one, checks every
prime-log row exactly, replays the two signed Newton interpolation grids, and
returns a rational `A` with strict rational bounds for `0 < gamma - A`.

For degree `L`, set `C=floor(L/2)`, let `m` be the designated nearest integer
to `sqrt(C)`, and let `h=ceil(log2(m))`.  Start with weight one at `m^2`.
For `m <= k < 2m`, choose the designated nearest integer
`t_k` to `C/(k+1/2)` and add
\[
 (-2h+2\mathbf 1_{k<2^h})(\delta_{(k+1)t_k}-\delta_{kt_k}).
\]
The product rows telescope, so the total coefficient is one and each prime
logarithm coefficient is zero.  The selected parity grid makes all residual
cells have the same sign.  Summing their factorial bounds gives the emitted
strict interval.

The local source proof gives
\[
 0<\gamma-A_L=O\!\left(2^{-L}\frac{\log L}{L}\right).
\]
For `L=2^r-2`, it also proves
\(v_2(\operatorname{den} A_L)=L+1\) and
\(2^{L+1}(\gamma-A_L)=O(\log L/L)\).  The checker computes the **entire**
reduced denominator for its finite input and separates its two-primary and
odd parts.  It does not provide a uniform bound for the odd part, so its
finite certificates do not prove irrationality of \(\gamma\).

Run a positive fixture with

```sh
python3 -B scripts/check_sondow_centered_telescope.py \
  --input examples/sondow-centered-telescope-l30.json
```

The degree-three fixture is intentionally rejected.  A request that needs an
integer linear form must combine this certificate with an independently
proved treatment of the odd denominator.

## Source and verification scope

Local unpublished Euler-gamma project, fixed source revision
`b72e317924717a8fd77f4d576af06c30eb52ddf7`.

- `rounds/074.md`, SHA-256 `d06edf93069bf66d68cb926d1d8abfa9c12c963fe7f62adc8b12c47e85c7b46e`
- `proofs/sondow-centered-telescope.md`, SHA-256 `fdd0480d82c6e3925874ce94523de6fe02bd4869fab881c0e1d079069ab89fc0`
- `computation/formal/sondow_centered_telescope.py`, SHA-256 `84f825083680e5853bc40908a7109b4880d01a2f11e08c5586fe4b403aebbdef`
- `computation/formal/sondow_centered_telescope.json`, SHA-256 `a06c17d36a6077c4b58dcc02713e3f44771b766d67d87fdc112baef7e3e575ed`

The source uses CPython 3.13.18 and tests degrees 14, 30, 39, 62, 85, 126,
150, 254, and 510.  The published skill contains a separate finite replay,
not the source workspace or its numerical gamma enclosure.
