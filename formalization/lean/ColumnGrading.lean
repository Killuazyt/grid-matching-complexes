import ColumnMaps

/-! The homological shifts of the maps are checked in the
matching-size grading, with the differential lowering degree. -/

namespace ColumnMaps
open ColumnTables ColumnActions ConeCodes
open ThreeRanks (St)
open ThreeColumnData (Evidence specialize)
open MarkedGap (isum_congr)
open ColumnModels (family)
open Role

def degree (r : Nat) : Int := ↑(r/10%10)

def Pure (q : Int) (v : Vec) := ∀ i r, v.val i r ≠ 0 → degree r = q

def ConePure (q : Int) (u : Cone) :=
  Pure q u.base ∧ Pure (q-1) u.left ∧ Pure (q-1) u.right

theorem pure_neg {q : Int} {v : Vec} (h : Pure q v) : Pure q (-v) := by
  intro i r hr
  exact h i r (fun e => hr (by simp [e]))

theorem pure_add {q : Int} {v w : Vec} (h : Pure q v) (g : Pure q w) : Pure q (v+w) := by
  intro i r hr
  by_cases e : v.val i r = 0
  · exact g i r (by simpa [e] using hr)
  · exact h i r e

theorem acts (h : Evidence) (s : St) (x : Role) {q : Int} {v : Vec} (hv : Pure q v) :
    Pure (q + delta x) (A s x v) := by
  intro i r hr
  apply Classical.byContradiction
  intro falseDegree
  apply hr
  simp only [A, maps, act]
  split
  · next hi =>
    rw [← zeros]
    apply isum_congr
    intro j hj
    rw [← zeros]
    apply isum_congr
    intro c _
    by_cases a : v.val j c = 0
    · simp [a]
    by_cases b : matrix (ThreeColumnData.tables s) (ThreeColumnData.period s) (ThreeColumnData.positions s) x i j r c = 0
    · simp [b]
    have e := (supported (specialize h s) rfl hi hj b).2.2.2.2.2
    apply False.elim
    apply falseDegree
    rw [← hv j c a]
    exact e.symm
  · rfl

theorem pure_part {q : Int} {u : Cone} :
    ConePure q u ↔ ∀ a, Pure (q - ↑(raiseBy a)) (part u a) := by
  constructor
  · rintro ⟨a,b,c⟩ t
    cases t
    · simpa [part,raiseBy]
    · exact b
    · exact c
  · intro h
    exact ⟨by simpa [part,raiseBy] using h .base,h .left,h .right⟩

theorem unpack_grade (s : St) {q : Int} {v : Vec} (hv : Pure q v) :
    ConePure q (unpack s v) := by
  apply pure_part.mpr
  intro a
  rw [piece]
  intro i z hz
  cases hp : encode (family s) a z with
  | none => simp [extract,hp] at hz
  | some k =>
    obtain ⟨hk,he,he'⟩ := encoding hp
    subst a z
    rw [extract_at hk] at hz
    have h := hv i k.w hz
    have e := (key_rule _ _ hk).2.2.2.2.2.2
    unfold degree at *
    omega

theorem pack_grade (s : St) {q : Int} {u : Cone} (hu : ConePure q u) :
    Pure q (pack s u) := by
  intro i w hw
  cases hp : parse (family s) w with
  | none => simp [pack,hp] at hw
  | some k =>
    obtain ⟨hk,he⟩ := parsing hp
    subst w
    rw [pack_at hk] at hw
    have h := pure_part.mp hu k.side i k.z hw
    have e := (key_rule _ _ hk).2.2.2.2.2.2
    unfold degree at *
    omega

theorem lift_grade (h : Evidence) (s : St) (x : Role) (e : delta x = 0)
    {q : Int} {u : Cone} (hu : ConePure q u) : ConePure q (lift s x u) := by
  apply pure_part.mpr
  intro a
  have t := acts h s x (pure_part.mp hu a)
  rw [e,Int.add_zero] at t
  cases a <;> exact t

theorem bd_grade (h : Evidence) (s : St) (x : Role) (e : delta x = -1)
    {q : Int} {u : Cone} (hu : ConePure q u) : ConePure (q-1) (boundary s x u) := by
  have m {a : Int} {v : Vec} (t : Pure a v) : Pure (a-1) (A s x v) := by
    rw [show a-1 = a+delta x by omega]
    exact acts h s x t
  exact ⟨pure_add (pure_add (m hu.1) hu.2.1) hu.2.2,
    pure_neg (m hu.2.1),pure_neg (m hu.2.2)⟩

theorem hom_grade (h : Evidence) (s : St) {q : Int} {u : Cone} (hu : ConePure q u) :
    ConePure (q+1) (hom s u) := by
  refine ⟨acts h s K hu.1,?_,?_⟩ <;> rw [show q+1-1 = q-1+1 by omega]
  · exact pure_neg (acts h s K hu.2.1)
  · exact pure_neg (acts h s K hu.2.2)

theorem section_grade (h : Evidence) (s : St) {q : Int} {v : Vec} (hv : Pure q v) :
    ConePure q (sectionMap s v) := by
  have t := acts h s M hv
  rw [show delta M = 0 from rfl,Int.add_zero] at t
  exact lift_grade h s J rfl (unpack_grade s t)

theorem projection_grade (h : Evidence) (s : St) {q : Int} {u : Cone} (hu : ConePure q u) :
    Pure q (projection s u) := by
  have t := acts h s I (pack_grade s (lift_grade h s Q rfl hu))
  rw [show delta I = 0 from rfl,Int.add_zero] at t
  exact t

def Graded : Prop :=
  (∀ (s : St) (x : Role) (q : Int) (v : Vec), Pure q v → Pure (q + delta x) (A s x v)) ∧
  (∀ (s : St) (q : Int) (v : Vec), Pure q v → ConePure q (sectionMap s v)) ∧
  ∀ (s : St) (q : Int) (u : Cone), ConePure q u →
    Pure q (projection s u) ∧ ConePure (q-1) (boundary s Y u) ∧ ConePure (q+1) (hom s u)

theorem graded (h : Evidence) : Graded := by
  exact ⟨fun s x _ _ => acts h s x, fun s _ _ => section_grade h s,
    fun s _ _ hu => ⟨projection_grade h s hu,bd_grade h s Y rfl hu,hom_grade h s hu⟩⟩

#print axioms graded
end ColumnMaps
