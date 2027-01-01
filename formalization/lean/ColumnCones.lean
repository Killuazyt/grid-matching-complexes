import ColumnActions

/-!
Extend the contraction of the horizontal part to both vertical
cones. On a cone component the homotopy acts with a minus sign.
All formulas hold on each sublevel simultaneously.
-/

namespace ColumnActions
open ColumnTables
open ThreeColumnData (Evidence)
open ThreeRanks (St)
open Role

theorem level_sum {s : St} {o U : Nat} {v w : Vec} (hv : Level s o U v) (hw : Level s o U w) :
    Level s o U (v + w) := by
  intro i r hr
  by_cases e : v.val i r = 0
  · exact hw _ _ (by simpa [e] using hr)
  · exact hv _ _ e

theorem level_neg {s : St} {o U : Nat} {v : Vec} (hv : Level s o U v) :
    Level s o U (-v) := by
  intro i r hr
  exact hv _ _ (by intro h; simp [h] at hr)

theorem level_zero (s : St) (o U : Nat) : Level s o U 0 := by
  intro i r hr
  simp at hr

structure Cone where
  base : Vec
  left : Vec
  right : Vec

instance : Zero Cone := ⟨⟨0,0,0⟩⟩
instance : Add Cone := ⟨fun u v => ⟨u.base+v.base,u.left+v.left,u.right+v.right⟩⟩

theorem plus_base (u v : Cone) : (u+v).base = u.base+v.base := rfl
theorem plus_left (u v : Cone) : (u+v).left = u.left+v.left := rfl
theorem plus_right (u v : Cone) : (u+v).right = u.right+v.right := rfl

theorem cone_ext {u v : Cone}
    (a : u.base = v.base) (b : u.left = v.left) (c : u.right = v.right) : u = v := by
  cases u
  cases v
  simp_all

def Allowed (s : St) (o U : Nat) (u : Cone) : Prop :=
  Level s o U u.base ∧ Level s o U u.left ∧ Level s o U u.right ∧
  Level s o 4 u.left ∧ Level s o 1 u.right ∧
  ((3 &&& U) ≠ 3 → u.left = 0) ∧ ((6 &&& U) ≠ 6 → u.right = 0)

def boundary (s : St) (d : Role) (u : Cone) : Cone :=
  ⟨A s d u.base + u.left + u.right, -A s d u.left, -A s d u.right⟩

def lift (s : St) (x : Role) (u : Cone) : Cone :=
  ⟨A s x u.base,A s x u.left,A s x u.right⟩

def hom (s : St) (u : Cone) : Cone :=
  ⟨A s K u.base,-A s K u.left,-A s K u.right⟩

theorem lift_level (h : Evidence) {s : St} (x : Role) {u : Cone} {U : Nat}
    (hu : Allowed s (domain x) U u) : Allowed s (codomain x) U (lift s x u) := by
  obtain ⟨a,b,c,d,e,l,r⟩ := hu
  exact ⟨maps_level h a, maps_level h b, maps_level h c, maps_level h d, maps_level h e,
    fun n => by simp [lift, l n, preserve_zero], fun n => by simp [lift, r n, preserve_zero]⟩

theorem hom_level (h : Evidence) {s : St} {u : Cone} {U : Nat}
    (hu : Allowed s 1 U u) : Allowed s 1 U (hom s u) := by
  obtain ⟨a,b,c,d,e,l,r⟩ := lift_level h K hu
  exact ⟨a, level_neg b, level_neg c, level_neg d, level_neg e,
    fun n => by change -(lift s K u).left = 0; rw [l n]; apply ext; intros; simp,
    fun n => by change -(lift s K u).right = 0; rw [r n]; apply ext; intros; simp⟩

theorem boundary_level (h : Evidence) {s : St} (x : Role) (hx : codomain x = domain x)
    {u : Cone} {U : Nat} (hu : Allowed s (domain x) U u) :
    Allowed s (domain x) U (boundary s x u) := by
  have hv := lift_level h x hu
  rw [hx] at hv
  obtain ⟨a,b,c,d,e,l,r⟩ := hv
  refine ⟨level_sum (level_sum a hu.2.1) hu.2.2.1, level_neg b, level_neg c,
    level_neg d, level_neg e, ?_, ?_⟩
  · intro n; change -(lift s x u).left = 0; rw [l n]; apply ext; intros; simp
  · intro n; change -(lift s x u).right = 0; rw [r n]; apply ext; intros; simp

theorem boundary_sq (s : St) (d : Role) (hd : ∀ v, A s d (A s d v) = 0) (u : Cone) :
    boundary s d (boundary s d u) = 0 := by
  change _ = Cone.mk 0 0 0
  apply cone_ext <;> apply ext <;> intro i r <;>
    simp only [boundary, preserve_sum, preserve_neg, hd, val_zero, val_add, val_neg] <;> omega

theorem lifted_map (s : St) (d e x : Role)
    (eq : ∀ v, A s e (A s x v) = A s x (A s d v)) (u : Cone) :
    boundary s e (lift s x u) = lift s x (boundary s d u) := by
  simp [lift, boundary, preserve_sum, preserve_neg, eq]

theorem lifted_inverse {s : St} (eq : Identities s) {u : Cone} {U : Nat}
    (hu : Allowed s 2 U u) : lift s Q (lift s J u) = u := by
  exact cone_ext (eq.QJ hu.1) (eq.QJ hu.2.1) (eq.QJ hu.2.2.1)

theorem lifted_deformation {s : St} (eq : Identities s) {u : Cone} {U : Nat}
    (hu : Allowed s 1 U u) :
    lift s J (lift s Q u) + boundary s Y (hom s u) + hom s (boundary s Y u) = u := by
  change Cone.mk _ _ _ = u
  apply cone_ext
  · apply ext
    intro i r
    have hd := congrArg (fun v => v.val i r) (eq.deform hu.1)
    simp only [plus_base, lift, boundary, hom, preserve_sum, val_add, val_neg] at hd ⊢
    omega
  · apply ext
    intro i r
    have hd := congrArg (fun v => v.val i r) (eq.deform hu.2.1)
    simp only [plus_left, lift, boundary, hom, preserve_neg, val_add, val_neg] at hd ⊢
    omega
  · apply ext
    intro i r
    have hd := congrArg (fun v => v.val i r) (eq.deform hu.2.2.1)
    simp only [plus_right, lift, boundary, hom, preserve_neg, val_add, val_neg] at hd ⊢
    omega

theorem lifted_side {s : St} (eq : Identities s) (u : Cone) :
    hom s (lift s J u) = 0 ∧ lift s Q (hom s u) = 0 ∧ hom s (hom s u) = 0 := by
  have nz : -(0 : Vec) = 0 := by apply ext; intros; simp
  simp only [lift, hom, preserve_neg, eq.KJ, eq.QK, eq.KK, nz]
  exact ⟨rfl,rfl,rfl⟩

/-- The two cones over Y retract onto the two cones over Z. Their
base is included, with the two cone coordinates for masks 3 and 6. -/
structure ConeRetraction (s : St) : Prop where
  mapsJ : ∀ {U u}, Allowed s 2 U u → Allowed s 1 U (lift s J u)
  mapsQ : ∀ {U u}, Allowed s 1 U u → Allowed s 2 U (lift s Q u)
  mapsK : ∀ {U u}, Allowed s 1 U u → Allowed s 1 U (hom s u)
  mapsY : ∀ {U u}, Allowed s 1 U u → Allowed s 1 U (boundary s Y u)
  mapsZ : ∀ {U u}, Allowed s 2 U u → Allowed s 2 U (boundary s Z u)
  dY : ∀ u, boundary s Y (boundary s Y u) = 0
  dZ : ∀ u, boundary s Z (boundary s Z u) = 0
  dJ : ∀ u, boundary s Y (lift s J u) = lift s J (boundary s Z u)
  dQ : ∀ u, boundary s Z (lift s Q u) = lift s Q (boundary s Y u)
  inverse : ∀ {U u}, Allowed s 2 U u → lift s Q (lift s J u) = u
  deformation : ∀ {U u}, Allowed s 1 U u →
    lift s J (lift s Q u) + boundary s Y (hom s u) + hom s (boundary s Y u) = u
  side : ∀ u, hom s (lift s J u) = 0 ∧ lift s Q (hom s u) = 0 ∧ hom s (hom s u) = 0

theorem cones (h : Evidence) (s : St) : ConeRetraction s := by
  have eq := identities h s
  exact ⟨lift_level h J, lift_level h Q, hom_level h, boundary_level h Y rfl,
    boundary_level h Z rfl, boundary_sq s Y eq.y2, boundary_sq s Z eq.z2,
    lifted_map s Z Y J eq.dJ, lifted_map s Y Z Q eq.dQ, lifted_inverse eq,
    lifted_deformation eq, lifted_side eq⟩

#print axioms cones

end ColumnActions
