---
name: math-binary-matroid-certificates
description: Certify labelled self-duality and convert a supplied mixed packing and covering partition of two finite binary matroids into an independent cover. Use exact GF(2) rank for restriction, contraction and the resulting cover.
---

# Finite binary matroid certificates

Use the mixed-partition conversion when both matroids have binary column representations on the **same labelled ground set**. For each matroid the tool certifies that its representation row space is self-dual. It takes the packing side, two disjoint spanning subsets in its restrictions, and two sets that are independent in the contractions and cover the complementary side.

Run from the skill directory.

```sh
python3 -B scripts/check_self_dual_mixed_cover.py examples/two-pairings-mixed-cover.json
```

The output lists the independent sets along with each restriction and contraction rank. An invalid witness exits 2. Ground labels are zero-based column indices. The same column order is required in both matrices.

Read [the rank identities, input contract and source](references/finite-mixed-packing-covering.md) to use the transformation in a proof. For infinite-matroid hypotheses and the ordinal descent, use [the source scope](../math-discrete-proof-transfer/references/wave4-combinatorics2-infinite-matroid-duality.md).
