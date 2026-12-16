import Erdos260
open Lean Elab Command

/-- transitive constant closure of a declaration -/
partial def depClosure (env : Environment) (root : Name) : NameSet := Id.run do
  let mut seen : NameSet := {}
  let mut todo := [root]
  while !todo.isEmpty do
    let n := todo.head!; todo := todo.tail!
    if seen.contains n then continue
    seen := seen.insert n
    if let some ci := env.find? n then
      for c in ci.type.getUsedConstants do todo := c :: todo
      let vals : List Expr := match ci with
        | .thmInfo v => [v.value]
        | .defnInfo v => [v.value]
        | .opaqueInfo v => [v.value]
        | _ => []
      for v in vals do
        for c in v.getUsedConstants do todo := c :: todo
  return seen

elab "#depcheck " root:ident : command => do
  let env ← getEnv
  let cl := depClosure env root.getId
  let targets := [``Erdos260.thm_main_density, ``Erdos260.cor_erdos260, ``Erdos260.erdos_260]
  for t in targets do
    logInfo m!"{root.getId} uses {t}: {cl.contains t}"
  -- count constants from the dyadic Interior/Exterior/Completion modules
  let mods := [`Erdos260.Interior, `Erdos260.Exterior, `Erdos260.Completion]
  for m in mods do
    match env.getModuleIdx? m with
    | none => logInfo m!"module {m} not found"
    | some idx =>
      let cnt := cl.toList.filter (fun n => env.getModuleIdxFor? n == some idx) |>.length
      logInfo m!"{root.getId}: constants from {m}: {cnt}"

#depcheck Erdos260.PolynomialWindow.irrational_of_enumerationRatioUnbounded
#depcheck Erdos260.PolynomialWindow.thm_main
#depcheck Erdos260.erdos_260
