import ColumnEncoding
import ColumnSections

/-!
Put the two shapes of the single-column retraction in uniform coordinates.
The direct cases are represented by triples with both cone slots zero.
In the split cases the homotopy is negated on the two cone components.
-/

namespace ColumnSpace.Step
open ColumnActions (A Vec Cone Level)
open ColumnMaps (Additive Pure ConePure)
open ColumnModels (family splitFamily)
open ColumnHandoff (op Index)
open ColumnEncoding (Raw rawD)
open ThreeColumnData (Evidence)
open ThreeRanks (St)

def Small (s : St) (U : Nat) (q : Int) (x : Vec) :=
  Level s (Index s) U x ∧ Pure q x

def Full (s : St) (U : Nat) (q : Int) (u : Cone) :=
  Raw s U u ∧ ConePure q u

def smallD (s : St) := A s (op (family s))

def put (v : Vec) : Cone := ⟨v,0,0⟩

def includeSmall (s : St) (x : Vec) : Cone :=
  if splitFamily (family s) then ColumnMaps.sectionMap s x else put (A s .J x)

def project (s : St) (u : Cone) : Vec :=
  if splitFamily (family s) then ColumnMaps.projection s u else A s .Q u.base

def contract (s : St) (u : Cone) : Cone :=
  if splitFamily (family s) then ColumnActions.hom s u else put (A s .K u.base)

structure Reduction (s : St) : Prop where
  add_F : Additive (includeSmall s)
  add_G : Additive (project s)
  add_K : Additive (contract s)
  map_F : ∀ {U q x}, Small s U q x → Full s U q (includeSmall s x)
  map_G : ∀ {U q u}, Full s U q u → Small s U q (project s u)
  map_K : ∀ {U q u}, Full s U q u → Full s U (q+1) (contract s u)
  chain_F : ∀ {U q x}, Small s U q x → rawD s (includeSmall s x) = includeSmall s (smallD s x)
  chain_G : ∀ {U q u}, Full s U q u → smallD s (project s u) = project s (rawD s u)
  inv : ∀ {U q x}, Small s U q x → project s (includeSmall s x) = x
  deform : ∀ {U q u}, Full s U q u →
    includeSmall s (project s u) + rawD s (contract s u) + contract s (rawD s u) = u

theorem role (s : St) : op (family s) = if splitFamily (family s) then .B else .Z := by
  generalize family s = f
  cases f <;> rfl

private theorem pure_put {q : Int} {v : Vec} (h : Pure q v) : ConePure q (put v) :=
  ⟨h,by simp [put,ColumnMaps.Pure],by simp [put,ColumnMaps.Pure]⟩

private theorem extended (ev : Evidence) (s : St) (h : splitFamily (family s) = true) :
    Reduction s := by
  have r := ColumnMaps.extended ev (s:=s) h
  constructor <;>
    simp only [ColumnMaps.Additive,includeSmall,project,contract,Small,Full,Raw,rawD,smallD,Index,role,h,↓reduceIte]
  · exact r.add_F
  · exact r.add_G
  · exact r.add_K
  · rintro U q x ⟨l,p⟩
    exact ⟨r.maps_F l,ColumnMaps.section_grade ev s p⟩
  · rintro U q u ⟨l,p⟩
    exact ⟨r.maps_G l,ColumnMaps.projection_grade ev s p⟩
  · rintro U q u ⟨l,p⟩
    exact ⟨r.maps_K l,ColumnMaps.hom_grade ev s p⟩
  · exact fun h => r.section_chain h.1
  · exact fun h => r.projection_chain h.1
  · exact fun h => r.left_inverse h.1
  · exact fun h => r.deformation h.1

private theorem direct (ev : Evidence) (s : St) (h : splitFamily (family s) = false) :
    Reduction s := by
  have r := ColumnMaps.direct ev s
  constructor <;>
    simp only [ColumnMaps.Additive,includeSmall,project,contract,Small,Full,Raw,rawD,smallD,Index,role,h,
      Bool.false_eq_true,↓reduceIte]
  · intro x y
    rw [r.add_F x y]
    rfl
  · intro u v
    exact r.add_G u.base v.base
  · intro u v
    rw [ColumnActions.plus_base,r.add_K u.base v.base]
    rfl
  · rintro U q x ⟨l,p⟩
    have t := ColumnMaps.acts ev s .J p
    rw [show ColumnTables.delta .J = 0 by rfl,Int.add_zero] at t
    exact ⟨⟨r.maps_F l,rfl,rfl⟩,pure_put t⟩
  · rintro U q u ⟨⟨l,_⟩,p⟩
    have t := ColumnMaps.acts ev s .Q p.1
    rw [show ColumnTables.delta .Q = 0 by rfl,Int.add_zero] at t
    exact ⟨r.maps_G l,t⟩
  · rintro U q u ⟨⟨l,_⟩,p⟩
    exact ⟨⟨r.maps_K l,rfl,rfl⟩,pure_put (ColumnMaps.acts ev s .K p.1)⟩
  · intro U q x a
    exact congrArg put (r.section_chain a.1)
  · intro U q u a
    exact r.projection_chain a.1.1
  · intro U q x a
    exact r.left_inverse a.1
  · rintro U q u ⟨⟨l,a,b⟩,_⟩
    exact ColumnActions.cone_ext (r.deformation l) a.symm b.symm

theorem reduction (ev : Evidence) (s : St) : Reduction s := by
  cases h : splitFamily (family s)
  · exact direct ev s h
  · exact extended ev s h

#print axioms reduction
end ColumnSpace.Step
