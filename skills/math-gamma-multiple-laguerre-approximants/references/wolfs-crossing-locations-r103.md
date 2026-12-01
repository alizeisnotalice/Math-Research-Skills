# Finite unscaled Wolfs--Van Assche crossings (R103 audit)

## Source

- Local project record: `T2/euler-gamma-irrationality/rounds/103.md`, SHA-256
  `2a0fd7b654a052460d43bb705c94026ffe18754e84e1741affd8e824d0123de5`.
- Local replay program: `computation/formal/wolfs_crossing_locations.py`, SHA-256
  `7513f489a17cb6a92e9d05f555f2de1d33274ff5d8c9bb99b2b84ad94474af53`.

## What is retained

For a fixed integer `n`, form the direct finite x=1 pair
`F1_n(1), F2_n(1)` and the genuine, **unscaled** remainder

`g_n = F1_n(1) - gamma F2_n(1)`.

If independent rational enclosure of gamma certifies opposite signs for
`g_n` and `g_(n+1)`, their linear interpolation has one zero in `(n,n+1)`.
The script exposes the exact rational enclosure of its offset from `n`; it
never multiplies a remainder by `n!`, and never switches to a reduced integer
form.  The `(25,26)` fixture independently reproduces the source record's
coarse nearest-integer distance bracket
`0.003112381 < distance < 0.003112382`.

Run either `python -B scripts/check_wolfs_crossing_locations.py` for the
self-test or pass a fixture with
`--input examples/wolfs-crossing-25-26.json`.  Invalid input, an ambiguous
sign, or a same-sign edge is a normal command-line rejection: it writes a
one-line JSON object with `status: "rejected"` to stderr and exits with code
2.  The underlying `certificate` function continues to raise `ValueError` so
library callers can distinguish a rejected mathematical precondition.

## Scope boundary

This is a finite certificate at a supplied edge.  R103 also records an
asymptotic crossing-count statement and a larger finite scan; neither follows
from this tool and neither is exported as a theorem here.  In particular,
opposite signs or a finite closest crossing provide no irrationality proof for
Euler's constant.  The gamma enclosure is supplied by the one-way shared
exact Euler--Maclaurin helper in `math-l03-rational-and-interval-certificates`;
this skill has no dependency on the Euler-constant skill.
