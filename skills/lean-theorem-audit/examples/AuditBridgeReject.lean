import LeanTheoremAudit

namespace AuditBridgeReject

theorem leftZero (n : Nat) : 0 + n = n := Nat.zero_add n

def expectedRightZero : Prop := ∀ n : Nat, n + 0 = n

theorem backwards : expectedRightZero ↔ (∀ n : Nat, 0 + n = n) := by
  constructor
  · intro h n
    rw [Nat.add_comm]
    exact h n
  · intro h n
    rw [Nat.add_comm]
    exact h n

axiom additional : (∀ n : Nat, 0 + n = n) ↔ expectedRightZero

theorem usesAdditional : (∀ n : Nat, 0 + n = n) ↔ expectedRightZero := additional

theorem incomplete : (∀ n : Nat, 0 + n = n) ↔ expectedRightZero := by sorry

theorem usesIncomplete : (∀ n : Nat, 0 + n = n) ↔ expectedRightZero := incomplete

#audit_theorem AuditBridgeReject.leftZero against AuditBridgeReject.expectedRightZero allowing []
#audit_theorem AuditBridgeReject.leftZero against AuditBridgeReject.expectedRightZero
  via AuditBridgeReject.backwards allowing []
#audit_theorem AuditBridgeReject.leftZero against AuditBridgeReject.expectedRightZero
  via AuditBridgeReject.usesAdditional allowing []
#audit_theorem AuditBridgeReject.leftZero against AuditBridgeReject.expectedRightZero
  via AuditBridgeReject.usesIncomplete
#audit_theorem AuditBridgeReject.leftZero against AuditBridgeReject.expectedRightZero
  via AuditBridgeReject.additional allowing [AuditBridgeReject.additional]

end AuditBridgeReject
