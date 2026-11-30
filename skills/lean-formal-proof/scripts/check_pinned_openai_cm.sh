#!/bin/sh
# Verify source identity and the Comparator wiring without fetching or building.
set -eu
export GIT_NO_LAZY_FETCH=1

usage() {
  echo "usage: $0 /path/to/openai-math-checkout [commit]" >&2
  exit 64
}

[ "$#" -ge 1 ] && [ "$#" -le 2 ] || usage
repo=$1
commit=${2:-3344da59991ed94f9ba711217b29c1d760badfa6}

git -C "$repo" rev-parse --is-inside-work-tree >/dev/null
resolved=$(git -C "$repo" rev-parse "$commit^{commit}")
[ "$resolved" = "$commit" ] || {
  echo "expected exact commit $commit, got $resolved" >&2
  exit 1
}

for path in \
  lean/lean-toolchain \
  lean/lake-manifest.json \
  lean/lakefile.lean \
  lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/Challenge.lean \
  lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/Solution.lean \
  lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/main.json \
  lean/OAI/AlgebraicGeometry/HodgeConjecture/MainSolution.lean
do
  git -C "$repo" cat-file -e "$commit:$path"
done

toolchain=$(git -C "$repo" show "$commit:lean/lean-toolchain")
[ "$toolchain" = "leanprover/lean4:v4.34.1" ] || {
  echo "unexpected Lean toolchain: $toolchain" >&2
  exit 1
}

git -C "$repo" show "$commit:lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/main.json" \
  | python3 -c '
import json, sys
config = json.load(sys.stdin)
prefix = "ComparatorChallenges.HodgeConjectureCMAbelianVarieties."
expected = {
    "challenge_module": prefix + "Challenge",
    "solution_module": prefix + "Solution",
    "theorem_names": ["HodgeCM.hodge_conjecture_for_cm_abelian_varieties"],
    "definition_names": [],
    "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
    "enable_nanoda": False,
}
if config != expected or type(config["enable_nanoda"]) is not bool:
    sys.exit("unexpected CM Comparator configuration")
'
git -C "$repo" show "$commit:lean/lake-manifest.json" | python3 -c '
import json, sys
manifest = json.load(sys.stdin)
pins = [p.get("rev") for p in manifest["packages"] if p.get("name") == "mathlib"]
if pins != ["d13f23b723b8a846827a245b89c10fc7d3f11612"]:
    sys.exit("unexpected Mathlib revision")
'
git -C "$repo" show "$commit:lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/Challenge.lean" \
  | grep -F 'namespace HodgeCM' >/dev/null
git -C "$repo" show "$commit:lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/Solution.lean" \
  | grep -F 'namespace HodgeCM' >/dev/null
git -C "$repo" show "$commit:lean/lakefile.lean" \
  | grep -F 'lean_lib HodgeConjecture where' >/dev/null

printf '%s\n' "LOCK_OK commit=$commit toolchain=$toolchain theorem=HodgeCM.hodge_conjecture_for_cm_abelian_varieties"
