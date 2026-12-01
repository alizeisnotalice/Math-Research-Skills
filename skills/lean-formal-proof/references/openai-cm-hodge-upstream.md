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


## Targeted local and upstream evidence

The pinned 4.34.1 environment confirmed the challenge and solution source declarations use the same binders and conclusion via their qualified names. The Solution delegates to MainSolution. The public workflow at the pinned source revision only locks pull requests, and no public target build receipt was found. [Pinned workflow](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/.github/workflows/lock-prs.yml)

The targeted cache request completed but returned no artifact for this target. A source-header walk reaches 33,170 local modules and the Mathlib umbrella import. In an isolated build with the fixed manifest, the last logged completed package task was number 1,760. The 480-second attempt then terminated. A target theorem import and its axiom report, a Comparator result and a fresh target kernel replay remain unverified.

On 2026-12-01 a bounded incremental run reused the isolated workspace
with the fixed v4.34.1 toolchain, exact manifest, and verified dependency
revisions. It ran the precise module facet with the local build cache
download disabled:

```sh
LEAN_NUM_THREADS=6 lake --no-cache --no-ansi build +ComparatorChallenges.HodgeConjectureCMAbelianVarieties.Solution:olean
```

The 390-second run ended with an interrupt. The workspace kept 2,879
Mathlib module files, up from 2,006, and two root-library modules.
The target Solution file had yet to be produced. The axiom, Comparator,
and target kernel reports remain pending. Resume the same module facet
from those artifacts to retain the completed work.

The later incremental replay retained 4,749 Mathlib and 586 project module files before the bounded run stopped. The fixed environment successfully imported `OAI.AlgebraicGeometry.ComplexMultiplication.Definitions` and printed the type of `HasComplexMultiplication`. The definition takes an integral smooth complex scheme and returns a proposition. Its reported transitive axioms were `propext`, `Classical.choice`, and `Quot.sound`. The actual Comparator Solution module and the kernel check of the target theorem are still pending.
