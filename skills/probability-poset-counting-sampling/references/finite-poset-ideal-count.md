# Exact finite prerequisite-poset count

`count_finite_poset_linear_extensions.py` takes an arbitrary finite labeled prerequisite relation. An input edge `[u, v]` means the strict order relation `u < v`: in every admitted total order, `u` occurs before `v`. The list may contain covers, transitive comparisons, or both. It must be acyclic; a cycle is rejected rather than being reported as a zero count.

For a finite partial order `P`, an order ideal `I` is a subset closed downward under the supplied relation. Starting with `I=empty`, append any element `x` whose predecessors already lie in `I`. If `E(I)` denotes the number of completions, then

$$
E(P)=E(\varnothing),\qquad
E(I)=\sum_{x\notin I:\operatorname{pred}(x)\subseteq I}E(I\cup\{x\}),\qquad E(P)=1.
$$

Every linear extension has one unique next element, so the summands are disjoint and exhaustive. The same recurrence appears, in reverse (remove a maximal element), in Marcel Wild's ideal-lattice dynamic program for a fixed poset (arXiv:1704.07708v1, PDF pp. 3--4). The local preprint is checked at SHA-256 `f27046bc87b133fdea1e08bc1cc6af27d6f1bbaa01c31c5178f004577c81d045`; its paper-specific wildcard rows are not implemented here.

The implementation uses bit masks for ideals, memoizes only reached ideals, and deliberately bounds input size at 24 elements. It has at most `2^n` states and scans `n` candidates at each state, hence `O(n 2^n)` elementary availability checks and exponential memory in the worst case. It is a generic exact counter for the supplied finite instance, not a polynomial-time algorithm and not a sampler.

The checked positive instance is [finite-poset-positive.json](../examples/finite-poset-positive.json): two incomparable choices before and after a forced middle element give exactly four extensions. [finite-poset-cycle-rejected.json](../examples/finite-poset-cycle-rejected.json) is deliberately not a poset and must be rejected.

The two-row formula tool remains separate: it checks the Jaldevik--Snellman theorem formula against its own restricted ideal DP. This generic counter is not used as that formula's purported proof.
