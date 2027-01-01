import ColumnList

/-!
Integer arrays, with mask and degree restrictions. All maps are defined
on ambient arrays. Equations involving a homotopy apply on valid chains.
The same maps work for all eight sublevels at once.
-/
namespace ColumnSpace
open ColumnMaps (Additive)

abbrev V (I : Type) := I → Int

variable {I J L : Type}
instance : Zero (V I) := ⟨fun _ => 0⟩
instance : Add (V I) := ⟨fun u v i => u i + v i⟩
instance : Neg (V I) := ⟨fun u i => -u i⟩
@[simp] theorem at_zero (i : I) : (0 : V I) i = 0 := rfl
@[simp] theorem at_add (u v : V I) (i : I) : (u+v) i = u i + v i := rfl
@[simp] theorem at_neg (u : V I) (i : I) : (-u) i = -u i := rfl

structure Space (I : Type) where
  ok : Nat → Int → V I → Prop
  d : Int → V I → V I

structure Good (X : Space I) : Prop where
  ok_zero : ∀ (U : Nat) (q : Int), X.ok U q 0
  ok_add : ∀ {U q v w}, X.ok U q v → X.ok U q w → X.ok U q (v+w)
  ok_neg : ∀ {U q v}, X.ok U q v → X.ok U q (-v)
  mono : ∀ {U W q v}, U &&& W = U → W < 8 → X.ok U q v → X.ok W q v
  d_add : ∀ q, Additive (X.d q)
  d_ok : ∀ {U q v}, U < 8 → X.ok U q v → X.ok U (q-1) (X.d q v)
  d_sq : ∀ {U q v}, U < 8 → X.ok U q v → X.d (q-1) (X.d q v) = 0

structure Laws (X : Space I) (Y : Space J)
    (F : V I → V J) (G : V J → V I) (K : V J → V J) : Prop where
  add_F : Additive F
  add_G : Additive G
  add_K : Additive K
  map_F : ∀ {U q v}, U < 8 → X.ok U q v → Y.ok U q (F v)
  map_G : ∀ {U q v}, U < 8 → Y.ok U q v → X.ok U q (G v)
  map_K : ∀ {U q v}, U < 8 → Y.ok U q v → Y.ok U (q+1) (K v)
  chain_F : ∀ {U q v}, U < 8 → X.ok U q v → Y.d q (F v) = F (X.d q v)
  chain_G : ∀ {U q v}, U < 8 → Y.ok U q v → X.d q (G v) = G (Y.d q v)
  inv : ∀ {U q v}, U < 8 → X.ok U q v → G (F v) = v
  deform : ∀ {U q v}, U < 8 → Y.ok U q v →
    F (G v) + Y.d (q+1) (K v) + K (Y.d q v) = v

def Retr (X : Space I) (Y : Space J) := ∃ F G K, Laws X Y F G K

theorem add_zero {f : V I → V J} (h : Additive f) : f 0 = 0 := by
  have e := h 0 0
  rw [show (0:V I)+0 = 0 by funext; rfl] at e
  funext i
  have := congrFun e i
  simp only [at_add] at this
  simp only [at_zero]
  omega

theorem add_neg {f : V I → V J} (h : Additive f) (x : V I) : f (-x) = -f x := by
  have e := h x (-x)
  rw [show x+ -x = 0 by funext i; simp; omega, add_zero h] at e
  funext i
  have := congrFun e i
  simp only [at_zero,at_add] at this
  simp only [at_neg]
  omega

end ColumnSpace
