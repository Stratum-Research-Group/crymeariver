import Lean

open Lean Meta

/-- Check if `target` is `Expr.equal` to any subterm of `haystack`. -/
def hasSubtermEqual (haystack target : Expr) : Bool :=
  (haystack.find? (fun sub => Expr.equal sub target)).isSome

/-- Extract `[goal]` plus `lhs, rhs` if `goal` is `Eq` or `Iff`. -/
def goalTargets (goal : Expr) : List Expr :=
  if goal.isAppOfArity ``Eq 3 then
    [goal, goal.appFn!.appArg!, goal.appArg!]
  else if goal.isAppOfArity ``Iff 2 then
    [goal, goal.appFn!.appArg!, goal.appArg!]
  else
    [goal]

/-- Check a single theorem's elaborated `Expr` type by instantiating hypothesis
forall binders with fresh metavariables and testing `isDefEq`. -/
def checkTheorem (fileName : String) (name : Name) (type : Expr) : MetaM Bool := do
  forallTelescopeReducing type fun fvars goal => do
    let targets := goalTargets goal
    let mut flagged := false
    for fv in fvars do
      let hypType ← inferType fv
      let (_, _, hypConcl) ← forallMetaTelescopeReducing hypType
      for t in targets do
        let eq ← withNewMCtxDepth (isDefEq hypConcl t)
        if eq then
          flagged := true
    if flagged then
      IO.println s!"{fileName}:1: {name}: hypothesis restates the conclusion"
    return flagged

def main (args : List String) : IO UInt32 := do
  let mut totalExamined : Nat := 0
  let mut totalFlagged : Nat := 0
  for modStr in args do
    let modName := modStr.toName
    let env ← importModules #[{ module := modName }] {}
    let some modIdx := env.getModuleIdx? modName
      | IO.eprintln s!"Module not found: {modStr}"; return 1
    let mut examined : Nat := 0
    let mut flagged : Nat := 0
    let ctx : Core.Context := { fileName := modStr, fileMap := default }
    let state : Core.State := { env := env }
    let mut thms : Array (Name × Expr) := #[]
    for (name, cinfo) in env.constants.toList do
      if env.getModuleIdxFor? name == some modIdx then
        if let .thmInfo ti := cinfo then
          let s := name.toString
          if !(s.containsSubstr "._proof_") then
            thms := thms.push (name, ti.type)
    for (name, type) in thms do
      examined := examined + 1
      let (isFlagged, _) ← (checkTheorem modStr name type).run' |>.toIO ctx state
      if isFlagged then
        flagged := flagged + 1
    IO.println s!"{modStr}: examined={examined}, flagged={flagged}"
    totalExamined := totalExamined + examined
    totalFlagged := totalFlagged + flagged
  IO.println s!"LEAN-CONCLUSION-IN-HYPS: examined={totalExamined}, flagged={totalFlagged}"
  return if totalFlagged > 0 then 1 else 0
