import ColumnRawSpace

/-!
The one-step theorem in the actual shifted, reflected coordinates.
The small-to-raw section assembles the new occurrences, applies the
integral table section, unpacks the old X vectors and transports them
through the incoming shift and reflection. Projection reverses these
changes of coordinates. The two changes around the homotopy are the
same as for the section and projection.
-/

namespace ColumnSpace
open ColumnBranches (Block)
open ColumnModels (AllModels)
open ColumnHandoff (step)
open ThreeColumnData (Evidence)

namespace Step

def forward (a : Block) (x : V Occ) : Appended :=
  outward a (includeSmall a.st (collect a x))

def backward (a : Block) (v : Appended) : V Occ :=
  disperse a (project a.st (inward a v))

def homotopy (a : Block) (v : Appended) : Appended :=
  outward a (contract a.st (inward a v))

theorem local_K (ev : Evidence) {a : Block} {U : Nat} {q : Int} {u : ColumnActions.Cone}
    (h : FullAt a U q u) : FullAt a U (q+1) (contract a.st u) := by
  rw [FullAt,show q+1-a.shift = q-a.shift+1 by omega]
  exact (reduction ev a.st).map_K h

theorem laws (ev : Evidence) (am : AllModels) (a : Block) :
    Laws (blocks (step a)) (T (block a)) (forward a) (backward a) (homotopy a) := by
  have t := reduction ev a.st
  constructor
  · intro x y
    rw [forward,collect_add _ _ _,t.add_F,outward_add _ _ _]
    rfl
  · intro x y
    rw [backward,inward_add _ _ _,t.add_G,disperse_add _ _ _]
    rfl
  · intro x y
    rw [homotopy,inward_add _ _ _,t.add_K,outward_add _ _ _]
    rfl
  · intro U q x hu hx
    exact outward_ok ev am hu (t.map_F (collect_ok ev hu hx))
  · intro U q v hu hv
    exact disperse_ok ev hu (t.map_G (inward_ok ev am hu hv))
  · intro U q v hu hv
    exact outward_ok ev am hu (local_K ev (inward_ok ev am hu hv))
  · intro U q x hu hx
    have h := collect_ok ev hu hx
    have f : FullAt a U q (includeSmall a.st (collect a x)) := t.map_F h
    rw [forward,outward_chain ev am f,t.chain_F h,forward,collect_chain ev hu hx]
  · intro U q v hu hv
    have h := inward_ok ev am hu hv
    have g : SmallAt a U q (project a.st (inward a v)) := t.map_G h
    rw [backward,disperse_chain ev g,t.chain_G h,backward,inward_chain ev am hu hv]
  · intro U q x hu hx
    have h := collect_ok ev hu hx
    have f : FullAt a U q (includeSmall a.st (collect a x)) := t.map_F h
    rw [forward,backward,inward_outward ev am f,t.inv h,disperse_collect ev hu hx]
  · intro U q v hu hv
    have h := inward_ok ev am hu hv
    have g : SmallAt a U q (project a.st (inward a v)) := t.map_G h
    rw [forward,backward,collect_disperse g,homotopy,outward_chain ev am (local_K ev h),
      homotopy,inward_chain ev am hu hv,← outward_add _ _ _,← outward_add _ _ _,
      t.deform h,outward_inward ev am hu hv]

end Step

theorem next (ev : Evidence) (am : AllModels) (a : Block) :
    Retr (blocks (step a)) (T (block a)) :=
  ⟨Step.forward a,Step.backward a,Step.homotopy a,Step.laws ev am a⟩

#print axioms Step.laws
#print axioms next
end ColumnSpace
