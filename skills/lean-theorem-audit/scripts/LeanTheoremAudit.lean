import Lean

open Lean Elab Command Meta

syntax (name := auditTheorem) "#audit_theorem " ident " against " ident
  (" allowing " "[" ident,* "]")? : command

private def findDeclaration (identifier : TSyntax `ident) : CommandElabM ConstantInfo := do
  let name := identifier.getId.eraseMacroScopes
  match (← getEnv).find? name with
  | some info => pure info
  | none => throwErrorAt identifier "declaration not found: {name}; use its full name"

@[command_elab auditTheorem]
private def elabAuditTheorem : CommandElab := fun syntaxNode => do
  let `(#audit_theorem $target:ident against $expected:ident
      $[allowing [$allowed:ident,*]]?) := syntaxNode
    | throwUnsupportedSyntax

  let .thmInfo theoremInfo ← findDeclaration target
    | throwErrorAt target "target must be a theorem declaration"
  let .defnInfo expectedInfo ← findDeclaration expected
    | throwErrorAt expected "expected declaration must be a definition of a fully quantified Prop"
  if theoremInfo.levelParams.length != expectedInfo.levelParams.length then
    throwErrorAt expected "universe parameter count differs from {theoremInfo.name}"

  liftTermElabM do
    unless ← withTransparency .default (isDefEq expectedInfo.type (mkSort .zero)) do
      throwErrorAt expected "expected declaration must have type Prop"
    let levels := theoremInfo.levelParams.map Level.param
    let expectedType := expectedInfo.value.instantiateLevelParams expectedInfo.levelParams levels
    unless ← withTransparency .default (isDefEq theoremInfo.type expectedType) do
      throwErrorAt target m!"statement mismatch for {theoremInfo.name}\nactual: {theoremInfo.type}\nexpected: {expectedType}"

  let permitted ← match allowed with
    | none => pure #[`propext, `Classical.choice, `Quot.sound]
    | some names => names.getElems.mapM fun identifier => do
      let .axiomInfo info ← findDeclaration identifier
        | throwErrorAt identifier "allowlist entry must name an axiom"
      if info.name == `sorryAx then
        throwErrorAt identifier "sorryAx cannot be allowed"
      pure info.name
  let axioms ← collectAxioms theoremInfo.name
  let unexpected := axioms.filter fun name => name == `sorryAx || !permitted.contains name
  unless unexpected.isEmpty do
    throwErrorAt target "unapproved transitive axioms for {theoremInfo.name}: {unexpected}"
  logInfoAt target m!"audited {theoremInfo.name}; transitive axioms: {axioms}"
