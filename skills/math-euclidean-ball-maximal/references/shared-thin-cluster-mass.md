# Shared thin-cluster source mass

Round 321 of the local Euclidean-ball project has a bookkeeping issue that is
not the older fixed-source-budget condition: for each decomposition separately,
\(Q_j=\sum_iQ_{ji}\le P\), while different \(j\)'s may reuse the same part of
\(P\).  Thus neither \(\sum_jQ_j\le P\) nor \(S=\sum_jQ_j(\mathbb R^n)\le W\)
is an assumption.  The leading term must instead charge a common source
identity only once.

For a finite atomic audit, `check_shared_thin_cluster_mass.py` realizes the
source space as `source × [0,1]`.  Within one `family` (one \(j\)), clusters
are inserted consecutively in each source fibre; this validates the supplied
atomwise \(Q_j\le P\).  A `cluster` selection uses those intervals.  A
`diameter` selection uses whole fibres for its named sources, matching the
round's treatment of a diameter witness.  Across families the intervals are
allowed to overlap.  The reported union is their exact weighted interval
union, while the naive total retains multiplicity.  The per-source output
includes every selected fibre interval and its deterministic endpoints.

Run from this skill directory:

```sh
python3 -B scripts/check_shared_thin_cluster_mass.py --input examples/shared-thin-cluster-mass-accepted.json
python3 -B scripts/check_shared_thin_cluster_mass.py --input examples/shared-thin-cluster-mass-rejected-claim.json
python3 -B scripts/check_shared_thin_cluster_mass.py --input examples/shared-thin-cluster-mass-invalid-family-load.json
python3 -B scripts/check_shared_thin_cluster_mass.py --self-test
```

The second command is a valid ledger with a deliberately false claimed union;
it exits `1` and gives the exact value.  The third exceeds \(P\) inside one
family and exits `2` as invalid input.  In the accepted fixture, \(W=6\), the
two family masses are both `5`, hence \(S=10>W\), yet the selected fibre union
is exactly `3`, versus naive selected mass `5`.

## Required interpretation

This is only the finite, exact realization of the first paragraph of R321's
“shared sources and observation regions” construction.  Before using its
ledger in the R321 argument, independently supply the actual geometric facts:

- each selected thin-cluster line comes from a decomposition satisfying the
  common \(s\), thickness and center-graph-degeneracy qualifications;
- the selected diameter line comes from a Borel \(J\) in its witness ball,
  with \(\operatorname{diam}J\le l\) and the required strict mass inequality;
- the common exceptional observation set, effective threshold, and the later
  near/remote-line estimates are established.

The checker has no coordinates, balls, radii, or observations.  Therefore a
pass does not assert any of these qualifications, does not establish R321
equation (1), and must not be read as coverage of an arbitrary maximal-function
level set.  Its role is narrower: it makes repeated use of source mass across
different decompositions explicit without accidentally imposing a false global
budget.

## Input schema

All masses are exact rational strings such as `"3/5"`; JSON numbers are
rejected.  `sources` lists positive base masses.  Every family has nonempty
clusters; each cluster maps known source ids to nonnegative masses and has
positive total mass.  For every source and every family, the sum over that
family's clusters must be at most its base mass.  There is deliberately no
corresponding constraint after summing families.

Every item in `selected` has a unique id and is one of:

- `{"id": ..., "kind": "cluster", "family": ..., "cluster": ...}`;
- `{"id": ..., "kind": "diameter", "sources": [known source ids]}`.

An optional `claimed_selected_union_mass` is checked exactly.  A mismatch is a
rejected mathematical claim (exit `1`); malformed input or an intrafamily load
above \(P\) is invalid input (exit `2`).

## Source record

This card distills the bookkeeping construction in
`Math-Research-euclidean-20261011/euclidean-ball-maximal/rounds/321/report.md`,
read locally on 2026-12-02 at source commit
`b51554589ae6a6717b9576eb884659bcd7153312` (report SHA-256
`13bf51acff6688788df95081d4ecda46b169b229be57db9af0c98ccc38025740`).
It records that round's stated conditional construction; it is not an
independent proof audit of its analytic estimate.
