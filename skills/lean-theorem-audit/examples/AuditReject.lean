import LeanTheoremAudit

namespace AuditExample

axiom extra : True

theorem throughAxiom : True := extra

theorem unfinished : True := by sorry

theorem throughSorry : True := unfinished

theorem trueProof : True := True.intro

def expectTrue : Prop := True
def expectFalse : Prop := False

#audit_theorem AuditExample.trueProof against AuditExample.expectFalse
#audit_theorem AuditExample.throughAxiom against AuditExample.expectTrue
#audit_theorem AuditExample.throughSorry against AuditExample.expectTrue
#audit_theorem AuditExample.absent against AuditExample.expectTrue
#audit_theorem AuditExample.trueProof against AuditExample.expectTrue allowing [sorryAx]

end AuditExample
