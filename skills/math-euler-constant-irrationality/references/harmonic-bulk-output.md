# Bulk four-term log-free harmonic output grids

For an integer \(t\), let

\[
V_t=e_{2t}-e_t-e_{2t+2}+e_{t+1}.
\]

Its coefficient sum is zero.  The exponent of every prime in
\((2t)(t+1)/(t(2t+2))\) is also zero, so every prime-log row cancels.  Exact
telescoping of harmonic numbers gives

\[
\sum_n (V_t)_nH_{n-1}=\frac{1}{2t(2t+1)}.
\]

`scripts/check_harmonic_bulk_output.py` exposes two finite, input-driven
constructions.  `bulk_lift` uses ordinary integer coefficients supported on
\([L,4L]\), for \(L\ge2\), and realizes each requested
\((B,A)\in\mathbb Z\times D^{-1}\mathbb Z\), where
\(D=\operatorname{lcm}(1,\ldots,4L-1)\).  Its CRT addresses use the four-term
packets plus a dyadic endpoint column.  `narrow_lift` uses only the packets
with \(t\in[L,T]\), \(T\le2L-1\), and realizes the exact endpoint-zero grid

\[
\operatorname{lcm}(2L,\ldots,2T+1)^{-1}\mathbb Z.
\]

`narrow_interval` chooses the lower or upper grid point that actually lies in
an exact rational interval, then reports the exact output-error interval.  In
every accepted mode the script recomputes the harmonic output, endpoint and
every prime-log row from the constructed integers.  The JSON output deliberately
records a coefficient digest and norms rather than treating a canned source
run as a construction.

```sh
python3 -B scripts/check_harmonic_bulk_output.py --input examples/harmonic-bulk-output-l16-unit.json
python3 -B scripts/check_harmonic_bulk_output.py --input examples/harmonic-bulk-output-narrow-interval.json
```

This is a finite arithmetic tool.  It does not prove irrationality of
Euler's constant: a candidate application still needs an independent inverse
moment/error analysis and a denominator-persistence argument.

## Source replay

The construction was distilled from the local Euler--Mascheroni project,
round 57.  Its original program was replayed byte-for-byte against its checked
JSON with CPython 3.13.18 and the standard library only.

| source file | SHA-256 |
| --- | --- |
| `rounds/057.md` | `bb01220a11ab62462cc5b424334825551548d57f1b40dd61474f958f0a790f2c` |
| `computation/formal/harmonic_bulk_output.py` | `ae52e0e7495ece263a53a51f85dca6c32a50931a82c0b7adfa8050a8b46446f8` |
| `computation/formal/harmonic_bulk_output.json` | `81b8b7d631fb044b6bc8648c8b335b33cea5c354cad9648f8eb0adbe74eefa95` |

```sh
python3 -B computation/formal/harmonic_bulk_output.py | cmp - computation/formal/harmonic_bulk_output.json
```
