import Std

/- An independent diagnostic only. No project module or precomputed table.
   Vertex (row, col) gets index row*n + col, and each edge is the
   two-bit integer marking its endpoints. Horizontals come first. -/
namespace Small

def edgeMasks (n : Nat) : List Nat :=
  ((List.range 3).flatMap fun r =>
    (List.range (n-1)).map fun c => 2^(r*n+c) + 2^(r*n+c+1)) ++
  ((List.range (2*n)).map fun x => 2^x + 2^(x+n))

def matchings (es : List Nat) : List (List Nat) :=
  es.foldr (fun e l =>
    l ++ ((l.filter (fun f => f.all fun x => x &&& e == 0)).map fun f => e::f)) [[]]

abbrev Vec := Array Int
abbrev Echelon := Array (Nat × Vec)

def newPivot (old : Echelon) (v : Vec) : Except String Echelon := do
  let mut w := v
  for (i,u) in old do
    let z := w[i]!
    if z != 0 then
      for j in [:w.size] do
        w := w.set! j (w[j]! - z*u[j]!)
  let mut nonzero := false
  for j in [:w.size] do
    if w[j]! == 1 then return old.push (j,w)
    if w[j]! == -1 then return old.push (j,w.map (fun t => -t))
    if w[j]! != 0 then nonzero := true
  if nonzero then throw "nonzero column has no unit pivot"
  return old

def rank (source target : List (List Nat)) : Except String Nat := do
  let mut index : Std.HashMap (List Nat) Nat := {}
  for (f,i) in target.zipIdx do
    if index.contains f then throw "duplicate face"
    index := index.insert f i
  let mut pivots := #[]
  for f in source do
    let mut v := Array.replicate target.length (0 : Int)
    for i in [:f.length] do
      let some j := index[f.eraseIdx i]? | throw "missing face"
      v := v.set! j (v[j]! + (-1 : Int)^i)
    pivots ← newPivot pivots v
  return pivots.size

def test (n : Nat) : Except String (Nat × Array Nat × Array Nat × Array Int) := do
  let all := matchings (edgeMasks n)
  let maxSize := (3*n)/2
  let layers := ((List.range (maxSize+1)).map fun q => all.filter (fun f => f.length == q)).toArray
  let mut ranks := #[0]
  for q in [1:maxSize+1] do
    ranks := ranks.push (← rank layers[q]! layers[q-1]!)
  ranks := ranks.push 0
  let mut betti := #[]
  for q in [:maxSize+1] do
    betti := betti.push ((layers[q]!.length : Int) - ranks[q]! - ranks[q+1]!)
  return (n,layers.map List.length,ranks,betti)

-- Make a failed audit terminate the command.
#eval show IO Unit from do
  let expected : Array Int := #[1,1,2,5,9,16]
  for n in [:expected.size] do
    match test n with
    | .error problem => throw (IO.userError problem)
    | .ok (m,cells,ranks,betti) =>
      IO.println (repr (m,cells,ranks,betti))
      let target := (Array.replicate betti.size (0 : Int)).set! n expected[n]!
      unless n == m && betti == target do
        throw (IO.userError "unexpected direct homology")
end Small
