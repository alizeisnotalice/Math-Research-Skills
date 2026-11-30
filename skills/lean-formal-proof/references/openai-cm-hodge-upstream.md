# OpenAI CM Hodge Comparator replay

This is a source-locked replay guide for OpenAI Math commit
[`3344da59991ed94f9ba711217b29c1d760badfa6`](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6).
It applies only to the CM-abelian Hodge artifact, not to the mathematical
faithfulness of its definitions or to the general Hodge conjecture.

## Verified source surface

At that commit, [`history.md`](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/history.md#L36-L39)
records the October 29 adjustment of diverging namespaces in this Comparator
challenge and solution. The checked wiring is:

- `lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/main.json` pairs
  `ComparatorChallenges.HodgeConjectureCMAbelianVarieties.Challenge` with
  `ComparatorChallenges.HodgeConjectureCMAbelianVarieties.Solution`, compares
  `HodgeCM.hodge_conjecture_for_cm_abelian_varieties`, permits only `propext`,
  `Quot.sound`, and `Classical.choice`, and disables nanoda.
- `Challenge.lean` imports `...CM`, opens `namespace HodgeCM`, and leaves that
  theorem as `sorry`; `Solution.lean` opens the same namespace and forwards it
  to `OAI.AlgebraicGeometry.HodgeConjecture.MainSolution.hodge_conjecture_for_cm_abelian_varieties`.
- `CM.lean` defines the CM assumption in
  `OAI.AlgebraicGeometry.ComplexMultiplication.Definitions`.
  `lean/lakefile.lean` separately declares a `HodgeConjecture` library rooted
  at the preserved challenge subtree, then combines it with the normal
  Comparator modules. This is the source-level namespace repair; it is not a
  completed Comparator run.
- The source locks `leanprover/lean4:v4.34.1` in `lean/lean-toolchain` and
  pins Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612` in
  `lean/lake-manifest.json`.

The mathematical statement still needs its own semantic audit: its Lean
`HasComplexMultiplication`, `Hdg`, and `algebraicCycleClassSpan` definitions
must be compared with the claimed paper objects. A passing build or Comparator
job alone does not establish that correspondence.

## Reproduction layers

Run the following in an isolated checkout of the exact commit. Do not replace
the locked toolchain or manifest with a newer global Lean installation.

1. **Source lock.** Run `scripts/check_pinned_openai_cm.sh /path/to/openai-math`.
   This performs only Git object checks and confirms the toolchain, challenge,
   solution, JSON and library-root wiring.
2. **Environment and build.** Use the existing `lean-toolchain` and
   `lake-manifest.json` in the isolated checkout. Confirm
   `lake env lean --version` is v4.34.1, then build
   `ComparatorChallenges.HodgeConjectureCMAbelianVarieties.Solution`.
   Use the matching cache when available, and record the manifest dependency
   revisions and whether the build changed the manifest.
3. **Statement and axioms.** In a temporary audit file under that Lake project,
   import the solution and run:

   ```lean
   #check @HodgeCM.hodge_conjecture_for_cm_abelian_varieties
   #print axioms HodgeCM.hodge_conjecture_for_cm_abelian_varieties
   ```

   Execute it with `lake env lean /absolute/path/to/Audit.lean`. Compare the
   printed type to both the challenge and the paper; reject `sorryAx` or any
   undeclared nonstandard axiom from the claimed acceptance set.
4. **Comparator.** After actually installing the tools required by the
   [upstream Comparator README](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/README.md),
   run `lake env comparator ComparatorChallenges/HodgeConjectureCMAbelianVarieties/main.json`.
   Preserve its exit status and report; do not infer success from matching
   namespaces or matching source text.
5. **Kernel replay.** If the pinned toolchain exposes `leanchecker`, build the
   actual target first and run its available fresh check. Report this separately
   from the build, axiom report and Comparator result.

## What a local smoke test establishes

The bundled `examples/LeanProofSmoke.lean` exercises only the locally active
Lean version. It can validate that local executable and its reported axioms;
it is never evidence that the locked CM project built, that the Comparator
accepted it, or that the source theorem matches the paper.
