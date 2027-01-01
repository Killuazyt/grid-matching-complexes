import ColumnStart

/-!
A reduced output uses the B or Z dictionary of its current table.
The next step uses the X dictionaries of several different tables.
We compare the actual numerical codes, including degree, reflection,
position and every signed row. The larger array for the principal
part has at most one more position, which is blank on input.
-/

namespace ColumnHandoff
open ColumnTables ColumnActions
open ColumnModels (Family family residue atPos)
open ColumnMaps (degree Pure Additive)
open ColumnBranches (Block ends)
open ColumnStart (mask)
open ConeCodes (row Signal layer total by_rows)
open ThreeColumnData (positions tables period Evidence)
open ThreeRanks (St)

inductive Part where | spine | first | second
  deriving BEq, DecidableEq, ReflBEq, LawfulBEq
open Part

def nextState : St → St
  | .J => .A 0
  | .U => .D
  | .D => .E
  | .E => .G
  | .G => .B 0
  | .A k => .A (k+1)
  | .B k => .B (k+1)
  | .C k => .C (k+1)

def raise : Family → Nat
  | .J7 | .J3 | .E => 0
  | .D => 2
  | _ => 1

def aux : Family → Part → Block
  | .A, s => ⟨.U,2,s == second⟩
  | .B, s => ⟨.C 0,2,s == second⟩
  | .C, _ => ⟨.J,2,false⟩
  | .J3, _ => ⟨.U,1,true⟩
  | .E, _ => ⟨.U,1,false⟩
  | .G, _ => ⟨.C 0,2,false⟩
  | _, _ => ⟨.J,0,false⟩

def dest (s : St) (a : Part) : Block :=
  if a = spine then ⟨nextState s,raise (family s),false⟩ else aux (family s) a

def active : Family → Nat → ColumnModels.Place → Part → Bool
  | _, _, _, spine => true
  | .A, r, t, _ => ColumnModels.front r t
  | .B, r, t, first => ColumnModels.front r t
  | .B, r, t, second => ColumnModels.back r t
  | .C, r, t, first => ColumnModels.colorSite r t
  | .J3, _, _, first | .E, _, _, first | .G, _, _, first => true
  | _, _, _, _ => false

def emitted (s : St) (a : Part) (j : Nat) :=
  active (family s) (residue s) (atPos s j) a

def op (f : Family) := (ColumnWindow.output f).op

/-- Each line gives the next input code and the original output code.
In a side part the position in the original output identifies the copy,
and its only position in the next input is zero. -/
structure Key where
  side : Part
  x : Nat
  out : Nat
  deriving BEq, DecidableEq, ReflBEq, LawfulBEq

def keys : Family → List Key
  | .J7 => [⟨spine,413,20113⟩, ⟨spine,516,20216⟩, ⟨spine,700,20300⟩]
  | .J3 => [⟨spine,113,20113⟩, ⟨spine,214,20214⟩, ⟨spine,300,20400⟩,
            ⟨spine,427,20527⟩, ⟨first,103,20316⟩]
  | .D => [⟨spine,105,20125⟩, ⟨spine,206,20226⟩, ⟨spine,317,20337⟩]
  | .E => [⟨spine,111,20111⟩, ⟨spine,212,20212⟩, ⟨spine,316,20316⟩,
           ⟨spine,400,20500⟩, ⟨spine,527,20627⟩, ⟨first,103,20413⟩]
  | .G => [⟨spine,116,20126⟩, ⟨spine,213,20223⟩, ⟨spine,311,20321⟩,
           ⟨spine,514,20424⟩, ⟨spine,727,20537⟩, ⟨spine,827,20637⟩,
           ⟨spine,900,20810⟩, ⟨first,103,20923⟩, ⟨first,217,20737⟩]
  | .Czero => [⟨spine,204,20114⟩, ⟨spine,317,20227⟩]
  | .A => [⟨spine,113,40123⟩, ⟨spine,215,40225⟩, ⟨spine,316,40326⟩,
           ⟨spine,413,40423⟩, ⟨spine,516,40526⟩, ⟨spine,627,40637⟩,
           ⟨spine,700,40710⟩, ⟨spine,702,40712⟩,
           ⟨first,103,40823⟩, ⟨second,103,40926⟩]
  | .B => [⟨spine,116,40126⟩, ⟨spine,213,40223⟩, ⟨spine,311,40321⟩,
           ⟨spine,412,40422⟩, ⟨spine,514,40524⟩, ⟨spine,515,40525⟩,
           ⟨spine,627,40637⟩, ⟨spine,727,40737⟩, ⟨spine,827,40837⟩,
           ⟨spine,900,41110⟩, ⟨first,103,41223⟩, ⟨first,217,40937⟩,
           ⟨second,103,41326⟩, ⟨second,217,41037⟩]
  | .C => [⟨spine,113,40123⟩, ⟨spine,115,40125⟩, ⟨spine,116,40126⟩,
           ⟨spine,201,40311⟩, ⟨spine,202,40312⟩, ⟨spine,204,40314⟩,
           ⟨spine,317,40427⟩, ⟨first,107,40227⟩]

def encode (f : Family) (a : Part) (x : Nat) :=
  (keys f).find? fun k => k.side == a && k.x == x

def parse (f : Family) (y : Nat) :=
  (keys f).find? fun k => k.out == y

def metadata (f : Family) (a : Part) : Block :=
  if a = spine then ⟨.J,raise f,false⟩ else aux f a

theorem key_rule (f : Family) :
    ∀ k ∈ keys f, encode f k.side k.x = some k ∧ parse f k.out = some k ∧
      k.x/10000 = 0 ∧ k.out/10000 = domain (op f) ∧
      degree k.out = degree k.x + (metadata f k.side).shift ∧
      k.out%10 = mask (metadata f k.side) k.x := by
  cases f <;> decide +kernel

theorem tagged (s : St) {k : Key} (hk : k ∈ keys (family s)) :
    degree k.out = degree k.x + (dest s k.side).shift ∧
    k.out%10 = mask (dest s k.side) k.x := by
  have e := (key_rule _ _ hk).2.2.2.2
  simp only [dest, metadata] at *
  split at e <;> simp_all [mask]

def passed (f : Family) (a : Part) (t : Signal) : Option Signal :=
  (encode f a t.1).map (fun k => (k.out,t.2))

def external (f : Family) (a : Part) := layer (aux f a).st 0 0

def firing (f : Family) (r : Nat) (t : ColumnModels.Place) (eq : Bool)
    (a : Part) := eq && active f r t a

def inputOn (f : Family) (r : Nat) (t : ColumnModels.Place)
    (eq : Bool) (n : Layer) (a : Part) : Layer :=
  if a = spine then n else
  if firing f r t eq a then external f a else ⟨[],[]⟩

/-- An old output code has a unique part and input code. Every active
input cell is covered. Rows are compared as signed multisets. -/
def test (f : Family) (r : Nat) (t : ColumnModels.Place) (eq : Bool)
    (l n : Layer) :=
  (l.cells.all fun y => y/10000 != domain (op f) || (parse f y).isSome) &&
  ([spine,first,second].all fun a =>
    (inputOn f r t eq n a).cells.all fun x => x/10000 != 0 || (encode f a x).isSome) &&
  ((keys f).all fun k =>
    let h := inputOn f r t eq n k.side
    (l.cells.contains k.out == h.cells.contains k.x) &&
      (row l (op f) k.out).isPerm ((row h .X k.x).filterMap (passed f k.side)))

def Good (f : Family) (r : Nat) (t : ColumnModels.Place) (eq : Bool)
    (l n : Layer) :=
  (∀ y ∈ l.cells, y/10000 = domain (op f) → (parse f y).isSome) ∧
  (∀ a x, x ∈ (inputOn f r t eq n a).cells → x/10000 = 0 →
     (encode f a x).isSome) ∧
  ∀ k ∈ keys f,
    let h := inputOn f r t eq n k.side
    (k.out ∈ l.cells ↔ k.x ∈ h.cells) ∧
      (row l (op f) k.out).Perm ((row h .X k.x).filterMap (passed f k.side))

theorem tested {f r t eq l n} (h : test f r t eq l n = true) :
    Good f r t eq l n := by
  simp only [test, Bool.and_eq_true, List.all_eq_true, Bool.or_eq_true,
    bne_iff_ne, beq_iff_eq, List.isPerm_iff] at h
  refine ⟨fun y hy e => (h.1.1 y hy).resolve_left (fun ne => ne e), ?_, ?_⟩
  · intro a x hx e
    have ha : a ∈ [spine,first,second] := by cases a <;> simp
    exact (h.1.2 a ha x hx).resolve_left (fun ne => ne e)
  · intro k hk
    obtain ⟨e,p⟩ := h.2 k hk
    exact ⟨by simp only [← List.contains_iff_mem,e], p⟩

open MarkedGap (Pattern pattern cap)

def longer : Family → Nat → Nat
  | .A, r | .B, r => if r = 1 then 0 else 1
  | .J7, _ | .G, _ | .Czero, _ | .C, _ => 1
  | _, _ => 0

theorem length (s : St) :
    positions (nextState s) = positions s + longer (family s) (residue s) := by
  cases s with
  | C k => cases k <;> rfl
  | A k | B k =>
    simp only [positions, nextState, longer, family, residue]
    split <;> omega
  | _ => rfl

theorem right_cap {d : Nat} (hd : d = 1 ∨ d = 3) (x a : Nat) :
    cap d (cap d x + a) = cap d (x+a) := by
  rcases hd with rfl|rfl <;> simp only [cap] <;> (repeat' split) <;> omega

def inc (f : Family) (r : Nat) (w : Pattern) :=
  { w with right := cap (ColumnModels.stride f) (w.right + longer f r) }

theorem inc_pattern (s : St) {i j : Nat} (hi : i < positions s) (hj : j < positions s) :
    pattern (period (nextState s)) (positions (nextState s)) i j =
    inc (family s) (residue s) (pattern (period s) (positions s) i j) := by
  by_cases c : s = .C 0
  · subst s
    simp only [positions] at hi hj
    rw [show i = 0 by omega, show j = 0 by omega]
    rfl
  have ps : period (nextState s) = period s := by
    cases s with
    | C k => cases k <;> first | rfl | contradiction
    | _ => rfl
  have hd : period s = 1 ∨ period s = 3 := by
    rw [← ColumnModels.stride_at]
    exact ColumnModels.stride_ok _
  have e (q : Nat) (h : q < positions s) :
      positions s + longer (family s) (residue s) - q - 1 =
      positions s - q - 1 + longer (family s) (residue s) := by omega
  simp only [ps, length, pattern, e i hi, e j hj, inc, ColumnModels.stride_at]
  (repeat' split) <;> simp only [right_cap hd]

def check (f : Family) (r : Nat) (old new : Book) (i : Nat) :=
  let d := ColumnModels.stride f
  let w := ColumnModels.decode i
  if ColumnModels.Fits d w ∧ ColumnModels.admitted f r (ColumnModels.shortest w) then
    test f r (ColumnModels.whereCol d w) (decide (ColumnModels.whereRow w = .same))
      (old i) (new (code (inc f r w)))
  else true

def All (f : Family) (r : Nat) (old new : Book) :=
  ∀ k ∈ List.range 375, check f r old new k = true

open ThreeColumnData

set_option maxHeartbeats 4000000 in
theorem comparedSingleJ7 : All .J7 0 SingleJ7.book A0.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedSingleJ3 : All .J3 0 SingleJ3.book SingleD.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedSingleD : All .D 0 SingleD.book SingleE.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedSingleE : All .E 0 SingleE.book SingleG.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedSingleG : All .G 0 SingleG.book B0.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedSingleC0 : All .Czero 0 SingleC0.book C1.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedA0 : All .A 0 A0.book A1.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedA1 : All .A 1 A1.book A2.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedA2 : All .A 2 A2.book A0.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedB0 : All .B 0 B0.book B1.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedB1 : All .B 1 B1.book B2.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedB2 : All .B 2 B2.book B0.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedC0 : All .C 0 C0.book C1.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedC1 : All .C 1 C1.book C2.book := by
  unfold All
  decide +kernel

set_option maxHeartbeats 4000000 in
theorem comparedC2 : All .C 2 C2.book C0.book := by
  unfold All
  decide +kernel

theorem cyclic {f : Family} {x y z : Book}
    (a : All f 0 x y) (b : All f 1 y z) (c : All f 2 z x) (k : Nat) :
    All f (k%3) (choose k x y z) (choose (k+1) x y z) := by
  rcases (show k%3 = 0 ∨ k%3 = 1 ∨ k%3 = 2 by omega) with h|h|h
  · simpa [choose, h, show (k+1)%3 = 1 by omega] using a
  · simpa [choose, h, show (k+1)%3 = 2 by omega] using b
  · simpa [choose, h, show (k+1)%3 = 0 by omega] using c

theorem all (s : St) :
    All (family s) (residue s) (tables s) (tables (nextState s)) := by
  cases s with
  | J => exact comparedSingleJ7
  | U => exact comparedSingleJ3
  | D => exact comparedSingleD
  | E => exact comparedSingleE
  | G => exact comparedSingleG
  | A k => exact cyclic comparedA0 comparedA1 comparedA2 k
  | B k => exact cyclic comparedB0 comparedB1 comparedB2 k
  | C k =>
    cases k with
    | zero => exact comparedSingleC0
    | succ k => exact cyclic comparedC0 comparedC1 comparedC2 (k+1)

theorem bridge (s : St) {i j : Nat} (hi : i < positions s) (hj : j < positions s) :
    Good (family s) (residue s) (atPos s j) (decide (i=j))
      (layer s i j) (layer (nextState s) i j) := by
  have hd : period s = 1 ∨ period s = 3 := by
    rw [← ColumnModels.stride_at]; exact ColumnModels.stride_ok _
  have w := all s _ (List.mem_range.mpr (code_bound hd (positions s) i j))
  have p := ColumnModels.pass (family s) (residue s) hi hj
  rw [ColumnModels.stride_at, ColumnModels.admitted_at] at p
  have e : (ColumnModels.rowType i j = .same) ↔ i = j := by
    simp only [ColumnModels.rowType]
    (repeat' split) <;> simp_all only <;> grind
  have l := ColumnModels.fits hd (positions s) i j
  simp only [check, ColumnModels.stride_at, ColumnModels.inverse hd _ l, l, p,
    and_self, ite_true, ColumnModels.col_correct hd hi hj, ColumnModels.row_correct, e] at w
  apply tested
  simp only [layer,readLayer,inc_pattern s hi hj, atPos]
  exact w

def Padded (b : Book) :=
  ∀ i : Fin 5, ∀ x ∈ (b (i.val*25)).cells, x/10000 ≠ 0

theorem padChoice {x y z : Book} (a : Padded x) (b : Padded y) (c : Padded z)
    (k : Nat) : Padded (choose k x y z) := by
  unfold choose
  split
  · exact a
  split
  · exact b
  · exact c

theorem padded (s : St) (h : positions s < positions (nextState s)) :
    Padded (tables (nextState s)) := by
  cases s with
  | J | G => unfold Padded; decide +kernel
  | U | D | E => exact (Nat.lt_irrefl _ h).elim
  | A k | B k | C k =>
    simp only [nextState, tables]
    apply padChoice <;> unfold Padded <;> decide +kernel

theorem sizes (s : St) :
    positions s ≤ positions (nextState s) ∧ positions (nextState s) ≤ positions s + 1 := by
  rw [length]
  have h : ∀ (f : Family) (r : Nat), longer f r ≤ 1 := by
    intro f r
    cases f <;> simp [longer] <;> split <;> omega
  have := h (family s) (residue s)
  omega

theorem no_pad {s : St} {i x : Nat} (h : Live (nextState s) 0 i x) :
    i < positions s := by
  by_cases hi : i < positions s
  · exact hi
  obtain ⟨_,hsize⟩ := sizes s
  obtain ⟨hx,hc,ho⟩ := h
  have now := padded s (by omega)
  have hd : period (nextState s) = 1 ∨ period (nextState s) = 3 := by
    rw [← ColumnModels.stride_at]; exact ColumnModels.stride_ok _
  have bound := ColumnModels.cap_range hd i
  have e := now ⟨cap (period (nextState s)) i, by omega⟩ x
  apply False.elim
  apply e _ ho
  simpa [cell, readLayer, pattern,
    show positions (nextState s)-i-1 = 0 by omega, code, cap] using hc

#print axioms bridge
#print axioms no_pad
end ColumnHandoff
