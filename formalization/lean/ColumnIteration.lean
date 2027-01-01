import ColumnSplice
import ColumnGrid

/-!
Starting from the single empty matching, one retraction per state
suffices to reduce the whole integral complex at any grid length.
-/
namespace ColumnSpace
open ColumnBranches (Block)
open ColumnHandoff (step iter)
open ThreeColumnData (Evidence)

def Trivial {I : Type} (X : Space I) := ∀ {U q v}, X.ok U q v → v = 0

theorem trivial_next {I : Type} {X : Space I} (h : Trivial X) : Trivial (T X) := by
  intro U q v hv
  funext ⟨a,b,i⟩
  exact congrFun (h (hv a b).1) i

theorem empty : Trivial (blocks []) := by
  intro U q v hv
  exact occ_ext fun i => all_entries.mp hv i

theorem trivial_retr {I L : Type} {X : Space I} {Y : Space L}
    (hx : Good X) (hy : Good Y) (e : Trivial X) (f : Trivial Y) : Retr X Y := by
  refine ⟨fun _ => 0,fun _ => 0,fun _ => 0,by intro _ _; rfl,by intro _ _; rfl,by intro _ _; rfl,
    fun _ _ => hy.ok_zero _ _,fun _ _ => hx.ok_zero _ _,fun _ _ => hy.ok_zero _ _,
    fun {_ q _} _ _ => add_zero (hy.d_add q),fun {_ q _} _ _ => add_zero (hx.d_add q),
    fun _ h => (e h).symm,?_⟩
  intro U q v hu hv
  rw [add_zero (hy.d_add _),f hv]
  rfl

def first : Block := ⟨.J,0,false⟩
def only : Occ := (0,0,107)

theorem first_iff {U : Nat} {q : Int} {v : V Occ} :
    (blocks [first]).ok U q v ↔ ∀ t, v t ≠ 0 → t = only ∧ 7 &&& U = 7 ∧ q = 0 := by
  have c : ∀ j x, ColumnActions.Live .J 0 j x ↔ j = 0 ∧ x = 107 := by
    intro j x
    have a : ThreeColumnData.positions .J = 1 := rfl
    have b : ColumnActions.cell .J 0 = [107,10100,10213,10316,20113,20216,20300] := by
      decide +kernel
    unfold ColumnActions.Live
    rw [a]
    cases j with
    | zero =>
      rw [b]
      constructor
      · rintro ⟨_,h,d⟩
        simp at h
        rcases h with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> revert d <;> decide
      · rintro ⟨_,rfl⟩; decide
    | succ j => simp
  constructor
  · rintro ⟨h,g⟩ ⟨i,j,x⟩ ne
    obtain ⟨z,w,l,t⟩ := h i j x ne
    have r : i = 0 := by
      apply Classical.byContradiction
      intro a
      rw [List.getElem?_eq_none (by simp; omega)] at w
      contradiction
    subst i
    cases w
    obtain ⟨rfl,rfl⟩ := (c j x).mp l
    have y := g 0 first rfl 0 107 ne
    change (0 : Int) = q-0 at y
    exact ⟨rfl,t,by omega⟩
  · intro h
    constructor
    · intro i j x e
      obtain ⟨m,u,_⟩ := h (i,j,x) e
      cases m
      exact ⟨first,rfl,(c 0 107).mpr ⟨rfl,rfl⟩,u⟩
    · intro i a eq j x e
      obtain ⟨m,_,rfl⟩ := h (i,j,x) e
      cases m
      cases eq
      rfl

def read (v : V Occ) : V Unit := fun _ => v only
def seed (v : V Unit) : V Occ := fun t => if t = only then v () else 0

theorem read_seed (z : V Unit) : read (seed z) = z := by
  funext i
  simp [read,seed]

theorem seed_read {U q v} (hv : (blocks [first]).ok U q v) : seed (read v) = v := by
  funext i
  by_cases e : i = only
  · simp [seed,read,e]
  · have z : v i = 0 := Classical.byContradiction fun a => e ((first_iff.mp hv) i a).1
    simp [seed,e,z]

theorem read_ok {U q v} (hv : (blocks [first]).ok U q v) : blank.ok U q (read v) :=
  fun _ h => (first_iff.mp hv only h).2

theorem seed_ok {U q v} (hv : blank.ok U q v) : (blocks [first]).ok U q (seed v) := by
  apply first_iff.mpr
  intro t e
  by_cases a : t = only
  · exact ⟨a,hv () (by simpa [seed,a] using e)⟩
  · simp [seed,a] at e

theorem first_d (ev : Evidence) {U q v} (hu : U < 8) (h : (blocks [first]).ok U q v) :
    (blocks [first]).d q v = 0 := by
  by_cases a : q = 0
  · have e := (blocks_good ev _).d_ok hu h
    funext t
    apply Classical.byContradiction
    intro ne
    have := (first_iff.mp e t ne).2.2
    omega
  · have e : v = 0 := by
      funext i
      exact Classical.byContradiction fun t => a (first_iff.mp h i t).2.2
    rw [e,add_zero ((blocks_good ev _).d_add q)]

theorem start_retr (ev : Evidence) : Retr (blocks [first]) blank := by
  refine ⟨read,seed,fun _ => 0,by intro _ _; rfl,?_,by intro _ _; rfl,
    fun _ h => read_ok h, fun _ h => seed_ok h, fun _ _ => blank_good.ok_zero _ _,
    ?_,?_,fun _ h => seed_read h,?_⟩
  · intro v w
    funext i
    by_cases e : i = only <;> simp [seed,e]
  · intro U q v u h
    rw [first_d ev u h]
    rfl
  · intro U q v u h
    rw [first_d ev u (seed_ok h)]
    funext i
    simp [blank,seed]
  · intro U q v u h
    rw [read_seed]
    funext i
    simp [blank]

def Steps := ∀ a, Retr (blocks (step a)) (T (block a))

theorem joined (ev : Evidence) (hs : Steps) (l : List Block) :
    Retr (blocks (l.flatMap step)) (T (blocks l)) := by
  induction l with
  | nil =>
    exact trivial_retr (blocks_good ev []) (T_good (blocks_good ev [])) empty (trivial_next empty)
  | cons a l ih =>
    rw [List.flatMap_cons]
    exact pair_retr (appendParts _ _) (consParts a l).across
      (blocks_good ev _) (T_good (blocks_good ev _)) (hs a) ih

theorem iteration (ev : Evidence) (hs : Steps) (n : Nat) :
    Retr (blocks (iter n)) (grid n) := by
  induction n with
  | zero => exact start_retr ev
  | succ n ih =>
    exact (joined ev hs (iter n)).thenDo (T_retr (grid_good n) ih) (grid_good _)

#print axioms iteration
end ColumnSpace
