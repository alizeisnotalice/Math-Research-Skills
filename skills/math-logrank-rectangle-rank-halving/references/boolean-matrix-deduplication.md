# Boolean-matrix duplicate-type quotient

## Source and adopted component

This is the finite reduction in the proof of Proposition A.3 of Cogentic,
*Breaking the Square-Root Barrier for the Log-Rank Conjecture*, physical PDF
p. 35 (with the proposition continuing on p. 36). The local original is
`05_logrank_conjecture.pdf`, 37 physical pages, SHA-256
`9c941a918c5e5cea1624adee676c010efb85b60b3cd77455640cd578f54f6bc9`.
The public paper at Google Research's fixed commit
`3f540f420bfae7e6ce48365a68d0ae003feb2f87` is the fixed release locator.
On 2026-11-30, the current `master` PDF was retrieved into this wave's private
worker cache and independently rehashed to the same SHA-256 and 37-page count,
so the archived original remains current for this component.

For a finite Boolean matrix of real rank \(k\), merge equal rows and merge
equal columns. The quotient preserves real rank. Choosing \(k\) linearly
independent columns makes every retained Boolean row have a distinct binary
restriction to those columns, so there are at most \(2^k\) row types;
symmetrically there are at most \(2^k\) column types. The source additionally
uses local quotient maps to preserve \(\chi(M)\) and deterministic protocol
complexity, solely in order to make the maximum \(L^*(k)\) finite.

## Exact finite certificate

Run the checker on a supplied Boolean matrix:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_boolean_matrix_deduplication.py examples/duplicate-row-column.json
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_boolean_matrix_deduplication.py examples/not-boolean-matrix.json
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_boolean_matrix_deduplication.py --self-test
```

The first call emits the first-occurrence representatives, class maps,
quotient, rationally computed ranks, and a greedy independent row/column
basis that distinguishes each retained type. The second must fail with exit
code 2. The self-test exactly enumerates 656 Boolean matrices in shapes
\(2\times2\), \(2\times3\), \(3\times2\), and \(3\times3\).

The checker does **not** calculate \(D^{cc}\), \(\chi(M)\), a protocol tree,
or any monochromatic rectangle. Its rank equality is an exact finite check,
not an independent proof that quotienting preserves the source's communication
measures. Consequently it can justify a finite cardinality reduction before
feeding a supplied quotient matrix to the existing rank-halving or
protocol-tree checkers, but cannot establish the uniform rectangle hypothesis
or the paper's global theorem.

[Fixed public paper](https://github.com/google-research/google-research/blob/3f540f420bfae7e6ce48365a68d0ae003feb2f87/cogentic_research_papers/logrank_conjecture/paper.pdf).
