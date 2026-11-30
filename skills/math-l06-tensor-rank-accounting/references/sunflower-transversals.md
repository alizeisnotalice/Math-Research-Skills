# Deterministic sunflower transversal reduction

Use this finite reduction for a distinct family of sets with integer labels and a positive width \(k\) bounding their sizes. Pad each smaller member with its own fresh labels. An element added in this way belongs to one set only, so every pairwise intersection is preserved. The arguments for padding and for passing from transversals to words appear on physical pages 1 and 5 (§2.1) of *An exponential bound for sunflowers*, SHA-256 `47b3518a852dfa303732ff3158124b4f8d700ac1d4ea983140ff86c649ee990c`. [Pinned paper](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf)

## Deterministic coloring

Color labels with \(k\) colors and retain sets that use every color. The paper's random coloring has retention expectation \(|\mathcal F|k!/k^k\). The script makes this choice deterministic. Given a partial coloring of a member with \(t\) assigned labels, its conditional retention probability is zero if any color was repeated and \((k-t)!/k^{k-t}\) otherwise. For an uncolored label, choose the color that maximizes the sum of these conditional probabilities over its incident sets. Unaffected sets have the same contribution for every trial color. The average over the \(k\) choices equals the current conditional expectation. The final retained count is therefore at least \(|\mathcal F|k!/k^k\). Multiplying by \(k^k\) gives integer scores and exact comparisons.

Read each retained set in color order. A group of distinct retained words is a sunflower exactly when every column is constant or pairwise distinct. A constant column contributes one label to the common core. If a label occurs in two rows it lies in their pairwise intersection, and has the same color in both rows. Hence the column must be constant in any sunflower. The pairwise-distinct columns contribute disjoint petals. The core and the row indices refer back to the original family because private padding disappears from all pairwise intersections.

## Run and interpret

From the skill directory:

~~~sh
python3 scripts/sunflower_transversals.py examples/sunflower-transversals.json
~~~

The example retains all four rows with expectation 2 and returns indices `[0, 1, 2]` with core `[0]`. Each retained row gives its original index and its padded word. The color table uses indices from \(0\) to \(k-1\). An omitted width defaults to the maximum set size with a minimum of 1.

With an explicit `petals` value \(r\ge 3\), the script checks up to \(\binom{m}{r}\) subfamilies of the \(m\) retained rows. A null witness concerns only those retained rows. The transfer preserves sunflower-freeness from the original family to the retained family and lifts each reported witness back. A bound for arbitrary word families still requires its own argument. The script uses only the set-to-word step and its exact finite witness relation. Price and shared-label arguments use the separate [spectral price reference](spectral-price-transfers.md).
