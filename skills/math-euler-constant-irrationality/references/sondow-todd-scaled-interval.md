# Exact Todd-scaled Gregory intervals

`scripts/check_sondow_todd_scaled_interval.py` is a finite, exact-arithmetic
checker for the R77 construction.  For a required input

\[
 L,\qquad b=\left\lfloor\frac{3L^2}{20}\right\rfloor,
 \qquad T_L=\prod_{p\le L+1}p^{\lfloor L/(p-1)\rfloor},
\]

it rebuilds the log-free R74 telescope centred at `b+floor(L/2)`, the two
Gregory grids beginning at `b` and `b+1`, their rational interpolant `A_L`,
and strict rational positive bounds `l_L < gamma-A_L < u_L`.  The complete
prime-exponent table for `T_L` is emitted and checked against `L! | T_L`.
It then emits the closed rational target interval

\[
 J_L=[T_L(A_L+l_L),\,T_L(A_L+u_L)]
\]

and its exact integer occupancy.  The actual point `T_L gamma` is strictly
inside this closed interval.  No decimal or externally supplied error bound
is accepted.  The required `start` input prevents silently applying a
different translation.

Run the two adjacent fixtures with

```sh
python3 -B scripts/check_sondow_todd_scaled_interval.py \
  --input examples/sondow-todd-scaled-l193.json
python3 -B scripts/check_sondow_todd_scaled_interval.py \
  --input examples/sondow-todd-scaled-l321.json
```

The first reconstructs the R77 observation
`Z_193 - 2 Z_192 = -1`; the second reconstructs
`Z_321 - 2 Z_320 = 0`, with `Z_L=floor(T_L*A_L+1/2)`.  These nearest-integer
differences and the interval endpoints use only exact rational operations.

An empty finite `J_L` proves only that the denominator of `gamma`, if it is
rational, does **not** divide that particular `T_L`.  It is not a proof of
irrationality.  The R77 argument gives the logical equivalence

\[
 \gamma\notin\mathbb Q
 \quad\Longleftrightarrow\quad
 J_L\cap\mathbb Z=\varnothing\text{ for infinitely many }L,
\]

and, equivalently under its eventual shrinking estimate, infinitely many
nonzero adjacent `Z` differences.  A finite sample, whether zero or nonzero,
does not establish that infinitary condition.  The source's eventual
`T_L(gamma-A_L)<exp(-L/6)` theorem is recorded as a source assumption rather
than claimed for a supplied finite degree; the checker certifies only its
explicit finite rational enclosure.

## Source pin

Local unpublished Euler-gamma project, revision
`fcce422`.  Checked source files:

- `rounds/077.md`
- `proofs/sondow-todd-scaled.md`
- `computation/formal/sondow_todd_scaled.py`
- `computation/formal/sondow_todd_scaled.json`

Their SHA-256 hashes are recorded during the acceptance run, because this
tool independently reconstructs the finite arithmetic rather than importing
the source script:

- `rounds/077.md`: `207a898cf08896e6163b1a9aa28dc8a378ba2f8c3a3fec6acf2a256ee60294b0`
- `proofs/sondow-todd-scaled.md`: `40d6d92f41a4a32ee72a3445f02cb27255bb7a36aa3b17902854153d4045b97d`
- `computation/formal/sondow_todd_scaled.py`: `8c754d1226473c4d40051774df5a991894d15052c298a20bf8ab6a5fbc1ba4a5`
- `computation/formal/sondow_todd_scaled.json`: `85aa563ae3fa3707ddfd1cab350b540fd0266b66cc23c4056c98a97a25fe020f`
