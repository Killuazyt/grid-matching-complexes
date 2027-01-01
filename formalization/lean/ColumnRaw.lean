import ColumnTransportVectors

/-!
An address in a full column consists of an X code, a horizontal mask
and a vertical lane. The table address consists of a Y code and a lane.
In the direct cases the vertical is already in the Y code. In the split
cases Y records only the horizontal part and the lane is external.
-/

namespace ColumnEncoding
open ColumnActions (Vec Cone A Live Level Allowed)
open ColumnModels (family splitFamily symbol)
open ColumnTransport (Address Mask Legal encoded)
open ColumnTransport.Vectors (Column Supported)
open ColumnMaps (ConePure Additive)
open ThreeRanks (St)
open ThreeColumnData (Evidence)
open ConeCodes (Lane mask part)

abbrev On (s : St) (U : Nat) (z : Column) := Supported s (fun c => c%10) U z

def Raw (s : St) (U : Nat) (u : Cone) : Prop :=
  if splitFamily (family s) then Allowed s 1 U u
  else Level s 1 U u.base ∧ u.left = 0 ∧ u.right = 0

def rawD (s : St) (u : Cone) : Cone :=
  if splitFamily (family s) then ColumnActions.boundary s .Y u
  else ⟨A s .Y u.base,0,0⟩

abbrev Addr := Address Nat
abbrev Port := Lane × Nat

def inner (s : St) (v : Lane) := if splitFamily (family s) then Lane.base else v
def outer (s : St) (v : Lane) := if splitFamily (family s) then v else Lane.base

def tag (s : St) (a : Addr) :=
  encoded ⟨(symbol (family s) a.old,false),a.h,inner s a.v⟩

def Active (s : St) (i : Nat) (a : Addr) :=
  Live s 0 i a.old ∧ a.old%10 &&& a.h.val = 0 ∧ a.h.val &&& mask a.v = 0

def Present (s : St) (i : Nat) (p : Port) :=
  Live s 1 i p.2 ∧ p.2%10 &&& mask p.1 = 0 ∧
    (splitFamily (family s) = false → p.1 = .base)

def Rel (s : St) (i : Nat) (a : Addr) (p : Port) :=
  Active s i a ∧ Present s i p ∧ p.1 = outer s a.v ∧ symbol (family s) p.2 = tag s a

instance (s : St) (i : Nat) (a : Addr) (p : Port) : Decidable (Rel s i a p) := by
  unfold Rel Active Present Live
  infer_instance

def old (z : Column) (i : Nat) (a : Addr) := (part (z a.h) a.v).val i a.old
def packed (u : Cone) (i : Nat) (p : Port) := (part u p.1).val i p.2

def columnOf (f : Nat → Addr → Int) : Column := fun h =>
  let g := fun v => Vec.mk fun i c => f i ⟨c,h,v⟩
  ⟨g .base,g .left,g .right⟩

def coneOf (f : Nat → Port → Int) : Cone :=
  let g := fun v => Vec.mk fun i c => f i (v,c)
  ⟨g .base,g .left,g .right⟩

theorem old_of (f : Nat → Addr → Int) (i : Nat) (a : Addr) : old (columnOf f) i a = f i a := by
  cases a with | mk x h v => cases v <;> rfl

theorem packed_of (f : Nat → Port → Int) (i : Nat) (p : Port) :
    packed (coneOf f) i p = f i p := by
  cases p with | mk v y => cases v <;> rfl

theorem column_ext {z w : Column} (h : ∀ i a, old z i a = old w i a) : z = w := by
  funext k
  apply ConeCodes.parts
  intro v
  exact ColumnActions.ext fun i c => h i ⟨c,k,v⟩

theorem raw_ext {u w : Cone} (h : ∀ i p, packed u i p = packed w i p) : u = w := by
  apply ConeCodes.parts
  intro v
  exact ColumnActions.ext fun i c => h i (v,c)

theorem old_add (z w : Column) (i : Nat) (a : Addr) :
    old (z+w) i a = old z i a + old w i a := by
  rcases a with ⟨x,k,v⟩; cases v <;> rfl

theorem packed_add (u w : Cone) (i : Nat) (p : Port) :
    packed (u+w) i p = packed u i p + packed w i p := by
  rcases p with ⟨v,c⟩; cases v <;> rfl

theorem old_zero (i : Nat) (a : Addr) : old 0 i a = 0 := by
  rcases a with ⟨x,k,v⟩; cases v <;> rfl

theorem packed_zero (i : Nat) (p : Port) : packed 0 i p = 0 := by
  rcases p with ⟨v,c⟩; cases v <;> rfl

def lanes := [Lane.base,.left,.right]

def addresses (s : St) (i : Nat) : List Addr :=
  (ColumnActions.cell s i).flatMap fun c =>
    (List.finRange 8).flatMap fun h => lanes.map fun v => ⟨c,h,v⟩

def ports (s : St) (i : Nat) : List Port :=
  (ColumnActions.cell s i).flatMap fun y => lanes.map fun v => (v,y)

def locate (s : St) (i : Nat) (a : Addr) :=
  (ports s i).find? fun p => decide (Rel s i a p)

def parse (s : St) (i : Nat) (p : Port) :=
  (addresses s i).find? fun a => decide (Rel s i a p)

def enc (s : St) (z : Column) : Cone := coneOf fun i p =>
  match parse s i p with
  | none => 0
  | some a => old z i a

def dec (s : St) (u : Cone) : Column := columnOf fun i a =>
  match locate s i a with
  | none => 0
  | some p => packed u i p

theorem enc_add (s : St) : Additive (enc s) := by
  intro z w
  apply raw_ext
  intro i p
  rw [packed_add]
  simp only [enc,packed_of]
  cases parse s i p <;> simp [old_add]

theorem dec_add (s : St) : Additive (dec s) := by
  intro u w
  apply column_ext
  intro i a
  rw [old_add]
  simp only [dec,old_of]
  cases locate s i a <;> simp [packed_add]

theorem enc_zero (s : St) : enc s 0 = 0 := by
  apply raw_ext
  intro i p
  rw [enc,packed_of,packed_zero]
  cases parse s i p <;> simp [old_zero]

theorem dec_zero (s : St) : dec s 0 = 0 := by
  apply column_ext
  intro i a
  rw [dec,old_of,old_zero]
  cases locate s i a <;> simp [packed_zero]

theorem rawD_level (ev : Evidence) {s : St} {U : Nat} {u : Cone}
    (h : Raw s U u) : Raw s U (rawD s u) := by
  unfold Raw rawD at *
  split at h <;> simp only [*] at *
  · exact ColumnActions.boundary_level ev .Y rfl h
  · exact ⟨ColumnActions.maps_level ev (x:=.Y) h.1,rfl,rfl⟩

theorem rawD_degree (ev : Evidence) {s : St} {q : Int} {u : Cone}
    (h : ConePure q u) : ConePure (q-1) (rawD s u) := by
  unfold rawD
  split
  · exact ColumnMaps.bd_grade ev s .Y rfl h
  · exact ⟨ColumnMaps.acts ev s .Y h.1,by simp [ColumnMaps.Pure],by simp [ColumnMaps.Pure]⟩

theorem rawD_add (s : St) : Additive (rawD s) := by
  intro u w
  unfold rawD
  split
  · exact ColumnMaps.bdy_add s .Y u w
  · apply ColumnActions.cone_ext
    · exact ColumnActions.preserve_sum s .Y u.base w.base
    · rfl
    · rfl

theorem rawD_zero (s : St) : rawD s 0 = 0 := by
  have h := rawD_add s 0 0
  apply raw_ext
  intro i p
  have e := congrArg (fun u => packed u i p) h
  change packed (rawD s 0) i p = packed (rawD s 0 + rawD s 0) i p at e
  rw [packed_add] at e
  rw [packed_zero]
  omega

#print axioms enc_add
#print axioms dec_add
end ColumnEncoding
