import ColumnForget

/-!
At the empty mask every surviving Z generator is in one degree.
Identify the consecutive addresses with an actual free abelian
group of functions Fin (endRank s) → Int. The zero rank case
uses the empty interval and the same maps.
-/

namespace ColumnBlank
open ColumnTables ColumnActions
open ThreeColumnData (positions Evidence)
open ColumnModels (family residue atPos gap lo)
open ThreeRanks (St endRank deg)
open ColumnMaps (Pure degree Additive)
open ConeCodes (layer)

def offset : St → Nat
  | .A k | .B k => lo (k%3)
  | _ => 0

def generator : St → Nat
  | .A _ | .B _ => 20510
  | .J => 20300
  | .U => 20400
  | .E => 20500
  | .G => 20810
  | .D | .C _ => 0

def Window (s : St) (i : Nat) :=
  offset s ≤ i ∧ i < offset s + endRank s

instance (s : St) (i : Nat) : Decidable (Window s i) := by
  unfold Window
  infer_instance

theorem ends (s : St) : offset s + endRank s ≤ positions s := by
  cases s <;> simp [offset,endRank,positions,lo,ThreeRanks.s]
  all_goals split <;> omega

theorem windowAB (k i : Nat) (hi : i < (2*k+1)/3+2) :
    (lo (k%3) ≤ min i 2 ∧ gap (k%3) ≤ min ((2*k+1)/3+2-i-1) 2) ↔
    (lo (k%3) ≤ i ∧ i < lo (k%3) + (ThreeRanks.s k + 1)) := by
  simp only [lo,gap,ThreeRanks.s,beq_iff_eq]
  rcases (show k%3 = 0 ∨ k%3 = 1 ∨ k%3 = 2 by omega) with a|a|a <;> simp [a] <;> omega

theorem answers {s : St} {i : Nat} (hi : i < positions s) :
    wanted (family s) (residue s) (atPos s i) =
      if Window s i then [generator s] else [] := by
  cases s with
  | A k | B k =>
    simp only [family,residue,wanted,Window,offset,endRank,atPos,ColumnModels.place,
      positions,generator]
    simp only [windowAB k i hi]
    rfl
  | C k => cases k <;> simp [family,wanted,singles,Window,offset,endRank]
  | _ =>
    have h : i = 0 := by simp [positions] at hi; exact hi
    subst i
    rfl

theorem liveZ {s : St} {i r : Nat} :
    Live s 2 i r ∧ inside 0 r ↔ Window s i ∧ r = generator s := by
  rw [live_zero]
  by_cases h : i < positions s
  · rw [(blank_matches h h).two, answers h]
    by_cases hw : Window s i <;> simp [h, hw]
  · have hw : ¬Window s i := by
      intro e
      exact h (Nat.lt_of_lt_of_le e.2 (ends s))
    simp [h,hw]

theorem pureZ {s : St} {v : Vec} (hv : Level s 2 0 v) : Pure (deg s) v := by
  intro i r hr
  have a := liveZ.mp (hv i r hr)
  rw [a.2]
  have b : 0 < endRank s := by
    have e := a.1
    unfold Window at e
    omega
  cases s <;> simp [generator,degree,deg,endRank] at b ⊢

theorem zeroZ (h : Evidence) {s : St} {v : Vec} (hv : Level s 2 0 v) : A s .Z v = 0 := by
  apply ext
  intro i r
  apply Classical.byContradiction
  intro hr
  have a := pureZ (maps_level h (x:=.Z) hv) i r hr
  have b := ColumnMaps.acts h s .Z (pureZ hv) i r hr
  simp only [delta] at b
  omega

abbrev Free (n : Nat) := Fin n → Int
abbrev Coordinates (s : St) := Free (endRank s)

instance (n : Nat) : Add (Free n) := ⟨fun v w i => v i + w i⟩
instance (n : Nat) : Zero (Free n) := ⟨fun _ => 0⟩

def readZ (s : St) (v : Vec) : Coordinates s :=
  fun i => v.val (offset s + i.val) (generator s)

def writeZ (s : St) (z : Coordinates s) : Vec := ⟨fun i r =>
  if h : Window s i ∧ r = generator s then z ⟨i - offset s, by
    have e := h.1
    unfold Window at e
    omega⟩ else 0⟩

theorem write_level (s : St) (z : Coordinates s) : Level s 2 0 (writeZ s z) := by
  intro i r hr
  apply liveZ.mpr
  apply Classical.byContradiction
  intro e
  simp [writeZ,e] at hr

theorem write_read {s : St} {v : Vec} (hv : Level s 2 0 v) : writeZ s (readZ s v) = v := by
  apply ext
  intro i r
  simp only [writeZ]
  split
  · next e => simp only [readZ, Nat.add_sub_of_le e.1.1, e.2]
  · next e =>
    exact (show v.val i r = 0 from
      Classical.byContradiction (fun g => e (liveZ.mp (hv i r g)))).symm

theorem read_write (s : St) (z : Coordinates s) : readZ s (writeZ s z) = z := by
  funext i
  have e : Window s (offset s + i.val) ∧ generator s = generator s := by
    simp [Window, i.isLt]
  simp [readZ,writeZ,e]

theorem write_add (s : St) : Additive (writeZ s) := by
  intro x y; apply ext; intro i r
  simp only [writeZ,val_add]
  split
  · rfl
  · simp

theorem read_add (s : St) : Additive (readZ s) := by intro u v; rfl

@[simp] theorem read_zero (s : St) : readZ s 0 = 0 := by rfl

@[simp] theorem write_zero (s : St) : writeZ s 0 = 0 := by
  apply ext; intro i r; simp only [writeZ,val_zero]; split <;> rfl

#print axioms zeroZ

end ColumnBlank
