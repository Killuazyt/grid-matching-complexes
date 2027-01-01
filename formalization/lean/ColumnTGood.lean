import ColumnTHorizontal

/-!
Separate the three lanes of the exact column differential. On a side
lane the horizontal differential is negated. The two side terms entering
the base have coefficient one, so the square vanishes there as well.
-/
namespace ColumnSpace
open ColumnTransport (Mask size coneSign)
open ColumnMaps (Additive)
open ConeCodes (Lane raiseBy)
variable {I : Type}

namespace Raw

theorem band_ext {x y : V (J I)} (e : ∀ v, band x v = band y v) : x = y := by
  funext ⟨h,v,i⟩
  exact congrFun (congrFun (e v) h) i

theorem band_add (x y : V (J I)) (v : Lane) :
    band (x+y) v = fun h => band x v h + band y v h := rfl

theorem band_zero (v : Lane) : band (0 : V (J I)) v = fun _ => 0 := rfl

theorem permitted_all {X : Space I} {U : Nat} {q : Int} {z : V (J I)} :
    (T X).ok U q z ↔ ∀ v, permitted X U v (q-raiseBy v) (band z v) := by
  refine ⟨fun hz => permit hz, ?_⟩
  intro hz h v
  rw [old_degree]
  exact hz v h

theorem deletion_mix (q : Int) (z : V (J I)) (h : Mask) (v : Lane) :
    deletion q z h v = scal (coneSign v) (mix (q-raiseBy v) (band z v) h) := by
  funext i
  simp only [deletion,old_degree,scal,mix,coeff,sumV,band]

theorem band_base (X : Space I) (q : Int) (z : V (J I)) :
    band ((T X).d q z) .base =
      fun h => horizontal X q (band z .base) h + band z .left h + band z .right h := by
  funext h
  rw [band,slice_d,coneAt,deletion_mix,horizontal]
  simp only [oldDegree,raiseBy,coneSign,ite_true,Int.natCast_zero,Int.sub_zero,scal_one,band]
  funext i
  simp only [at_add]
  omega

theorem band_side (X : Space I) (q : Int) (z : V (J I))
    {v : Lane} (hv : v ≠ .base) :
    band ((T X).d q z) v = fun h => -horizontal X (q-1) (band z v) h := by
  have a : raiseBy v = 1 := by cases v <;> first | rfl | contradiction
  funext h
  rw [band,slice_d,coneAt,deletion_mix,horizontal]
  simp only [old_degree,a,coneSign,ite_eq_right hv,Int.natCast_one,scal_neg_one,band]
  funext i
  simp only [at_add,at_neg]
  omega

theorem base_ok {X : Space I} (hx : Good X) {U : Nat} {q : Int} {z : V (J I)}
    (hu : valid X U q z) :
    permitted X U .base (q-1) (band ((T X).d q z) .base) := by
  have a : permitted X U .base q (band z .base) := by
    simpa only [raiseBy,Int.natCast_zero,Int.sub_zero] using permit hu .base
  have b : permitted X U .left (q-1) (band z .left) := permit hu .left
  have c : permitted X U .right (q-1) (band z .right) := permit hu .right
  rw [band_base]
  intro h
  have d := horizontal_ok hx a h
  refine ⟨hx.ok_add (hx.ok_add d.1 (b h).1) (c h).1, ?_⟩
  intro hn
  dsimp only
  rw [d.2 hn,(b h).2 (fun l => hn (legal_base l)),(c h).2 (fun r => hn (legal_base r))]
  rfl

theorem deriv_ok {X : Space I} (hx : Good X) {U : Nat} {q : Int} {z : V (J I)}
    (hu : (T X).ok U q z) : (T X).ok U (q-1) ((T X).d q z) := by
  apply permitted_all.mpr
  intro v
  by_cases hv : v = .base
  · subst v
    simpa only [raiseBy,Int.natCast_zero,Int.sub_zero] using base_ok hx hu
  · have a : raiseBy v = 1 := by cases v <;> first | rfl | contradiction
    have b := permit hu v
    rw [a,Int.natCast_one] at b
    rw [a,Int.natCast_one,band_side _ _ _ hv]
    intro h
    have c := horizontal_ok hx b h
    refine ⟨hx.ok_neg c.1,?_⟩
    intro hn
    dsimp only
    rw [c.2 hn]
    rfl

theorem deriv_add {X : Space I} (hx : Good X) (q : Int) : Additive ((T X).d q) := by
  intro u w
  apply band_ext
  intro v
  by_cases hv : v = .base
  · subst v
    simp only [band_add,band_base,horizontal_add hx]
    funext h i
    simp only [at_add]
    omega
  · simp only [band_add,band_side _ _ _ hv,horizontal_add hx]
    funext h i
    simp only [at_add,at_neg]
    omega

theorem deriv_sq {X : Space I} (hx : Good X) {U : Nat} {q : Int} {z : V (J I)}
    (hu : (T X).ok U q z) : (T X).d (q-1) ((T X).d q z) = 0 := by
  apply band_ext
  intro v
  rw [band_zero]
  by_cases hv : v = .base
  · subst v
    have a : permitted X U .base q (band z .base) := by
      simpa only [raiseBy,Int.natCast_zero,Int.sub_zero] using permit hu .base
    rw [band_base,band_base,band_side _ _ _ (by decide : Lane.left ≠ .base),
      band_side _ _ _ (by decide : Lane.right ≠ .base)]
    funext h
    rw [horizontal_add hx,horizontal_add hx,horizontal_sq hx a]
    funext i
    simp only [at_add,at_neg,at_zero]
    omega
  · have a : raiseBy v = 1 := by cases v <;> first | rfl | contradiction
    have b := permit hu v
    rw [a,Int.natCast_one] at b
    rw [band_side _ _ _ hv,band_side _ _ _ hv]
    funext h
    rw [horizontal_neg hx,horizontal_sq hx b]
    rfl

end Raw

theorem T_good {X : Space I} (h : Good X) : Good (T X) := by
  constructor
  · intro U q k v
    exact ⟨h.ok_zero ..,fun _ => rfl⟩
  · intro U q u w hu hw k v
    refine ⟨h.ok_add (hu k v).1 (hw k v).1,?_⟩
    intro hn
    change slice u k v + slice w k v = 0
    rw [(hu k v).2 hn,(hw k v).2 hn]
    rfl
  · intro U q u hu k v
    refine ⟨h.ok_neg (hu k v).1,?_⟩
    intro hn
    change -slice u k v = 0
    rw [(hu k v).2 hn]
    rfl
  · intro U W q u e _ hu k v
    exact ⟨(hu k v).1,fun hn => (hu k v).2 (fun a => hn (Raw.legal_mono e a))⟩
  · exact Raw.deriv_add h
  · intro U q z _ hu
    exact Raw.deriv_ok h hu
  · intro U q z _ hu
    exact Raw.deriv_sq h hu

#print axioms T_good
end ColumnSpace
