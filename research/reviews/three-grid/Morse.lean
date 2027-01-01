import Std

namespace Morse

/- Coordinates are column-major. A bit marks one endpoint. -/
def es (n : Nat) : List Nat :=
  (List.range n).flatMap fun c =>
    ((List.range 2).map fun r => (3 : Nat) <<< (3*c + r)) ++
    (if c+1 < n then (List.range 3).map fun r => (9 : Nat) <<< (3*c + r) else [])

def neighbors (l : List Nat) (p : Nat) : List Nat :=
  l.filter (fun f => p != f && p &&& f != 0)

def pivot (l : List Nat) : Nat :=
  let score := fun e => (neighbors l e).length
  (l.foldl (fun (b : Nat × Nat) x => let s := score x; if s < b.2 then (x,s) else b) (0,l.length+1)).1

def branches (l : List Nat) (p : Nat) : List (Nat × List Nat) :=
  let ng := neighbors l p
  ng.zipIdx.map fun (a,i) => (a, l.filter fun b => a &&& b == 0 && !(ng.take i).contains b)

abbrev Face := List Nat

inductive Tree where
  | leaf
  | error
  | node (p : Nat) (kids : List (Nat × Tree))

def build : Nat → List Nat → Tree
  | _, [] => .leaf
  | 0, _::_ => .error
  | t+1, l@(_::_) =>
    let p := pivot l
    .node p ((branches l p).map fun (e,r) => (e, build t r))

def critical : Nat → Tree → Except String (List Face)
  | _, .leaf => .ok [[]]
  | _, .error => .error "tree too deep"
  | 0, .node _ _ => .error "critical too deep"
  | t+1, .node _ kids => do
    let mut l := []
    for (e,c) in kids do
      l := ((← critical t c).map (fun f => e::f)) ++ l
    return l

inductive Kind where
  | unmatched
  | upper
  | lower (p : Nat)

def classify : Nat → Tree → Face → Except String Kind
  | _, .leaf, _ => .ok .unmatched
  | _, .error, _ => .error "classification failed"
  | 0, .node _ _, _ => .error "classification too deep"
  | t+1, .node p kids, f => do
    if f.contains p then return .upper
    for (e,c) in kids do
      if f.contains e then return ← classify t c f
    return .lower p

abbrev Sparse := Std.HashMap Face Int

def bump (u : Sparse) (f : Face) (v : Int) : Sparse :=
  let newVal := u.getD f 0 + v
  if newVal == 0 then u.erase f else u.insert f newVal

def combine (u : Sparse) (a : Int) (v : Sparse) : Sparse := Id.run do
  if a == 0 then return u
  let mut w := u
  for (f,b) in v do
    w := bump w f (a*b)
  return w

def sign (i : Nat) : Int := if i%2 == 0 then 1 else -1

/- Project away each matched upper cell and its boundary. A matched
   lower face is replaced by the other facets of the upper one. -/

abbrev Memo := Std.HashMap Face Sparse

def project (tree : Tree) : Nat → Face → Memo → Except String (Sparse × Memo)
  | 0, _, _ => .error "projection too deep"
  | fuel+1, f, cache => do
    if let some w := cache[f]? then return (w, cache)
    match ← classify (f.length+2) tree f with
    | .unmatched => return (bump {} f 1, cache)
    | .upper => return ({}, cache)
    | .lower p =>
      let t := (p::f).mergeSort
      let i := t.idxOf p
      let mut w := {}
      let mut m := cache
      for j in [:t.length] do
        if i != j then
          let (x, newMemo) ← project tree fuel (t.eraseIdx j) m
          m := newMemo
          w := combine w (sign (i+j+1)) x
      return (w, m.insert f w)

def boundary (tree : Tree) (f : Face) (cache : Memo) : Except String (Sparse × Memo) := do
  let mut v := {}
  let mut m := cache
  for i in [:f.length] do
    let (x,newMemo) ← project tree 1000 (f.eraseIdx i) m
    m := newMemo
    v := combine v (sign i) x
  return (v,m)

def eliminate (pivots : Array (Face × Sparse)) (u : Sparse) :
    Except String (Array (Face × Sparse)) := do
  let mut w := u
  for (f,v) in pivots do
    w := combine w (-(w.getD f 0)) v
  if w.isEmpty then return pivots
  for (f,b) in w do
    if b == 1 then return pivots.push (f,w)
    if b == -1 then return pivots.push (f,combine {} (-1) w)
  throw "nonzero column has no unit pivot"

def test (n : Nat) : Except String (Nat × List (Nat × Nat × Nat × Int)) := do
  let edges := es n
  let root := build edges.length edges
  let crit := (← critical edges.length root).map (fun f => f.mergeSort)
  let mut cols : Std.HashMap Face Sparse := {}
  let mut cache : Memo := {}
  for f in crit do
    if cols.contains f then throw "duplicate critical face"
    let .unmatched ← classify edges.length root f | throw "inconsistent critical list"
    if crit.any (fun g => g.length + 1 == f.length) then
      let (w,m) ← boundary root f cache
      cols := cols.insert f w
      cache := m
    else
      cols := cols.insert f {}
  for (v,u) in cols do
    let mut sq := {}
    for (f,b) in u do
      if f.length + 1 != v.length then throw "wrong degree"
      let some w := cols[f]? | throw "noncritical output"
      sq := combine sq b w
    if !sq.isEmpty then throw "nonzero differential squared"
  let mut prev := 0
  let mut answer := []
  for q in (List.range (3*n/2+1)).reverse do
    let mut pivots := #[]
    let mut num : Nat := 0
    for (f,u) in cols do
      if f.length == q then
        num := num+1
        pivots ← eliminate pivots u
    if num > 0 then
      answer := (q,num,pivots.size, (num : Int) - pivots.size - prev)::answer
    prev := pivots.size
  return (n,answer)

-- Make a failed audit terminate the command.
#eval show IO Unit from do
  let expected : Array Int := #[1,1,2,5,9,16,31,55,94,163,273]
  for n in [:expected.size] do
    match test n with
    | .error problem => throw (IO.userError problem)
    | .ok (m,rows) =>
      IO.println (repr (m,rows))
      let found := (rows.filter (fun a => a.2.2.2 != 0)).map (fun a => (a.1, a.2.2.2))
      let target := (n,expected[n]!) :: (if n == 10 then [(11,2)] else [])
      unless n == m && found == target do
        throw (IO.userError "unexpected critical chain homology")
      if n == 10 then
        unless rows == [(10,364,0,273),(11,94,91,2),(12,1,1,0)] do
          throw (IO.userError "unexpected ten-column reduction")
end Morse
