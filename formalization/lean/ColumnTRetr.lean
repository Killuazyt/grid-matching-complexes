import ColumnTGood

/-!
Lift the two chain maps component by component and negate the
homotopy on each vertical cone. The lifted maps have no sublevel
or degree parameter. They work on all valid chains simultaneously.
-/
namespace ColumnSpace
open ColumnTransport (Mask size)
open ColumnMaps (Additive)
open ConeCodes (Lane raiseBy)
variable {I L : Type}

namespace Raw
variable {X : Space I} {Y : Space L}
variable {F : V I → V L} {G : V L → V I} {K : V L → V L}

def along (f : V I → V L) (z : V (J I)) : V (J L) :=
  fun (h,v,i) => f (slice z h v) i

def signed (k : V L → V L) (z : V (J L)) : V (J L) :=
  fun (h,v,i) => if v = .base then k (slice z h v) i else -k (slice z h v) i

theorem along_at (f : V I → V L) (z : V (J I)) (v : Lane) :
    band (along f z) v = fun h => f (band z v h) := rfl

theorem signed_base (k : V L → V L) (z : V (J L)) :
    band (signed k z) .base = fun h => k (band z .base h) := rfl

theorem signed_side (k : V L → V L) (z : V (J L)) {v : Lane} (hv : v ≠ .base) :
    band (signed k z) v = fun h => -k (band z v h) := by
  funext h i
  simp only [band,slice,signed,hv,↓reduceIte,at_neg]

theorem along_add (hf : Additive F) : Additive (along F) := by
  intro u v
  apply band_ext
  intro a
  simp only [along_at,band_add,hf _ _]

theorem signed_add (hk : Additive K) : Additive (signed K) := by
  intro u v
  apply band_ext
  intro a
  by_cases h : a = .base
  · subst a
    simp only [signed_base,band_add,hk _ _]
  · simp only [signed_side _ _ h,band_add,hk _ _]
    funext x i
    simp only [at_neg,at_add]
    omega

theorem along_ok (hf : Additive F)
    (mf : ∀ {U q u}, U < 8 → X.ok U q u → Y.ok U q (F u))
    {U : Nat} {q : Int} {z : V (J I)} (hz : (T X).ok U q z) :
    (T Y).ok U q (along F z) := by
  intro h v
  refine ⟨mf (by omega) (hz h v).1,?_⟩
  intro bad
  change F (slice z h v) = 0
  rw [(hz h v).2 bad,add_zero hf]

theorem signed_ok (hy : Good Y) (l : Laws X Y F G K)
    {U : Nat} {q : Int} {z : V (J L)} (hz : (T Y).ok U q z) :
    (T Y).ok U (q+1) (signed K z) := by
  intro h v
  have k := l.map_K (by omega : 7-h.val < 8) (hz h v).1
  rw [show oldDegree (q+1) h v = oldDegree q h v+1 by unfold oldDegree; omega]
  have w : ¬legal U h v → K (band z v h) = 0 := by
    intro bad
    rw [band,(hz h v).2 bad,add_zero l.add_K]
  change Y.ok _ _ (band (signed K z) v h) ∧ (¬legal U h v → band (signed K z) v h = 0)
  by_cases e : v = .base
  · subst v
    rw [signed_base]
    exact ⟨k,w⟩
  · rw [signed_side _ _ e]
    refine ⟨hy.ok_neg k,?_⟩
    intro bad
    dsimp only
    rw [w bad]
    rfl

theorem horizontal_chain (hf : Additive F)
    (cf : ∀ {U q u}, U < 8 → X.ok U q u → Y.d q (F u) = F (X.d q u))
    {U : Nat} {q : Int} {u : Band I} {v : Lane} (hu : permitted X U v q u)
    (h : Mask) : horizontal Y q (fun k => F (u k)) h = F (horizontal X q u h) := by
  rw [horizontal,horizontal,hf,mix_map hf,cf (by omega : 7-h.val < 8) (hu h).1]

theorem along_chain (hf : Additive F)
    (cf : ∀ {U q u}, U < 8 → X.ok U q u → Y.d q (F u) = F (X.d q u))
    {U : Nat} {q : Int} {z : V (J I)} (hz : (T X).ok U q z) :
    (T Y).d q (along F z) = along F ((T X).d q z) := by
  apply band_ext
  intro v
  by_cases e : v = .base
  · subst v
    have p : permitted X U .base q (band z .base) := by
      simpa only [raiseBy,Int.natCast_zero,Int.sub_zero] using permit hz .base
    simp only [band_base,along_at,horizontal_chain hf cf p,hf _ _]
  · have p := permit hz v
    have a : raiseBy v = 1 := by cases v <;> first | rfl | contradiction
    rw [a,Int.natCast_one] at p
    simp only [band_side _ _ _ e,along_at,horizontal_chain hf cf p,add_neg hf]

theorem horizontal_deform (l : Laws X Y F G K)
    {U : Nat} {q : Int} {u : Band L} {v : Lane} (hu : permitted Y U v q u)
    (h : Mask) :
    F (G (u h)) + horizontal Y (q+1) (fun k => K (u k)) h +
      K (horizontal Y q u h) = u h := by
  have a := l.deform (by omega : 7-h.val < 8) (hu h).1
  rw [horizontal,horizontal,l.add_K,mix_map l.add_K,mix_succ]
  rw [show q+1-size h = q-size h+1 by omega]
  funext i
  have b := congrFun a i
  simp only [at_add,at_neg] at b ⊢
  omega

theorem along_inv (l : Laws X Y F G K)
    {U : Nat} {q : Int} {z : V (J I)} (hz : (T X).ok U q z) :
    along G (along F z) = z := by
  apply band_ext
  intro v
  funext h
  exact l.inv (by omega : 7-h.val < 8) (hz h v).1

theorem along_deform (hy : Good Y) (l : Laws X Y F G K)
    {U : Nat} {q : Int} {z : V (J L)} (hz : (T Y).ok U q z) :
    along F (along G z) + (T Y).d (q+1) (signed K z) + signed K ((T Y).d q z) = z := by
  apply band_ext
  intro v
  by_cases e : v = .base
  · subst v
    have p : permitted Y U .base q (band z .base) := by
      simpa only [raiseBy,Int.natCast_zero,Int.sub_zero] using permit hz .base
    simp only [band_add,along_at,band_base,signed_base,
        signed_side _ _ (by decide : Lane.left ≠ .base),
        signed_side _ _ (by decide : Lane.right ≠ .base),l.add_K _ _]
    funext h i
    have a := congrFun (horizontal_deform l p h) i
    simp only [at_add,at_neg] at a ⊢
    omega
  · have p := permit hz v
    have a : raiseBy v = 1 := by cases v <;> first | rfl | contradiction
    rw [a,Int.natCast_one] at p
    simp only [band_add,along_at,band_side _ _ _ e,signed_side _ _ e,
      horizontal_neg hy,add_neg l.add_K]
    funext h i
    have k := congrFun (horizontal_deform l p h) i
    simp only [at_add,at_neg,Int.add_sub_cancel,Int.sub_add_cancel] at k ⊢
    omega

theorem along_laws (hy : Good Y) (l : Laws X Y F G K) :
    Laws (T X) (T Y) (along F) (along G) (signed K) := by
  refine ⟨along_add l.add_F,along_add l.add_G,signed_add l.add_K,?_,?_,?_,?_,?_,?_,?_⟩
  · intro _ _ _ _ hz
    exact along_ok l.add_F l.map_F hz
  · intro _ _ _ _ hz
    exact along_ok l.add_G l.map_G hz
  · intro _ _ _ _ hz
    exact signed_ok hy l hz
  · intro _ _ _ _ hz
    exact along_chain l.add_F l.chain_F hz
  · intro _ _ _ _ hz
    exact along_chain l.add_G l.chain_G hz
  · intro _ _ _ _ hz
    exact along_inv l hz
  · intro _ _ _ _ hz
    exact along_deform hy l hz

end Raw

theorem T_retr {X : Space I} {Y : Space L} (hy : Good Y) (h : Retr X Y) :
    Retr (T X) (T Y) := by
  obtain ⟨F,G,K,l⟩ := h
  exact ⟨_,_,_,Raw.along_laws hy l⟩

#print axioms Raw.along_laws
#print axioms T_retr
end ColumnSpace
