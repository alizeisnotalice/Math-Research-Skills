import LeanTheoremAudit

namespace AuditBridge

theorem leftZero (n : Nat) : 0 + n = n := Nat.zero_add n

def expectedRightZero : Prop := ∀ n : Nat, n + 0 = n

theorem transportZero : (∀ n : Nat, 0 + n = n) ↔ expectedRightZero := by
  constructor
  · intro h n
    rw [Nat.add_comm]
    exact h n
  · intro h n
    rw [Nat.add_comm]
    exact h n

#audit_theorem AuditBridge.leftZero against AuditBridge.expectedRightZero
  via AuditBridge.transportZero allowing []

theorem flipEquality {α : Type u} (a b : α) (h : a = b) : b = a := h.symm

def expectedFlip.{v} : Prop := ∀ {α : Type v} (a b : α), b = a → a = b

theorem transportFlip.{w} :
    (∀ {α : Type w} (a b : α), a = b → b = a) ↔ expectedFlip.{w} := by
  constructor
  · intro h α a b hab
    exact h b a hab
  · intro h α a b hab
    exact h b a hab

#audit_theorem AuditBridge.flipEquality against AuditBridge.expectedFlip
  via AuditBridge.transportFlip allowing []

end AuditBridge
