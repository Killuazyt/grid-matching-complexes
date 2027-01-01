import ColumnNext

/-!
The other orientation used in Section 6. The horizontal cone coordinates
are first in increasing order. The vertical, if present, precedes all of
them. In this convention the old term has sign (-1)^|H|, and a horizontal
deletion sees its index alone. Uniform translation leaves this formula
unchanged. This file concerns the resulting chain complexes.
-/

namespace ColumnSpace.Cellular
open ColumnActions (Vec A)
open ColumnBranches (Block)
open ColumnMaps (degree Additive)
open ColumnModels (AllModels)
open ColumnTransport (Mask size sign coneSign multiplier)
open ColumnTransport.Vectors (Column incidence differential)
open ConeCodes (Lane part)
open ThreeColumnData (Evidence)
open Step (Appended asVector asColumn)

variable {I : Type}

def translate (r : Int) (X : Space I) : Space I :=
  ⟨fun U q => X.ok U (q-r),fun q => X.d (q-r)⟩

def frontD (X : Space I) (q : Int) (z : V (J I)) : V (J I) := fun (h,v,i) =>
  let old := X.d (oldDegree q h v) (slice z h v)
  let bits := ((List.finRange 8).map fun k => incidence 0 k h * z (k,v,i)).sum
  (if v = .base then z (h,.left,i) + z (h,.right,i) else 0) +
    coneSign v * (sign (size h) * old i + bits)

def front (X : Space I) : Space (J I) := ⟨valid X,frontD X⟩

theorem valid_translate (r : Int) (X : Space I) (U : Nat) (q : Int) (z : V (J I)) :
    (front (translate r X)).ok U q z ↔ (T X).ok U (q-r) z := by
  dsimp only [front,translate,T,valid]
  refine forall_congr' fun h => forall_congr' fun v => ?_
  rw [show oldDegree q h v - r = oldDegree (q-r) h v by unfold oldDegree; omega]

/-- The factor depends on the old matching-size degree. At degree
translation r the two signs are (-1)^(r|H|) and (-1)^((old+r)|H|).
Their product is independent of r, including the case r = -1. -/
def weight (a : Block) (h : Mask) (c : Nat) : Int :=
  sign ((degree c + a.shift) * size h)

theorem product (a : Block) (h : Mask) (c : Nat) (r : Int) :
    multiplier r false h * sign ((degree c + a.shift + r) * size h) =
      weight a h c := by
  unfold multiplier weight
  rw [ite_eq_right (by decide : ¬false = true),Int.add_zero,Int.add_mul,
    ColumnTransport.sign_add,Int.mul_left_comm,ColumnTransport.sign_sq,Int.mul_one]

def cross (a : Block) (z : Appended) : Appended := fun (h,v,i,c) =>
  weight a h c * z (h,v,i,c)

def scale (a : Block) (h : Mask) (x : Vec) : Vec :=
  ⟨fun i c => weight a h c * x.val i c⟩

theorem involution (a : Block) (z : Appended) : cross a (cross a z) = z := by
  funext ⟨h,v,i,c⟩
  simp only [cross,weight,← Int.mul_assoc,ColumnTransport.sign_sq,Int.one_mul]

theorem additive (a : Block) : Additive (cross a) := by
  intro z w
  funext ⟨h,v,i,c⟩
  simp only [cross,at_add,Int.mul_add]

theorem cross_ok {a : Block} {z : Appended} {U : Nat} {q : Int}
    (h : (T (block a)).ok U q z) : (T (block a)).ok U q (cross a z) := by
  intro k v
  have nonzero {i c : Nat} (n : cross a z (k,v,i,c) ≠ 0) : z (k,v,i,c) ≠ 0 :=
    fun e => n (by simp [cross,e])
  refine ⟨⟨fun i c ne => (h k v).1.1 i c (nonzero ne),
    fun i c ne => (h k v).1.2 i c (nonzero ne)⟩,?_⟩
  intro no
  funext ⟨i,c⟩
  have e : z (k,v,i,c) = 0 := congrFun ((h k v).2 no) (i,c)
  simp [slice,cross,e]

theorem old_sign (a : Block) (h : Mask) {c x : Nat}
    (e : degree x + (-1) = degree c) :
    sign (size h) * weight a h x = weight a h c := by
  unfold weight
  rw [← ColumnTransport.sign_neg (size h),← ColumnTransport.sign_add,
    show degree c + a.shift = degree x + a.shift - 1 by omega,
    Int.sub_mul,Int.one_mul]
  congr 1
  omega

theorem old_action (ev : Evidence) (a : Block) (h : Mask) (x : Vec) (i c : Nat) :
    sign (size h) * (A a.st .X (scale a h x)).val i c =
      weight a h c * (A a.st .X x).val i c := by
  simp only [ColumnActions.A,ColumnActions.maps,ColumnActions.act,scale]
  split
  · next hi =>
    simp only [ColumnActions.sum,ColumnActions.times_sum]
    apply MarkedGap.isum_congr
    intro j hj
    apply MarkedGap.isum_congr
    intro t _
    let m := ColumnEncoding.mat a.st .source i j c t
    change sign (size h) * (m * (weight a h t * x.val j t)) =
      weight a h c * (m * x.val j t)
    by_cases n : m = 0
    · simp [n]
    have d := (ColumnTables.supported (ThreeColumnData.specialize ev a.st)
      rfl hi hj (r:=c) (c:=t) (x:=.X) n).2.2.2.2.2
    rw [Int.mul_left_comm m,← Int.mul_assoc,old_sign a h d]
  · simp

theorem bit_sign (a : Block) (c : Nat) (h k : Mask) :
    incidence 0 k h * weight a k c = weight a h c * incidence (degree c + a.shift) k h := by
  let d := degree c + a.shift
  have e := ColumnTransport.Vectors.incidence_move d (-d) false k h
  have f (m : Mask) : multiplier (-d) false m = weight a m c := by
    simp only [multiplier,Bool.false_eq_true,↓reduceIte,Int.add_zero,Int.neg_mul,
      ColumnTransport.sign_neg]
    rfl
  rw [f,f,show d + -d = 0 by omega] at e
  rw [Int.mul_comm]
  exact e.symm

theorem bit_action (a : Block) (z : Column) (h : Mask) (v : Lane) (i c : Nat) :
    ((List.finRange 8).map fun k =>
      incidence 0 k h * (weight a k c * (part (z k) v).val i c)).sum =
    weight a h c * ((List.finRange 8).map fun k =>
      incidence (degree c + a.shift) k h * (part (z k) v).val i c).sum := by
  generalize List.finRange 8 = l
  induction l with
  | nil => simp
  | cons k l ih =>
    rw [List.map_cons,List.map_cons,List.sum_cons,List.sum_cons,Int.mul_add,ih,
      ← Int.mul_assoc,bit_sign,Int.mul_assoc]

/-- The comparison of the two array formulas does not require the input
to be homogeneous. The source formula here uses the actual code degree. -/
theorem front_column (ev : Evidence) (a : Block) (r q : Int) (z : Column) :
    (front (translate r (block a))).d q (cross a (asVector z)) =
      cross a (asVector (differential a.st a.shift z)) := by
  funext ⟨h,v,i,c⟩
  change (if v = .base then weight a h c * (part (z h) .left).val i c +
      weight a h c * (part (z h) .right).val i c else 0) +
    coneSign v * (sign (size h) * (A a.st .X (scale a h (part (z h) v))).val i c +
      ((List.finRange 8).map fun k =>
        incidence 0 k h * (weight a k c * (part (z k) v).val i c)).sum) =
    weight a h c * (part (differential a.st a.shift z h) v).val i c
  rw [old_action ev,bit_action,ColumnTransport.Vectors.differential_part,ColumnActions.val_add]
  cases v <;> simp only [ColumnTransport.Vectors.incoming,
    ColumnActions.boundary,ColumnActions.val_add,ColumnActions.val_neg,coneSign,
    reduceCtorEq,↓reduceIte,part,Int.neg_one_mul,Int.one_mul,Int.mul_add,Int.mul_neg] <;> omega

variable {a : Block} {U : Nat} {q : Int} {z : Appended}

theorem front_chain (ev : Evidence) (r : Int) (h : (T (block a)).ok U (q-r) z) :
    (front (translate r (block a))).d q (cross a z) =
      cross a ((T (block a)).d (q-r) z) := by
  have hz := (Step.array_ok ev a U (q-r) (asColumn z)).mp (by rw [Step.vector_array]; exact h)
  rw [← Step.vector_array z,Step.array_d a hz.2,front_column ev]

theorem back_chain (ev : Evidence) {r : Int}
    (h : (front (translate r (block a))).ok U q z) :
    cross a ((front (translate r (block a))).d q z) =
      (T (block a)).d (q-r) (cross a z) := by
  have e := front_chain ev r (q:=q) (cross_ok ((valid_translate _ _ _ _ _).mp h))
  rw [involution] at e
  rw [e,involution]


/-- Transfer both chain maps and the homotopy with the same change of
basis. The translated comparison is simultaneous at all eight masks. -/
theorem transfer (ev : Evidence) (a : Block) (r : Int) {X : Space I}
    {F : V I → Appended} {G : Appended → V I} {K : Appended → Appended}
    (l : Laws X (T (block a)) F G K) :
    Laws (translate r X) (front (translate r (block a)))
      (cross a ∘ F) (G ∘ cross a) (cross a ∘ K ∘ cross a) := by
  constructor
  · intro x y
    simp only [Function.comp_apply,l.add_F _ _,additive a _ _]
  · intro x y
    simp only [Function.comp_apply,additive a _ _,l.add_G _ _]
  · intro x y
    simp only [Function.comp_apply,additive a _ _,l.add_K _ _]
  · intro U q x hu hx
    exact (valid_translate _ _ _ _ _).mpr (cross_ok (l.map_F hu hx))
  · intro U q v hu hv
    exact l.map_G hu (cross_ok ((valid_translate _ _ _ _ _).mp hv))
  · intro U q v hu hv
    apply (valid_translate _ _ _ _ _).mpr
    rw [show q + 1 - r = q - r + 1 by omega]
    exact cross_ok (l.map_K hu (cross_ok ((valid_translate _ _ _ _ _).mp hv)))
  · intro U q x hu hx
    change (front (translate r (block a))).d q (cross a (F x)) = cross a (F (X.d (q-r) x))
    rw [front_chain ev r (l.map_F hu hx),l.chain_F hu hx]
  · intro U q v hu hv
    change X.d (q-r) (G (cross a v)) = G (cross a ((front (translate r (block a))).d q v))
    rw [back_chain ev hv,l.chain_G hu (cross_ok ((valid_translate _ _ _ _ _).mp hv))]
  · intro U q x hu hx
    simp only [Function.comp_apply,involution,l.inv hu hx]
  · intro U q v hu hv
    have h := cross_ok ((valid_translate _ _ _ _ _).mp hv)
    have hk : (T (block a)).ok U (q+1-r) (K (cross a v)) := by
      rw [show q+1-r = q-r+1 by omega]
      exact l.map_K hu h
    simp only [Function.comp_apply]
    rw [front_chain ev r hk,back_chain ev hv,show q+1-r = q-r+1 by omega,
      ← additive a _ _,← additive a _ _,l.deform hu h,involution]

theorem translated (ev : Evidence) (am : AllModels) (a : Block) (r : Int) :
    Retr (translate r (blocks (ColumnHandoff.step a))) (front (translate r (block a))) :=
  ⟨_,_,_,transfer ev a r (Step.laws ev am a)⟩

theorem cells (ev : Evidence) (am : AllModels) (a : Block) :
    Retr (translate (-1) (blocks (ColumnHandoff.step a)))
      (front (translate (-1) (block a))) :=
  translated ev am a (-1)


theorem translate_good {X : Space I} (h : Good X) (r : Int) : Good (translate r X) := by
  constructor
  · exact fun U q => h.ok_zero U (q-r)
  · exact fun u w => h.ok_add u w
  · exact fun u => h.ok_neg u
  · exact fun e hw u => h.mono e hw u
  · exact fun q => h.d_add (q-r)
  · intro U q z hu hz
    dsimp only [translate]
    rw [show q-1-r = q-r-1 by omega]
    exact h.d_ok hu hz
  · intro U q z hu hz
    dsimp only [translate]
    rw [show q-1-r = q-r-1 by omega]
    exact h.d_sq hu hz

private theorem sum_add (l : List Mask) (f g : Mask → Int) :
    (l.map fun k => f k + g k).sum = (l.map f).sum + (l.map g).sum := by
  induction l with
  | nil => rfl
  | cons k l ih =>
    simp only [List.map_cons,List.sum_cons,ih]
    omega

theorem front_add {X : Space I} (hx : Good X) (q : Int) : Additive ((front X).d q) := by
  intro z w
  funext ⟨h,v,i⟩
  have e : slice (z+w) h v = slice z h v + slice w h v := rfl
  simp only [front,frontD,e,hx.d_add _ _ _,at_add,Int.mul_add,sum_add]
  split <;> omega

theorem front_good (ev : Evidence) (a : Block) (r : Int) :
    Good (front (translate r (block a))) := by
  have b := translate_good (block_good ev a) r
  have m := T_good b
  have t := T_good (block_good ev a)
  refine ⟨m.ok_zero,@m.ok_add,@m.ok_neg,@m.mono,front_add b,?_,?_⟩
  · intro U q z hu hz
    apply (valid_translate _ _ _ _ _).mpr
    have e := back_chain ev hz
    have f := t.d_ok hu (cross_ok ((valid_translate _ _ _ _ _).mp hz))
    rw [← e] at f
    rw [show q-1-r = q-r-1 by omega,← involution a ((front _).d _ _)]
    exact cross_ok f
  · intro U q z hu hz
    have h := cross_ok ((valid_translate _ _ _ _ _).mp hz)
    have f : (T (block a)).ok U (q-1-r) ((T (block a)).d (q-r) (cross a z)) := by
      rw [show q-1-r = q-r-1 by omega]
      exact t.d_ok hu h
    have e := front_chain ev r h
    rw [involution] at e
    rw [e,front_chain ev r f,show q-1-r = q-r-1 by omega,t.d_sq hu h,add_zero (additive a)]


/-- The two complexes and the labelled retraction in the orientation
with the cone coordinates first. The same r translates every degree. -/
theorem next (ev : Evidence) (am : AllModels) (a : Block) (r : Int) :
    Good (translate r (blocks (ColumnHandoff.step a))) ∧
    Good (front (translate r (block a))) ∧
    Retr (translate r (blocks (ColumnHandoff.step a))) (front (translate r (block a))) :=
  ⟨translate_good (blocks_good ev _) r,front_good ev a r,translated ev am a r⟩

#print axioms product
#print axioms front_column
#print axioms front_chain
#print axioms transfer
#print axioms translated
#print axioms cells
#print axioms front_good
#print axioms next
end ColumnSpace.Cellular
