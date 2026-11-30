# Mori tail: finite witness and surface-class ledger

This is a finite, exact replay of the two terminal combinatorial counts in the
sources below.  It does **not** establish that a supplied birational sequence
has the source hypotheses, that a chosen finite witness set covers all flipped
surfaces, or that the displayed surface-class ranks came from geometry.

## Sources read from the local archive

- *Termination of generalized-canonical flips on compact Kähler fourfolds*,
  SHA-256 `6f647b4844ccefe7352ae5883e8a727c13bbd545b5df68a385852b669d55dadd`,
  physical pp. 19--21.  Lemma 7.2 (p. 20) fixes a finite witness set
  `F_{X_N}` and an integer `m`; the target discrepancies for each witness are
  strictly increasing elements of `(1,2] ∩ m^{-1} Z`, hence each witness is
  used at most `m` times.  On the later tail, p. 21 has the strict descent
  `c_2(X_i)>c_2(X_{i+1})` through nonnegative integers.
- *Termination of generalized log canonical flips on compact Kähler
  fourfolds*, SHA-256
  `e0e35c0328f2caef0bdbfcdc30347da8c78e209515ff5bd112114ceed51a9e97`,
  physical pp. 40--43.  Proposition 6.4 (pp. 40--41) makes the integer
  difficulty nonincreasing; Lemma 7.1 (p. 42) gives a strict drop from a
  positive exceptional surface using a value in `(1,2] ∩ N^{-1}Z`; the
  remaining tail has strict nonnegative `c_2` descent (p. 43).

The archive paths and the hashes were recomputed in Wave 22:

```text
02_Recent_Math_Papers/OpenAI/current/
  Termination-of-generalized-canonical-flips-on-compact-Kahler-fourfolds-October-6-2026/
    termination-generalized-terminal-flips-compact-kahler-fourfolds.pdf
  Termination-of-generalized-log-canonical-flips-on-compact-Kahler-fourfolds-October-7-2026/
    termination-generalized-lc-kahler-fourfolds.pdf
```

## Exact replay

`scripts/check_mori_termination_ledger.py` takes a positive integer
`denominator=m` and chronological events.  A `witness` row supplies one named
place and its target discrepancy.  The checker requires each named sequence to
strictly increase inside `(1,2]∩m^{-1}Z`, so the source counting mechanism
gives at most `m * number_of_witnesses` witness rows.  After the witness
phase, a `cycle` row supplies exact integers `c2_before > c2_after >= 0`.
Continuity of the chain is checked, and it has at most its initial `c2` many
rows.

The four attestations are deliberately external.  In particular,
`source_hypotheses_for_witness_coverage` is where one records the actual
fourfold, small diagrams, finite source witness set, rational-boundary/nef
data, and the source argument that every relevant surface has a witness.
This checker cannot prove that assertion or the source termination theorem.

```bash
python3 scripts/check_mori_termination_ledger.py examples/mori-termination-ledger-positive.json
python3 scripts/check_mori_termination_ledger.py examples/mori-termination-ledger-rejected.json
```

The first command reports two witness sequences, a witness bound of `8`, and
the exact tail `3,2,1,0`; the second exits nonzero because `E_1` fails strict
increase.
