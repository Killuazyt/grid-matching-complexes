import ColumnTransport
import ColumnBijection

/-!
Recover a differential matrix entry from the signed lists used in the column model.
Both the diagonal and the predecessor are needed. The six direct cases
already include the verticals, whereas the other Y matrices are horizontal.
-/

namespace ColumnTransport.Rows
open ColumnModels (Family Cell Site Face Wire Position Object family symbol
  index model residue atPos rowType AllModels)
open ColumnTables (Arrow Layer Role matrix scalar entry delta domain)
open ColumnActions (Live)
open ThreeColumnData (positions period tables Evidence specialize)
open ThreeRanks (St)

def op : Object → Role
  | .source => .X
  | .raw => .Y
  | .reduced => .Z
  | .cones => .W
  | .result => .B

theorem op_rule (o : Object) :
    delta (op o) = -1 ∧ domain (op o) = index o ∧ ColumnTables.codomain (op o) = index o := by
  cases o <;> decide

def wire (k r c : Nat) (u : Wire) : Int :=
  if u.1 = k ∧ u.2.1 = c ∧ u.2.2.1 = r then ColumnTables.sign u.2.2.2 else 0

def sourceCode (s : St) (i j : Nat) :=
  matrix (tables s) (period s) (positions s) .Y i j

theorem matchArrow (ev : Evidence) (o : Object) {s : St} {i j r c : Nat}
    (hr : Live s (index o) i r) (hc : Live s (index o) j c) (t : Arrow)
    (ht : t ∈ (ConeCodes.layer s i j).arrows) :
    scalar t (op o) r c =
      if delta t.kind == -1 then
        wire (index o) (symbol (family s) r) (symbol (family s) c)
          (domain t.kind,symbol (family s) t.col,symbol (family s) t.row,t.neg)
      else 0 := by
  obtain ⟨ar,ac,mr,mc,_⟩ :=
    (ColumnTables.allowed (specialize ev s) rfl hr.1 hc.1).2.2.2 t ht
  have y : delta t.kind = -1 ∧ domain t.kind = index o ↔ t.kind = op o := by
    cases o <;> cases t.kind <;> decide
  unfold scalar wire
  by_cases h : t.kind = op o ∧ t.row = r ∧ t.col = c
  · simp only [h.1,h.2.1,h.2.2,↓reduceIte,and_self,(op_rule o).1,(op_rule o).2.1,beq_self_eq_true]
  rw [ite_eq_right h]
  split
  · next hd =>
    apply Eq.symm
    apply ite_eq_right
    rintro ⟨hty,col,row⟩
    have e := y.mp ⟨beq_iff_eq.mp hd,hty⟩
    have rr : t.row/10000 = r/10000 := by rw [ar,hr.2.2,e,(op_rule o).2.2]
    have cc : t.col/10000 = c/10000 := by rw [ac,hc.2.2,e,(op_rule o).2.1]
    exact h ⟨e,(ColumnModels.distinct s i).2 _ mr _ hr.2.1 rr row,
      (ColumnModels.distinct s j).2 _ mc _ hc.2.1 cc col⟩
  · rfl

theorem fromArrows (ev : Evidence) (o : Object) {s : St} {i j r c : Nat}
    (hr : Live s (index o) i r) (hc : Live s (index o) j c) :
    matrix (tables s) (period s) (positions s) (op o) i j r c =
      ((ColumnModels.differential (family s) (ConeCodes.layer s i j)).map
        (wire (index o) (symbol (family s) r) (symbol (family s) c))).sum := by
  change entry (ConeCodes.layer s i j).arrows (op o) r c = _
  unfold entry ColumnModels.differential
  have aux (u : List Arrow) (hu : ∀ t ∈ u, t ∈ (ConeCodes.layer s i j).arrows) :
      (u.map fun t => scalar t (op o) r c).sum =
        ((u.filterMap fun t => if delta t.kind == -1 then some
          (domain t.kind,symbol (family s) t.col,symbol (family s) t.row,t.neg)
          else none).map (wire (index o) (symbol (family s) r) (symbol (family s) c))).sum := by
    induction u with
    | nil => rfl
    | cons t u ih =>
      rw [List.map_cons,List.sum_cons,matchArrow ev o hr hc t (hu t (by simp)),
        ih (fun a h => hu a (by simp [h])),List.filterMap_cons]
      split <;> simp
  exact aux _ (fun _ h => h)

/-- Matching a signed face against a row, including the position offset. -/
def test (p : Position) (r : Nat) (u : Slot) : Int :=
  if u.1 = r ∧ p = (if u.2 then .prior else .same) then 1 else 0

def cellValue (p : Position) (r c : Nat) (x : Cell) : Int :=
  if x.name = c then evaluate (test p r) (x.bd.map readFace) else 0

def value (p : Position) (r c : Nat) (xs : Site) : Int := (xs.map (cellValue p r c)).sum

def wires (o : Object) (prev : Bool) (xs : Site) : List Wire :=
  xs.flatMap fun x =>
    x.bd.filterMap fun t =>
      if t.prev == prev then some (index o,x.name,t.name,t.neg) else none

theorem fromFaces (k : Nat) (o : Object) (prev : Bool) (r c : Nat) (xs : Site) :
    ((wires o prev xs).map (wire k r c)).sum =
      if index o = k then value (if prev then .prior else .same) r c xs else 0 := by
  induction xs with
  | nil => simp [wires,value]
  | cons x xs ih =>
    simp only [wires,List.flatMap_cons,List.map_append,List.sum_append] at ih ⊢
    rw [ih]
    simp only [value,List.map_cons,List.sum_cons,cellValue,evaluate]
    generalize x.bd = l
    induction l with
    | nil => split <;> simp
    | cons t l h =>
      simp only [List.filterMap_cons,List.map_cons,List.sum_cons]
      cases prev <;> cases ht : t.prev <;>
        by_cases e : index o = k <;> by_cases d : x.name = c <;> by_cases a : t.name = r <;>
        simp [e,d,a,wire,test,readFace,ht,Int.add_assoc] at h ⊢ <;> omega

theorem named (obj : Object) (f : Family) (a : Nat) (t : ColumnModels.Place) (prev : Bool)
    (r c : Nat) :
    ((ColumnModels.faces f a t prev).map (wire (index obj) r c)).sum =
      value (if prev then .prior else .same) r c (model f a t obj) := by
  change ((ColumnModels.objects.flatMap (fun o => wires o prev (model f a t o))).map
    (wire (index obj) r c)).sum = _
  simp only [ColumnModels.objects,List.flatMap_cons,List.flatMap_nil,List.map_append,
    List.sum_append,fromFaces]
  cases obj <;> simp [index]

theorem distant (r c : Nat) (xs : Site) : value .far r c xs = 0 := by
  have z (u : Slot) : test .far r u = 0 := by
    cases h : u.2 <;> simp [test,h]
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [value,List.map_cons,List.sum_cons] at ih ⊢
    rw [ih,Int.add_zero]
    unfold cellValue
    split
    · unfold evaluate
      generalize x.bd.map readFace = l
      induction l with
      | nil => rfl
      | cons t l h => rw [List.map_cons,List.sum_cons,h,z,Int.zero_mul,Int.zero_add]
    · rfl

theorem sum_perm {α : Type} {u v : List α} (p : u.Perm v) (f : α → Int) :
    (u.map f).sum = (v.map f).sum := by
  simpa only [evaluate,List.map_map,Function.comp_def,Int.mul_one] using
    evaluate_perm (p.map fun t => (t,1)) f

/-- Every live differential entry equals the sum over actual cells and signed faces.
Both source and target use the names of the dictionary for this family. -/
theorem matrix_object (o : Object) (ev : Evidence) (am : AllModels) {s : St} {i j r c : Nat}
    (hr : Live s (index o) i r) (hc : Live s (index o) j c) :
    matrix (tables s) (period s) (positions s) (op o) i j r c =
      value (rowType i j) (symbol (family s) r) (symbol (family s) c)
        (model (family s) (residue s) (atPos s j) o) := by
  rw [fromArrows ev o hr hc,sum_perm (am s i j hr.1 hc.1).2.1]
  cases rowType i j
  · exact named o _ _ _ false _ _
  · exact named o _ _ _ true _ _
  · exact (distant ..).symm

theorem matrix_entry (ev : Evidence) (am : AllModels) {s : St} {i j r c : Nat}
    (hr : Live s 1 i r) (hc : Live s 1 j c) :
    sourceCode s i j r c =
      value (rowType i j) (symbol (family s) r) (symbol (family s) c)
        (model (family s) (residue s) (atPos s j) .raw) :=
  matrix_object .raw ev am hr hc

/-- Old names fit in the two decimal digits left by the horizontal
prefix. This also applies to the old predecessor faces. -/
def Short (x : Cell) := x.name < 100 ∧ ∀ t ∈ x.bd, t.name < 100

private theorem by_case {α : Type} {P : α → Prop} {a : Prop} [Decidable a]
    {l r : List α} :
    (∀ x ∈ (if a then l else r), P x) ↔
      ((a → ∀ x ∈ l, P x) ∧ (¬a → ∀ x ∈ r, P x)) := by
  by_cases h : a <;> simp [h]

open ColumnModels in
theorem short_input (f : Family) (a : Nat) (t : Place) :
    ∀ x ∈ start f a t, Short x := by
  cases f <;> simp only [start,stateA,stateB,stateC,singleD,singleE,singleG,
    by_case,List.forall_mem_append,List.forall_mem_cons,
    Short,vertex,fill,relation,pos,neg] <;> simp +decide

theorem short_lane {xs : Site} {v : ConeCodes.Lane} {x : Address Cell}
    (hx : x ∈ lane xs v) : x.old ∈ xs := by
  obtain ⟨h,_,h'⟩ := List.mem_flatMap.mp hx
  obtain ⟨c,hc,rfl⟩ := List.mem_map.mp h'
  exact (List.mem_filter.mp hc).1

theorem short_coordinate {s : St} {i : Nat} {x : Address Cell}
    (hx : x ∈ coordinates s i) : Short x.old := by
  apply short_input (family s) (residue s) (atPos s i)
  unfold coordinates at hx
  split at hx
  · exact short_lane hx
  · obtain ⟨v,_,hv⟩ := List.mem_flatMap.mp hx
    exact short_lane hv

theorem short_term {x : Address Cell} (hx : Short x.old) :
    ∀ t ∈ terms x, t.1.old.1 < 100 := by
  simp only [terms,normal,faces,List.forall_mem_append,List.forall_mem_map,oldFace,bitFace,
    source,readFace]
  refine ⟨⟨?_,hx.2⟩,fun _ _ => hx.1⟩
  unfold baseFace
  split <;> simp [hx.1]

/-- Recover the horizontal mask from the named coordinate, before or
after the optional vertical prefix. This does not parse a table code. -/
def plane (n : Nat) : Mask := ⟨(n/100%10-1)%8,by omega⟩

def rename (b : Bool) (n : Nat) :=
  1000 * rows b (n/1000) + ColumnModels.hor (rows b (plane n).val) (n%100)

theorem numbered (x : Address Slot) :
    encoded x = 1000 * ConeCodes.mask x.v + 100 * (x.h.val+1) + x.old.1 := by
  rcases x with ⟨a,h,v⟩
  cases v <;> simp [encoded,ConeCodes.mask,ColumnModels.hor,ColumnModels.ver,Nat.add_assoc]

theorem decode {x : Address Slot} (hx : x.old.1 < 100) :
    plane (encoded x) = x.h ∧ rename false (encoded x) = encoded x ∧
    ∀ b, rename b (encoded x) = encoded (mirror b x) := by
  have p : plane (encoded x) = x.h := by
    apply Fin.ext
    rw [numbered]
    dsimp only [plane]
    omega
  have e (b : Bool) : rename b (encoded x) = encoded (mirror b x) := by
    rw [rename,p,numbered,numbered,ColumnModels.hor]
    dsimp only [mirror,reflect]
    rw [(side_rule b x.v).1, ← Nat.add_assoc,
      show (1000 * ConeCodes.mask x.v + 100 * (x.h.val+1) + x.old.1)/1000 =
        ConeCodes.mask x.v by omega]
    omega
  exact ⟨p,e false,e⟩

def Good (n : Nat) := ∃ x : Address Slot, x.old.1 < 100 ∧ encoded x = n

theorem undo (b : Bool) {n : Nat} (h : Good n) : rename b (rename b n) = n := by
  obtain ⟨x,hx,rfl⟩ := h
  rw [(decode hx).2.2, (decode (x:=mirror b x) hx).2.2]
  have e : mirror b (mirror b x) = x := by
    rcases x with ⟨a,k,v⟩
    dsimp only [mirror]
    rw [reflect_comp]
    cases b <;> cases v <;> rfl
  rw [e]

theorem same (b : Bool) {m n : Nat} (hm : Good m) (hn : Good n) :
    rename b m = rename b n ↔ m = n := by
  constructor
  · intro h
    rw [← undo b hm,← undo b hn,h]
  · exact congrArg _

theorem y_name (am : AllModels) {s : St} {i r : Nat} (hr : Live s 1 i r) :
    ∃ x ∈ coordinates s i, encoded (source x) = symbol (family s) r ∧
      label x = r%10 ∧ grade (fun c => c.degree) x = ColumnMaps.degree r := by
  have a := (am s i i hr.1 hr.1).1
  rw [show rowType i i = .same by simp [rowType]] at a
  have h : (1,symbol (family s) r,r/10%10,r%10) ∈
      ColumnModels.names (family s) (residue s) (atPos s i) := by
    exact a.mem_iff.mp (List.mem_map.mpr ⟨r,hr.2.1,by rw [hr.2.2]⟩)
  obtain ⟨o,_,ho⟩ := List.mem_flatMap.mp h
  obtain ⟨c,hc,e⟩ := List.mem_map.mp ho
  simp only [Prod.mk.injEq] at e
  have eo : o = .raw := by
    have eo : index o = 1 := e.1
    cases o <;> first | rfl | contradiction
  subst o
  rw [state_model] at hc
  obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hc
  obtain ⟨n,m,g,_⟩ := model_cell x
  exact ⟨x,hx,n.symm.trans e.2.1,m.symm.trans e.2.2.2,
    g.symm.trans (congrArg Int.ofNat e.2.2.1)⟩

theorem valid_name (am : AllModels) {s : St} {i r : Nat} (hr : Live s 1 i r) :
    Good (symbol (family s) r) := by
  obtain ⟨x,hx,n,_⟩ := y_name am hr
  exact ⟨source x,(short_coordinate hx).1,n⟩

#print axioms matrix_entry
#print axioms y_name
#print axioms decode

end ColumnTransport.Rows
