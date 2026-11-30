import LeanTheoremAudit

namespace AuditExample

theorem reverseReverse {α : Type u} (xs : List α) : xs.reverse.reverse = xs :=
  List.reverse_reverse xs

def expectedReverseReverse.{v} : Prop :=
  ∀ {α : Type v} (xs : List α), (xs.reverse).reverse = xs

#audit_theorem AuditExample.reverseReverse against AuditExample.expectedReverseReverse allowing [propext]

theorem naturalReflexivity (n : Nat) : n = n := rfl

def expectedNaturalReflexivity : Prop := ∀ n : Nat, n = n

#audit_theorem AuditExample.naturalReflexivity against AuditExample.expectedNaturalReflexivity allowing []

theorem excludedMiddle (p : Prop) : p ∨ ¬p :=
  Classical.em p

def expectedExcludedMiddle : Prop := ∀ p : Prop, p ∨ ¬p

#audit_theorem AuditExample.excludedMiddle against AuditExample.expectedExcludedMiddle

end AuditExample
