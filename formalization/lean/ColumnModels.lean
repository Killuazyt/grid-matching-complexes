import ColumnStatement

/-!
A second specification of the five objects, using the column operation
on cells and signed deletion of edges. The lists "dictionary" below
translate named generators to the type order of ThreeColumnData.
They are constant in the residue and in the length.
-/

namespace ColumnModels
open ColumnTables
open MarkedGap (Pattern cap pattern)
open ThreeColumnData (tables period positions)
open ThreeRanks (St)

inductive Family where
  | A | B | C | J7 | J3 | D | E | G | Czero

/-- X, Y, Z, W, B in order. For single transitions only the first
three objects are used, with Y the whole raw column. -/
inductive Object where | source | raw | reduced | cones | result
open Object

def objects := [source, raw, reduced, cones, result]

def index : Object → Nat
  | source => 0
  | raw => 1
  | reduced => 2
  | cones => 3
  | result => 4

/-- Only distances 0 and 1 to either end require special treatment.
The left distance is also read modulo three for the coloured path. -/
structure Place where
  left : Nat
  right : Nat
  residue : Nat
  deriving DecidableEq

def place (d j remaining : Nat) : Place := ⟨min j 2, min remaining 2, j%d⟩

/-- The unprefixed symbol names. The symbols numbered 1,...,6 in the
single cases retain those values. -/
abbrev v := 10
abbrev a := 11
abbrev b := 12
abbrev g := 13
abbrev mu := 14
abbrev nu := 15
abbrev rel := 16
abbrev left := 17
abbrev right := 18
abbrev relL := 19
abbrev relR := 20
abbrev e := 21
abbrev z := 22
abbrev extra := 23
abbrev y3 := 24
abbrev y6 := 25
abbrev u3 := 26
abbrev u6 := 27
abbrev p := 28
abbrev y := 29
abbrev u := 30

def hor (mask name : Nat) := 100 * (mask+1) + name
def ver (mask name : Nat) := 1000 * mask + name

/-- One signed face, at the given position or its predecessor. -/
structure Face where
  name : Nat
  prev : Bool
  neg : Bool

def pos (x : Nat) : Face := ⟨x,false,false⟩
def neg (x : Nat) : Face := ⟨x,false,true⟩

structure Cell where
  name : Nat
  degree : Nat
  mask : Nat
  bd : List Face

abbrev Site := List Cell

def vertex (name mask : Nat) : Cell := ⟨name,0,mask,[]⟩
def fill (name mask : Nat) : Cell := ⟨name,1,mask,[pos v]⟩
def relation : Cell := ⟨rel,2,7,[pos a,neg b,⟨g,true,false⟩]⟩

def stateA (r endGap : Nat) (t : Place) : Site :=
  if t.right < endGap then [] else
  [vertex v (if r == 1 && t.left == 0 then 2 else 0)] ++
  (if t.left > 0 then [⟨a,1,3,[pos v,⟨v,true,true⟩]⟩, relation] else []) ++
  (if t.left > 0 || r == 2 then [fill b 5] else []) ++
  (if t.right > endGap then [fill g 6] else [fill mu 3,fill nu 6])

def stateB (r endGap : Nat) (t : Place) : Site :=
  if t.right < endGap then [] else
  let lo := if r == 1 then 1 else 0
  (if t.left < lo then [⟨g,1,5,[]⟩] else
     [vertex v 0, fill g 4,
      ⟨a,1,1,if t.left == lo then [pos v] else [pos v,⟨v,true,true⟩]⟩]) ++
  (if t.left > 0 || r == 2 then [fill b 2] else []) ++
  (if t.left > 0 then [relation] else []) ++
  (if t.left == lo then [fill left 6, ⟨relL,2,7,[pos a,neg left]⟩] else []) ++
  (if t.right == endGap then [fill right 3, ⟨relR,2,7,[pos g,neg right]⟩] else [])

def stateC (r endGap : Nat) (t : Place) : Site :=
  if t.right < endGap then [] else
  let col := 2^((r+t.residue+1)%3)
  let prior := 2^((r+t.residue)%3)
  [vertex v col] ++
  (if t.left > 0 then [⟨e,1,col ||| prior,[pos v,⟨v,true,true⟩]⟩] else []) ++
  (if t.left == (if r == 0 then 1 else 0) then [fill z 7] else [])

def singleD : Site :=
  [vertex p 0, ⟨3,1,3,[pos p]⟩, ⟨4,1,4,[pos p]⟩, ⟨rel,2,7,[pos 4,neg 3]⟩]

def singleE : Site := [vertex 5 5, vertex 6 6, ⟨e,1,7,[pos 6,neg 5]⟩]

def singleG : Site :=
  [vertex p 0, ⟨1,1,1,[pos p]⟩, ⟨2,1,2,[pos p]⟩,
   ⟨6,1,6,[pos p]⟩, ⟨rel,2,7,[pos 1,neg 6]⟩]

def start (f : Family) (r : Nat) (t : Place) : Site :=
  match f with
  | .A => stateA r 1 t
  | .B => stateB r 1 t
  | .C => stateC r 1 t
  | .J7 => [vertex p 7]
  | .J3 => [vertex p 3]
  | .D => singleD
  | .E => singleE
  | .G => singleG
  | .Czero => [vertex p 3, ⟨z,1,7,[pos p]⟩]

def translate (k : Nat) (s : Site) : Site :=
  s.map (fun x => {x with degree := x.degree+k})

def finish (f : Family) (r : Nat) (t : Place) : Site :=
  let nr := (r+1)%3
  let gap := if r == 1 then 1 else 0
  match f with
  | .A => translate 1 (stateA nr gap t)
  | .B => translate 1 (stateB nr gap t)
  | .C => translate 1 (stateC nr 0 t)
  | .J7 => stateA 0 0 t
  | .J3 => singleD ++ [⟨extra,1,6,[]⟩]
  | .D => translate 2 singleE
  | .E => singleG ++ [⟨extra,1,3,[]⟩]
  | .G => translate 1 (stateB 0 0 t) ++ [⟨y,2,3,[]⟩, ⟨u,3,7,[pos y]⟩]
  | .Czero => translate 1 (stateC 1 0 t)

def splitFamily : Family → Bool
  | .A | .B | .C => true
  | _ => false

def horizontal (s : Site) : Site :=
  (List.range 8).flatMap fun h =>
    let bits := [1,2,4].filter (fun l => (h &&& l) != 0)
    (s.filter (fun x => x.mask &&& h == 0)).map fun x =>
      let old := x.bd.map fun t => { t with name := hor h t.name }
      let remove := bits.zipIdx.map fun (l,j) =>
        Face.mk (hor (h-l) x.name) false ((x.degree + j)%2 == 1)
      Cell.mk (hor h x.name) (x.degree+bits.length) h (old ++ remove)

def vertical (s : Site) : Site :=
  s ++ [3,6].flatMap fun l =>
    (s.filter (fun x => x.mask &&& l == 0)).map fun x =>
      let faces := x.bd.map fun t => Face.mk (ver l t.name) t.prev (!t.neg)
      Cell.mk (ver l x.name) (x.degree+1) (l ||| x.mask) (pos x.name :: faces)

def omitEnds (s : Site) : Site :=
  s.filter fun x => ![mu,nu,left,right,relL,relR,z].contains x.name

def surplus (f : Family) (r : Nat) (t : Place) (s : Site) : Site :=
  let first := t.left == (if r == 0 then 1 else 0)
  let last := t.right == (if r == 1 then 1 else 0)
  let openV := s.any fun x => x.name == v && x.mask == 0
  match f with
  | .A => if openV && !last then [⟨y3,2,3,[]⟩, ⟨y6,2,6,[]⟩] else []
  | .B =>
    (if openV && !last then [⟨y3,2,3,[]⟩, ⟨u3,3,7,[pos y3]⟩] else []) ++
    (if openV && !first then [⟨y6,2,6,[]⟩, ⟨u6,3,7,[pos y6]⟩] else [])
  | .C =>
    if (s.any (fun x => x.name == v && x.mask != 2)) &&
        !(s.any (fun x => x.name == z)) then [⟨extra,2,7,[]⟩] else []
  | _ => []

def model (f : Family) (r : Nat) (t : Place) (o : Object) : Site :=
  let init := start f r t
  let next := finish f r t
  let reducedSite := omitEnds next
  match o with
  | source => init
  | raw => if splitFamily f then horizontal init else vertical (horizontal init)
  | reduced => if splitFamily f then reducedSite else next
  | cones => if splitFamily f then vertical reducedSite else []
  | result => if splitFamily f then next ++ surplus f r t next else []

/-- The dictionary is a fixed ordering within each object and family.
Indices in the encoded cell codes are one-based. -/
def dictionary (f : Family) (o : Object) : List Nat :=
  match f,o with
  | .A, source =>
    [a, b, g, mu, nu, rel,
     v]
  | .A, raw =>
    [hor 0 a, hor 0 b, hor 0 g, hor 0 mu, hor 0 nu, hor 0 rel,
     hor 0 v, hor 1 g, hor 1 nu, hor 1 v, hor 2 b, hor 2 v,
     hor 3 v, hor 4 a, hor 4 mu, hor 4 v, hor 5 v, hor 6 v,
     hor 7 v]
  | .A, reduced =>
    [a, b, g, rel, v]
  | .A, cones =>
    [ver 3 v, ver 6 v, a, b, g, rel,
     v]
  | .A, result =>
    [a, b, g, mu, nu, rel,
     v, y3, y6]
  | .B, source =>
    [left, right, a, b, g, rel,
     relL, relR, v]
  | .B, raw =>
    [hor 0 left, hor 0 right, hor 0 a, hor 0 b, hor 0 g, hor 0 rel,
     hor 0 relL, hor 0 relR, hor 0 v, hor 1 left, hor 1 b, hor 1 g,
     hor 1 v, hor 2 a, hor 2 g, hor 2 v, hor 3 g, hor 3 v,
     hor 4 right, hor 4 a, hor 4 b, hor 4 v, hor 5 b, hor 5 v,
     hor 6 a, hor 6 v, hor 7 v]
  | .B, reduced =>
    [a, b, g, rel, v]
  | .B, cones =>
    [ver 3 g, ver 3 v, ver 6 a, ver 6 v, a, b,
     g, rel, v]
  | .B, result =>
    [left, right, a, b, g, rel,
     relL, relR, u3, u6, v, y3,
     y6]
  | .C, source =>
    [e, v, z]
  | .C, raw =>
    [hor 0 e, hor 0 v, hor 0 z, hor 1 e, hor 1 v, hor 2 e,
     hor 2 v, hor 3 v, hor 4 e, hor 4 v, hor 5 v, hor 6 v]
  | .C, reduced =>
    [e, v]
  | .C, cones =>
    [ver 3 v, ver 6 v, e, v]
  | .C, result =>
    [e, extra, v, z]
  | .J7, source =>
    [p]
  | .J7, raw =>
    [hor 0 p, ver 3 (hor 0 p), ver 6 (hor 0 p)]
  | .J7, reduced =>
    [mu, nu, v]
  | .J3, source =>
    [p]
  | .J3, raw =>
    [hor 0 p, ver 3 (hor 0 p), ver 3 (hor 4 p), hor 4 p, ver 6 (hor 0 p)]
  | .J3, reduced =>
    [3, 4, extra, p, rel]
  | .D, source =>
    [3, 4, p, rel]
  | .D, raw =>
    [hor 0 3, hor 0 4, hor 0 p, hor 0 rel, hor 1 4, hor 1 p,
     hor 2 4, hor 2 p, ver 3 (hor 0 3), ver 3 (hor 0 4), ver 3 (hor 0 p), ver 3 (hor 0 rel),
     hor 3 4, ver 3 (hor 4 3), ver 3 (hor 4 p), hor 3 p, hor 4 3, hor 4 p,
     hor 5 p, ver 6 (hor 0 3), ver 6 (hor 0 4), ver 6 (hor 0 p), ver 6 (hor 0 rel), ver 6 (hor 1 4),
     ver 6 (hor 1 p), hor 6 p, hor 7 p]
  | .D, reduced =>
    [5, 6, e]
  | .E, source =>
    [5, 6, e]
  | .E, raw =>
    [hor 0 5, hor 0 6, hor 0 e, hor 1 6, hor 2 5, ver 3 (hor 0 5),
     ver 3 (hor 0 6), ver 3 (hor 0 e), ver 6 (hor 0 5), ver 6 (hor 0 6), ver 6 (hor 0 e), ver 6 (hor 1 6)]
  | .E, reduced =>
    [1, 2, 6, extra, p, rel]
  | .G, source =>
    [1, 2, 6, p, rel]
  | .G, raw =>
    [hor 0 1, hor 0 2, hor 0 6, hor 0 p, hor 0 rel, hor 1 2,
     hor 1 6, hor 1 p, hor 2 1, hor 2 p, ver 3 (hor 0 1), ver 3 (hor 0 2),
     ver 3 (hor 0 6), ver 3 (hor 0 p), ver 3 (hor 0 rel), ver 3 (hor 4 1), ver 3 (hor 4 2), ver 3 (hor 4 p),
     hor 3 p, hor 4 1, hor 4 2, hor 4 p, hor 5 2, hor 5 p,
     ver 6 (hor 0 1), ver 6 (hor 0 2), ver 6 (hor 0 6), ver 6 (hor 0 p), ver 6 (hor 0 rel), hor 6 1,
     ver 6 (hor 1 2), ver 6 (hor 1 6), ver 6 (hor 1 p), hor 6 p, hor 7 p]
  | .G, reduced =>
    [left, right, a, g, relL, relR,
     u, v, y]
  | .Czero, source =>
    [p, z]
  | .Czero, raw =>
    [hor 0 p, hor 0 z, ver 3 (hor 0 p), ver 3 (hor 0 z), ver 3 (hor 4 p), hor 4 p,
     ver 6 (hor 0 p), ver 6 (hor 0 z)]
  | .Czero, reduced =>
    [v, z]
  | _, _ => []

theorem dictionaries (f : Family) (o : Object) :
    (dictionary f o).Nodup ∧ 0 ∉ dictionary f o ∧ (dictionary f o).length < 100 := by
  cases f <;> cases o <;> decide +kernel

/-- Strip degree and mask from a cell code to look up its name. -/
def symbol (f : Family) (q : Nat) :=
  let o : Object := match q/10000 with
    | 0 => source
    | 1 => raw
    | 2 => reduced
    | 3 => cones
    | _ => result
  let k := q/100%100
  if k == 0 then 0 else (dictionary f o)[k-1]?.getD 0

abbrev Basis := Nat × Nat × Nat × Nat
abbrev Wire := Nat × Nat × Nat × Bool

def labels (f : Family) (l : Layer) : List Basis :=
  l.cells.map (fun q => (q/10000, symbol f q, q/10%10, q%10))

def differential (f : Family) (l : Layer) : List Wire :=
  l.arrows.filterMap fun x =>
    if delta x.kind == -1 then some (domain x.kind, symbol f x.col, symbol f x.row, x.neg)
    else none

def names (f : Family) (r : Nat) (t : Place) : List Basis :=
  objects.flatMap fun o => (model f r t o).map fun x =>
    (index o, x.name, x.degree, x.mask)

def faces (f : Family) (r : Nat) (t : Place) (prev : Bool) : List Wire :=
  objects.flatMap fun o => (model f r t o).flatMap fun x =>
    x.bd.filterMap fun w =>
      if w.prev == prev then some (index o, x.name, w.name, w.neg) else none

/-- A pattern for a differential has one of just two possible offsets,
at the source or one place to its left. -/
inductive Position where | same | prior | far
  deriving DecidableEq

def rowType (i j : Nat) : Position :=
  if i = j then .same else if i+1 = j then .prior else .far

def requiredCells (f : Family) (r : Nat) (t : Place) : Position → List Basis
  | .same => names f r t
  | _ => []

def requiredFaces (f : Family) (r : Nat) (t : Place) : Position → List Wire
  | .same => faces f r t false
  | .prior => faces f r t true
  | .far => []

def matchesLayer (f : Family) (r : Nat) (t : Place) (p : Position) (l : Layer) : Bool :=
  (labels f l).isPerm (requiredCells f r t p) &&
    (differential f l).isPerm (requiredFaces f r t p) &&
    (if p = .same ∧ t.left = 0 then (faces f r t true).isEmpty else true)

def Agrees (f : Family) (r : Nat) (t : Place) (p : Position) (l : Layer) : Prop :=
  (labels f l).Perm (requiredCells f r t p) ∧
  (differential f l).Perm (requiredFaces f r t p) ∧
  (p = .same → t.left = 0 → faces f r t true = [])

theorem read_matches {f r t p l} (h : matchesLayer f r t p l = true) : Agrees f r t p l := by
  simp [matchesLayer, List.isPerm_iff] at h
  exact ⟨h.1.1, h.1.2, by grind⟩

/-- Decode one marked pattern from its index. -/
def decode (k : Nat) : Pattern :=
  ⟨if k < 125 then .eq else if k < 250 then .lt else .gt,
   k/25%5, k/5%5, k%5⟩

def Fits (d : Nat) (w : Pattern) :=
  w.left < d+2 ∧ w.middle < d+2 ∧ w.right < d+2 ∧ (w.order = .eq → w.middle = 0)

instance (d : Nat) (w : Pattern) : Decidable (Fits d w) := by
  unfold Fits
  infer_instance

theorem cap_range {d : Nat} (hd : d = 1 ∨ d = 3) (k : Nat) : cap d k < d+2 := by
  rcases hd with rfl|rfl <;> unfold cap <;> split <;> omega

theorem fits {d : Nat} (hd : d = 1 ∨ d = 3) (n i j : Nat) :
    Fits d (pattern d n i j) := by
  unfold pattern
  split
  · simp [Fits, cap_range hd]
  split
  · simp [Fits, cap_range hd]
  · simp [Fits, cap_range hd]

theorem inverse {d : Nat} (hd : d = 1 ∨ d = 3) (w : Pattern) (h : Fits d w) :
    decode (code w) = w := by
  cases w with
  | mk ord l m r =>
    cases ord <;> simp only [Fits, code, decode, Pattern.mk.injEq] at * <;>
      (repeat' constructor) <;> first | omega | grind

def shortest (w : Pattern) :=
  if w.order = .eq then w.left+w.right+1
  else w.left+w.middle+w.right+2

def whereCol (d : Nat) (w : Pattern) :=
  match w.order with
  | .eq => place d w.left w.right
  | .lt => place d (w.left+1+w.middle) w.right
  | .gt => place d w.left (w.middle+1+w.right)

def whereRow (w : Pattern) : Position :=
  match w.order with
  | .eq => .same
  | .lt => if w.middle = 0 then .prior else .far
  | .gt => .far

theorem row_correct {d : Nat} (n i j : Nat) :
    whereRow (pattern d n i j) = rowType i j := by
  unfold rowType pattern
  split
  · simp only [whereRow]
    unfold cap
    repeat' split
    all_goals first | rfl | omega
  split
  · simp [whereRow]
  · simp [whereRow, show i+1 ≠ j by omega]

theorem col_correct {d : Nat} (hd : d = 1 ∨ d = 3) {n i j : Nat}
    (hi : i < n) (hj : j < n) :
    whereCol d (pattern d n i j) = place d j (n-j-1) := by
  unfold pattern
  split
  · rcases hd with rfl|rfl <;> simp only [whereCol, place, Place.mk.injEq, cap] <;>
      (repeat' split) <;> (repeat' constructor) <;> omega
  split
  · rcases hd with rfl|rfl <;> simp only [whereCol, place, Place.mk.injEq, cap] <;>
      (repeat' split) <;> (repeat' constructor) <;> omega
  · rcases hd with rfl|rfl <;> simp only [whereCol, place, Place.mk.injEq, cap] <;>
      (repeat' split) <;> (repeat' constructor) <;> omega

set_option maxHeartbeats 1000000 in
theorem preserves {d : Nat} (hd : d = 1 ∨ d = 3) {n i j : Nat}
    (hi : i < n) (hj : j < n) :
    min 3 (shortest (pattern d n i j)) = min 3 n ∧
    shortest (pattern d n i j) % d = n % d := by
  unfold pattern
  split
  · rcases hd with rfl|rfl <;> simp [shortest, cap] <;>
      (repeat' split) <;> (repeat' constructor) <;> omega
  split
  · rcases hd with rfl|rfl <;> simp [shortest, cap] <;>
      (repeat' split) <;> (repeat' constructor) <;> omega
  · rcases hd with rfl|rfl <;> simp [shortest, cap] <;>
      (repeat' split) <;> (repeat' constructor) <;> omega

def stride : Family → Nat
  | .C => 3
  | _ => 1

theorem stride_ok (f : Family) : stride f = 1 ∨ stride f = 3 := by
  cases f <;> decide

def admitted (f : Family) (r n : Nat) : Bool :=
  match f with
  | .A | .B => 2 + (if r == 0 then 0 else 1) ≤ n
  | .C => 2 ≤ n && n%3 == (r+1)%3
  | _ => n == 1

theorem pass (f : Family) (r : Nat) {n i j : Nat} (hi : i < n) (hj : j < n) :
    admitted f r (shortest (pattern (stride f) n i j)) = admitted f r n := by
  have eq := preserves (stride_ok f) hi hj
  generalize shortest (pattern (stride f) n i j) = m at eq ⊢
  cases f <;> simp [admitted, stride] at * <;> grind

def pointCheck (f : Family) (r : Nat) (tab : Book) (k : Nat) : Bool :=
  let d := stride f
  let w := decode k
  if Fits d w ∧ admitted f r (shortest w) then
    matchesLayer f r (whereCol d w) (whereRow w) (tab k)
  else true

def Examined (f : Family) (r : Nat) (tab : Book) :=
  Through 375 (fun k => pointCheck f r tab k = true)

theorem agreement {f : Family} {r : Nat} {tab : Book} (h : Examined f r tab)
    {n i j : Nat} (hn : admitted f r n = true) (hi : i < n) (hj : j < n) :
    Agrees f r (place (stride f) j (n-j-1)) (rowType i j)
      (readLayer tab (stride f) n i j) := by
  have hd := stride_ok f
  have ff := fits hd n i j
  have e := h _ (code_bound hd n i j)
  simp only [pointCheck, inverse hd _ ff, ff, pass f r hi hj, hn, and_self,
    ite_true, col_correct hd hi hj, row_correct] at e
  exact read_matches e

open ThreeColumnData

structure Inspected : Prop where
  singleJ7 : Examined .J7 0 SingleJ7.book
  singleJ3 : Examined .J3 0 SingleJ3.book
  singleD : Examined .D 0 SingleD.book
  singleE : Examined .E 0 SingleE.book
  singleG : Examined .G 0 SingleG.book
  singleC : Examined .Czero 0 SingleC0.book
  a0 : Examined .A 0 A0.book
  a1 : Examined .A 1 A1.book
  a2 : Examined .A 2 A2.book
  b0 : Examined .B 0 B0.book
  b1 : Examined .B 1 B1.book
  b2 : Examined .B 2 B2.book
  c0 : Examined .C 0 C0.book
  c1 : Examined .C 1 C1.book
  c2 : Examined .C 2 C2.book

def family : St → Family
  | .J => .J7
  | .U => .J3
  | .D => .D
  | .E => .E
  | .G => .G
  | .A _ => .A
  | .B _ => .B
  | .C 0 => .Czero
  | .C (_+1) => .C

def residue : St → Nat
  | .A k | .B k | .C k => k%3
  | _ => 0

theorem stride_at (s : St) : stride (family s) = period s := by
  cases s with
  | C k => cases k <;> rfl
  | _ => rfl

theorem admitted_at (s : St) : admitted (family s) (residue s) (positions s) = true := by
  cases s with
  | A k | B k =>
    simp only [admitted, family, residue, positions, beq_iff_eq, decide_eq_true_eq]
    cases k <;> split <;> omega
  | C k =>
    cases k with
    | zero => rfl
    | succ k =>
      simp [admitted, family, residue, positions]
  | _ => rfl

theorem examined_choice (f : Family) {x y z : Book}
    (a0 : Examined f 0 x) (a1 : Examined f 1 y) (a2 : Examined f 2 z)
    (k : Nat) : Examined f (k%3) (choose k x y z) := by
  unfold choose
  split
  · next h => rw [h]; exact a0
  split
  · next h => rw [h]; exact a1
  · rw [show k%3 = 2 by omega]; exact a2

theorem examined_at (h : Inspected) (s : St) :
    Examined (family s) (residue s) (tables s) := by
  cases s with
  | J => exact h.singleJ7
  | U => exact h.singleJ3
  | A k => exact examined_choice .A h.a0 h.a1 h.a2 k
  | B k => exact examined_choice .B h.b0 h.b1 h.b2 k
  | D => exact h.singleD
  | E => exact h.singleE
  | G => exact h.singleG
  | C k =>
    cases k with
    | zero => exact h.singleC
    | succ k => exact examined_choice .C h.c0 h.c1 h.c2 (k+1)

def AllModels : Prop :=
  ∀ (s : St) (i j : Nat), i < positions s → j < positions s →
    Agrees (family s) (residue s) (place (period s) j (positions s-j-1)) (rowType i j)
      (readLayer (tables s) (period s) (positions s) i j)

theorem model_correct (h : Inspected) : AllModels := by
  intro s i j hi hj
  have r := agreement (examined_at h s) (admitted_at s) hi hj
  rwa [stride_at] at r

#print axioms model_correct

end ColumnModels
