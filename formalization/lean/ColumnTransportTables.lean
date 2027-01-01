import ColumnTransportRows

/-!
Transport the stored Y arrays. In the target we use the same numerical
indices with translated degrees and reflected names and labels. The
target differential is recomputed from signed faces at the new degrees.
It is not defined by conjugation.
-/

namespace ColumnTransport.Tables
open ColumnModels (family symbol input rowType Position Cell AllModels)
open ColumnActions (Vec Cone Live A)
open ThreeColumnData (positions Evidence)
open ThreeRanks (St)
open Rows (plane rename Good test cellValue value decode sum_perm)

/-- The multiplier at a named Y coordinate. -/
def factor (d : Int) (b : Bool) (n : Nat) := multiplier d b (plane n)

def weight (s : St) (d : Int) (b : Bool) (c : Nat) :=
  factor d b (symbol (family s) c)

/-- Rebuild a source column of the incidence matrix using the shifted
old degree and the increasing bits of the reflected horizontal mask. -/
def shiftedTerms (d : Int) (b : Bool) (x : Address Cell) :=
  normal (x.old.degree+d) (x.old.bd.map readFace) (mirror b (source x))

def shiftedValue (d : Int) (b : Bool) (p : Position) (r c : Nat) (x : Address Cell) :=
  if encoded (mirror b (source x)) = rename b c then
    evaluate (test p (rename b r)) ((shiftedTerms d b x).map pack)
  else 0

private theorem distribute {α : Type} (a : Int) (u : List α) (f : α → Int) :
    a * (u.map f).sum = (u.map (fun x => a * f x)).sum := by
  induction u with
  | nil => simp
  | cons _ _ ih => simp only [List.map_cons,List.sum_cons,Int.mul_add,ih]

private theorem scaled (w : Slot → Int) (l : Chain (Address Slot)) (a : Int) :
    evaluate w ((l.map (scale a)).map pack) = a * evaluate w (l.map pack) := by
  simp only [evaluate,List.map_map,Function.comp_def,scale,pack]
  rw [distribute]
  simp only [Int.mul_left_comm a]

private theorem picked (d : Int) (b : Bool) (p : Position) {r : Nat} (hr : Good r)
    (t : Address Slot × Int) (ht : t.1.old.1 < 100) :
    test p (rename b r) (pack (move d b t)).1 * (pack (move d b t)).2 =
      factor d b r * (test p r (pack t).1 * (pack t).2) := by
  have e : encoded (mirror b t.1) = rename b r ↔ encoded t.1 = r := by
    rw [← (decode ht).2.2]
    exact Rows.same b ⟨_,ht,rfl⟩ hr
  simp only [test,pack,move,e,show (mirror b t.1).old = t.1.old from rfl]
  by_cases h : encoded t.1 = r
  · rw [← h,factor,(decode ht).1,Int.mul_left_comm]
    rfl
  · simp [h]

theorem faces_move (d : Int) (b : Bool) (p : Position) {r : Nat} (hr : Good r)
    {x : Address Cell} (hx : Rows.Short x.old) :
    multiplier d b x.h * evaluate (test p (rename b r)) ((shiftedTerms d b x).map pack) =
      factor d b r * evaluate (test p r) ((terms x).map pack) := by
  have a : ((terms x).map (move d b)).Perm
      ((shiftedTerms d b x).map (scale (multiplier d b x.h))) :=
    basis x.old.degree d b _ (source x)
  rw [← scaled, ← evaluate_perm (a.map pack)]
  simp only [evaluate,List.map_map,Function.comp_def]
  rw [distribute]
  exact congrArg List.sum
    (List.map_congr_left fun t ht => picked d b p hr t (Rows.short_term hx t ht))

theorem cell_move (d : Int) (b : Bool) (p : Position) {r c : Nat}
    (hr : Good r) (hc : Good c) {x : Address Cell} (hx : Rows.Short x.old) :
    factor d b c * shiftedValue d b p r c x =
      factor d b r * cellValue p r c (physical x) := by
  have hs : (source x).old.1 < 100 := hx.1
  have e : encoded (mirror b (source x)) = rename b c ↔ encoded (source x) = c := by
    rw [← (decode hs).2.2]
    exact Rows.same b ⟨_,hs,rfl⟩ hc
  obtain ⟨n,_,_,bd⟩ := model_cell x
  simp only [shiftedValue,cellValue,n,e,bd]
  split
  · next h =>
    rw [← h,factor,(decode hs).1]
    exact faces_move d b p hr hx
  · simp

/-- Read the entire signed entry. The old numerical indices now name the
reflected cells. Outside the live Y addresses use zero padding. -/
local instance (s : St) (o i c : Nat) : Decidable (Live s o i c) := by
  unfold Live
  infer_instance

def recompute (s : St) (d : Int) (b : Bool) : ColumnActions.Arr := fun i j r c =>
  if Live s 1 i r ∧ Live s 1 j c then
    ((coordinates s j).map
      (shiftedValue d b (rowType i j) (symbol (family s) r) (symbol (family s) c))).sum
  else 0

theorem target_entry (ev : Evidence) (am : AllModels) {s : St} {i j r c : Nat}
    (hr : Live s 1 i r) (hc : Live s 1 j c) (d : Nat) (b : Bool) :
    recompute s d b i j r c =
      value (rowType i j) (rename b (symbol (family s) r)) (rename b (symbol (family s) c))
        (operation s ((input s j).map (shifted d b))) := by
  rw [recompute,ite_eq_left ⟨hr,hc⟩,value, ← sum_perm (state_transport ev am hc.1 d b),
    List.map_map]
  apply congrArg List.sum
  apply List.map_congr_left
  intro x _
  obtain ⟨n,_,_,bd⟩ := model_cell (shiftedAddress d b x)
  simp only [Function.comp_apply,cellValue,n,bd]
  simp only [terms,shiftedAddress,shifted,Int.natCast_add]
  rfl

theorem entry_move (ev : Evidence) (am : AllModels) {s : St} {i j : Nat}
    (hi : i < positions s) (hj : j < positions s) (d : Int) (b : Bool) (r c : Nat) :
    weight s d b c * recompute s d b i j r c =
      weight s d b r * Rows.sourceCode s i j r c := by
  rw [recompute]
  split
  · next live =>
    obtain ⟨hr,hc⟩ := live
    rw [Rows.matrix_entry ev am hr hc,state_model,value,List.map_map,distribute,distribute]
    apply congrArg List.sum
    apply List.map_congr_left
    intro x hx
    exact cell_move d b _ (Rows.valid_name am hr) (Rows.valid_name am hc)
      (Rows.short_coordinate hx)
  · next inactive =>
    have zero : Rows.sourceCode s i j r c = 0 := by
      apply Classical.byContradiction
      intro ne
      obtain ⟨rr,cc,row,col,_⟩ := ColumnTables.supported
        (ThreeColumnData.specialize ev s) rfl hi hj (x:=.Y) (r:=r) (c:=c) ne
      exact inactive ⟨⟨hi,row,rr⟩,⟨hj,col,cc⟩⟩
    simp [zero]

def transport (s : St) (d : Int) (b : Bool) (v : Vec) : Vec :=
  ⟨fun i c => weight s d b c * v.val i c⟩

def differential (s : St) (d : Int) (b : Bool) :=
  ColumnActions.act (positions s) (recompute s d b)

theorem inverse (s : St) (d : Int) (b : Bool) (v : Vec) :
    transport s d b (transport s d b v) = v := by
  apply ColumnActions.ext
  intro i c
  simp only [transport,weight,factor,multiplier,← Int.mul_assoc,sign_sq,Int.one_mul]

theorem additive (s : St) (d : Int) (b : Bool) :
    ColumnMaps.Additive (transport s d b) := by
  intro u v
  apply ColumnActions.ext
  intro i c
  simp only [transport,ColumnActions.val_add,Int.mul_add]

theorem negative (s : St) (d : Int) (b : Bool) (v : Vec) :
    transport s d b (-v) = -transport s d b v := by
  apply ColumnActions.ext
  intro i c
  simp only [transport,ColumnActions.val_neg,Int.mul_neg]

/-- Equality on arbitrary padded Y vectors, with no cycle, support,
or degree hypothesis on the vector. -/
theorem commuting (ev : Evidence) (am : AllModels) (s : St) (d : Int) (b : Bool)
    (v : Vec) :
    differential s d b (transport s d b v) = transport s d b (A s .Y v) := by
  apply ColumnActions.ext
  intro i r
  dsimp only [differential,transport,ColumnActions.A,ColumnActions.maps,ColumnActions.act]
  split
  · next hi =>
    rw [ColumnActions.sum,ColumnActions.sum,ColumnActions.times_sum]
    simp only [ColumnActions.times_sum]
    apply MarkedGap.isum_congr
    intro j hj
    apply MarkedGap.isum_congr
    intro c _
    rw [Int.mul_left_comm,← Int.mul_assoc,entry_move ev am hi hj,Int.mul_assoc]
    rfl
  · simp

/-- External cones in the split families. The lane swap changes which
copy a term belongs to. Its sign still depends only on the horizontal mask. -/
def cones (s : St) (d : Int) (b : Bool) (u : Cone) : Cone :=
  let t := transport s d b
  if b then ⟨t u.base,t u.right,t u.left⟩ else ⟨t u.base,t u.left,t u.right⟩

def coneBoundary (s : St) (d : Int) (b : Bool) (u : Cone) : Cone :=
  let f := differential s d b
  ⟨f u.base + u.left + u.right,-f u.left,-f u.right⟩

theorem cone_inverse (s : St) (d : Int) (b : Bool) (u : Cone) :
    cones s d b (cones s d b u) = u := by
  cases b <;> simp [cones,inverse]

theorem cone_add (s : St) (d : Int) (b : Bool) :
    ColumnMaps.Additive (cones s d b) := by
  intro u v
  cases b <;> apply ColumnActions.cone_ext <;>
    simp only [cones,Bool.false_eq_true,↓reduceIte,ColumnActions.plus_base,
      ColumnActions.plus_left,ColumnActions.plus_right,additive s d _ _ _]

theorem cone_commuting (ev : Evidence) (am : AllModels) (s : St) (d : Int) (b : Bool)
    (u : Cone) :
    coneBoundary s d b (cones s d b u) =
      cones s d b (ColumnActions.boundary s .Y u) := by
  cases b <;> apply ColumnActions.cone_ext <;>
    simp only [cones,coneBoundary,ColumnActions.boundary,Bool.false_eq_true,↓reduceIte,
      commuting ev am,negative,additive s d _ _ _]
  apply ColumnActions.ext
  intro i c
  simp only [ColumnActions.val_add]
  omega

/-! Basis check for the target arrays. The same numeric index is used in
both vectors. Its interpretation changes on all three metadata fields. -/

abbrev Key := Nat × Nat × Nat

def key (x : Cell) : Key := (x.name,x.degree,x.mask)
def codeKey (s : St) (c : Nat) : Key := (symbol (family s) c,c/10%10,c%10)
def newKey (d : Nat) (b : Bool) (x : Key) : Key := (rename b x.1,x.2.1+d,rows b x.2.2)
def codes (s : St) (i : Nat) := (ColumnActions.cell s i).filter (fun c => c/10000 == 1)

private def getY (t : ColumnModels.Basis) : Option Key :=
  if t.1 = 1 then some t.2 else none

private theorem fields (o : ColumnModels.Object) (l : ColumnModels.Site) :
    ((l.map fun x => (ColumnModels.index o,x.name,x.degree,x.mask)).filterMap getY) =
      if ColumnModels.index o = 1 then l.map key else [] := by
  induction l with
  | nil => simp
  | cons x l ih =>
    rw [List.map_cons,List.filterMap_cons,ih]
    by_cases h : ColumnModels.index o = 1 <;>
      simp only [List.map_cons,getY,h,↓reduceIte,key]

private theorem list_codes (s : St) (i : Nat) :
    (ColumnModels.labels (family s) (ConeCodes.layer s i i)).filterMap getY =
      (codes s i).map (codeKey s) := by
  unfold ColumnModels.labels codes
  unfold ColumnActions.cell ConeCodes.layer
  generalize (ColumnTables.readLayer (ThreeColumnData.tables s) (ThreeColumnData.period s)
    (positions s) i i).cells = l
  induction l with
  | nil => rfl
  | cons x l ih =>
    by_cases h : x/10000 = 1 <;>
      simp only [List.map_cons,List.filterMap_cons,List.filter_cons,beq_iff_eq,ih,getY,
        codeKey,h,↓reduceIte]

theorem source_basis (am : AllModels) {s : St} {i : Nat} (hi : i < positions s) :
    ((codes s i).map (codeKey s)).Perm ((coordinates s i).map (key ∘ physical)) := by
  have p := (am s i i hi hi).1.filterMap getY
  rw [← list_codes,← List.map_map, ← state_model]
  rw [show rowType i i = .same by simp [rowType]] at p
  simp only [ColumnModels.requiredCells,ColumnModels.names,ColumnModels.objects,
    List.flatMap_cons,List.flatMap_nil,List.filterMap_append,List.filterMap_nil,fields] at p
  unfold ConeCodes.layer ColumnModels.atPos
  simpa only [ColumnModels.index,↓reduceIte,List.append_nil,List.nil_append,
    Nat.zero_ne_one,show 2 ≠ 1 by decide,show 3 ≠ 1 by decide,show 4 ≠ 1 by decide] using p

theorem target_basis (ev : Evidence) (am : AllModels) {s : St} {i : Nat}
    (hi : i < positions s) (d : Nat) (b : Bool) :
    ((codes s i).map (newKey d b ∘ codeKey s)).Perm
      ((operation s ((input s i).map (shifted d b))).map key) := by
  rw [← List.map_map]
  refine ((source_basis am hi).map (newKey d b)).trans ?_
  refine List.Perm.trans (List.Perm.of_eq ?_) ((state_transport ev am hi d b).map key)
  rw [List.map_map,List.map_map]
  apply List.map_congr_left
  intro x hx
  obtain ⟨m,g,_⟩ := model_transport d b x
  have e := (decode (x:=source x) (Rows.short_coordinate hx).1).2.2 b
  simp only [Function.comp_apply,newKey,key,m,g,(model_cell x).1,
    (model_cell (shiftedAddress d b x)).1,e]
  rfl

theorem unique_target (am : AllModels) {s : St} {i r c : Nat}
    (hr : Live s 1 i r) (hc : Live s 1 i c) (b : Bool) :
    rename b (symbol (family s) r) = rename b (symbol (family s) c) → r = c := by
  rw [Rows.same b (Rows.valid_name am hr) (Rows.valid_name am hc)]
  exact (ColumnModels.distinct s i).2 _ hr.2.1 _ hc.2.1 (hr.2.2.trans hc.2.2.symm)

#print axioms target_basis
#print axioms unique_target
#print axioms target_entry
#print axioms entry_move
#print axioms commuting
#print axioms cone_commuting
#print axioms cone_inverse

end ColumnTransport.Tables
