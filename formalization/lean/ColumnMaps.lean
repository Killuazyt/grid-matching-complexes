import ConeRows

/-!
Assemble a retraction of the raw column onto the claimed small output,
as equations of additive maps on integer chains at every mask.
For a single case the raw column has one vector, for a split
case it consists of the horizontal vector and its two cone vectors.
-/

namespace ColumnMaps
open ColumnTables ColumnActions ConeCodes
open ColumnModels (family)
open ThreeRanks (St)
open ThreeColumnData (Evidence)
open Role

def Additive {V W : Type} [Add V] [Add W] (f : V → W) : Prop :=
  ∀ u v, f (u+v) = f u + f v

theorem part_sum (u v : Cone) (a : Lane) :
    part (u+v) a = part u a + part v a := by cases a <;> rfl

theorem pack_add (s : St) : Additive (pack s) := by
  intro u v
  apply ext
  intro i w
  simp only [pack, val_add]
  cases parse (family s) w <;> simp [part_sum]

theorem unpack_add (s : St) : Additive (unpack s) := by
  intro u v
  apply parts
  intro a
  simp only [piece,part_sum]
  apply ext
  intro i z
  simp only [extract, val_add]
  cases encode (family s) a z <;> simp

theorem pack_zero (s : St) : pack s 0 = 0 := by
  apply ext
  intro i w
  cases hp : parse (family s) w with
  | none => simp [pack, hp]
  | some k =>
    simp only [pack, hp]
    cases k.side <;> rfl

theorem lift_add (s : St) (x : Role) : Additive (lift s x) := by
  intro u v
  apply cone_ext <;> simp only [lift, plus_base, plus_left, plus_right, preserve_sum]

theorem hom_add (s : St) : Additive (hom s) := by
  intro u v
  apply cone_ext <;> apply ext <;> intro i r <;>
    simp only [hom, plus_base, plus_left, plus_right, preserve_sum, val_add, val_neg] <;>
    omega

theorem bdy_add (s : St) (x : Role) : Additive (boundary s x) := by
  intro u v
  apply cone_ext <;> apply ext <;> intro i r <;>
    simp only [boundary, plus_base, plus_left, plus_right, preserve_sum, val_add, val_neg] <;>
    omega

/-- The same three maps work simultaneously at all masks U. -/
structure Retraction {V : Type} [Zero V] [Add V]
    (Small : Nat → Vec → Prop) (Raw : Nat → V → Prop)
    (b : Vec → Vec) (d : V → V) (F : Vec → V) (G : V → Vec) (K : V → V) : Prop where
  add_b : Additive b
  add_d : Additive d
  add_F : Additive F
  add_G : Additive G
  add_K : Additive K
  maps_b : ∀ {U x}, Small U x → Small U (b x)
  maps_d : ∀ {U y}, Raw U y → Raw U (d y)
  maps_F : ∀ {U x}, Small U x → Raw U (F x)
  maps_G : ∀ {U y}, Raw U y → Small U (G y)
  maps_K : ∀ {U y}, Raw U y → Raw U (K y)
  sq_b : ∀ x, b (b x) = 0
  sq_d : ∀ y, d (d y) = 0
  section_chain : ∀ {U x}, Small U x → d (F x) = F (b x)
  projection_chain : ∀ {U y}, Raw U y → b (G y) = G (d y)
  left_inverse : ∀ {U x}, Small U x → G (F x) = x
  deformation : ∀ {U y}, Raw U y → F (G y) + d (K y) + K (d y) = y
  vanish_F : ∀ x, K (F x) = 0
  vanish_G : ∀ y, G (K y) = 0
  sq_K : ∀ y, K (K y) = 0

def Direct (s : St) :=
  Retraction (Level s 2) (Level s 1) (A s Z) (A s Y) (A s J) (A s Q) (A s K)

theorem direct (h : Evidence) (s : St) : Direct s := by
  have e := identities h s
  exact ⟨preserve_sum s Z,preserve_sum s Y,preserve_sum s J,preserve_sum s Q,preserve_sum s K,
    maps_level h (x:=Z), maps_level h (x:=Y), maps_level h (x:=J), maps_level h (x:=Q),
    maps_level h (x:=K), e.z2, e.y2, fun _ => e.dJ _, fun _ => e.dQ _,
    e.QJ, e.deform, e.KJ, e.QK, e.KK⟩

def sectionMap (s : St) (v : Vec) : Cone := lift s J (unpack s (A s M v))
def projection (s : St) (u : Cone) : Vec := A s I (pack s (lift s Q u))

def Extended (s : St) :=
  Retraction (Level s 4) (Allowed s 1) (A s B) (boundary s Y)
    (sectionMap s) (projection s) (hom s)

theorem extended (h : Evidence) {s : St} (hs : Split s) : Extended s := by
  have e := identities h s
  have v := cones h s
  refine ⟨preserve_sum _ _, bdy_add _ _, ?_, ?_, hom_add _,
    maps_level h (x:=B), v.mapsY, ?_, ?_, v.mapsK, e.b2, v.dY,
    ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro u w
    rw [sectionMap, preserve_sum, unpack_add s _ _, lift_add s J _ _]
    rfl
  · intro u w
    rw [projection, lift_add s Q _ _, pack_add s _ _, preserve_sum]
    rfl
  · intro U x hx
    exact v.mapsJ (unpacked hs (maps_level h (x:=M) hx))
  · intro U y hy
    exact maps_level h (x:=I) (packed hs (v.mapsQ hy))
  · intro U x hx
    unfold sectionMap
    rw [v.dJ, unpack_chain h hs (maps_level h (x:=M) hx), e.dM]
  · intro U y hy
    unfold projection
    rw [e.dI, pack_chain h hs (v.mapsQ hy), v.dQ]
  · intro U x hx
    have hw : Level s 3 U (A s M x) := maps_level h (x:=M) hx
    unfold sectionMap projection
    rw [v.inverse (unpacked hs hw), restore hs hw, e.IM hx]
  · intro U y hy
    have hy' := v.mapsQ hy
    unfold sectionMap projection
    rw [e.MI (packed hs hy'), recover hs hy']
    exact v.deformation hy
  · intro x; exact (v.side (unpack s (A s M x))).1
  · intro y
    rw [projection, (v.side y).2.1, pack_zero, preserve_zero]
  · intro y; exact (v.side y).2.2

def Complete :=
  ∀ s : St, if ColumnModels.splitFamily (family s) then Extended s else Direct s

theorem complete (h : Evidence) : Complete := by
  intro s
  split
  · next hs => exact extended h hs
  · exact direct h s

#print axioms complete

end ColumnMaps
