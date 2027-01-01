import ColumnWindow

namespace ColumnWindow
open ColumnTables ColumnActions
open ColumnModels (Family family)
open ColumnMaps (Pure degree)
open ConeCodes (Signal row layer total by_rows)
open ThreeColumnData (positions Evidence specialize)
open ThreeRanks (St)
open MarkedGap (isum isum_congr)

/-- The right inverse uses exactly the chosen cells in each column. -/
def fill (s : St) (w : Window) (v : Vec) : Vec :=
  ⟨fun i c => if i < positions s ∧ valid w (layer s i i) c ∧ use (family s) c then
     v.val i (bottom w (layer s i i)) else 0⟩

theorem fill_type (s : St) (w : Window) (v : Vec) :
    Level s (domain w.op) 7 (fill s w v) ∧
    Pure (↑w.lo+1) (fill s w v) := by
  have aux : ∀ i c, (fill s w v).val i c ≠ 0 →
      i < positions s ∧ valid w (layer s i i) c := by
    intro i c h
    simp only [fill] at h
    split at h
    · next e => exact ⟨e.1,e.2.1⟩
    · contradiction
  constructor
  · intro i c h
    obtain ⟨hi,a,b,c',_⟩ := aux i c h
    exact ⟨⟨hi,a,b⟩,c'⟩
  · intro i c h
    exact (aux i c h).2.2.2.2

theorem filter (s : St) (w : Window) (v : Vec) (j : Nat) (l : List Signal) :
    total l (fill s w v) j =
      total (l.filter (fun t => use (family s) t.1)) (fill s w v) j := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    cases ha : use (family s) a.1
    · simp only [total, List.map_cons, List.sum_cons, List.filter_cons,
        ha, Bool.false_eq_true, ↓reduceIte] at ih ⊢
      rw [ih]
      simp [fill,ha]
    · simp only [total, List.map_cons, List.sum_cons, List.filter_cons,
        ha, ↓reduceIte] at ih ⊢
      rw [ih]

def Uniform (s : St) (w : Window) :=
  ∀ i j, i < positions s → j < positions s →
    FitsWindow (family s) w (layer s i i) (layer s i j)

theorem filtered {s : St} {w : Window} (h : Uniform s w) (wide : w.wide = true)
    (v : Vec) {i j r : Nat} (hr : Live s (domain w.op) i r)
    (d : degree r = w.lo) (hj : j < positions s) (ev : Evidence) :
    total (row (layer s i j) w.op r) (fill s w v) j =
      (if i = j then 1 else 0) * v.val j r := by
  have ok := (h i j hr.1 hj r hr.2.1 hr.2.2).2 wide
  rw [filter]
  change total (selected _ _ _ _) _ _ = _
  by_cases e : i = j
  · subst j
    have hr' : r ∈ (layer s i i).cells := hr.2.1
    rw [good, ite_eq_left ⟨d,hr'⟩] at ok
    obtain ⟨b,c,_,t,a⟩ := ok
    have u : use (family s) c = true := by
      have m : (c,false) ∈ selected (family s) w (layer s i i) r := by simp [a]
      exact (List.mem_filter.mp m).2
    rw [a]
    simp only [total,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,sign,
      fill,b,u,t,hr.1,and_self,Int.add_zero,Bool.false_eq_true,↓reduceIte]
  · have hr' : r ∉ (layer s i j).cells := by
      rw [layer,(allowed (specialize ev s) rfl hr.1 hj).1 e]
      simp
    rw [good, ite_eq_right (by simp [hr'])] at ok
    simp [ok,total,e]

theorem onto {s : St} {w : Window} (ev : Evidence) (h : Uniform s w)
    (self : codomain w.op = domain w.op) (shift : delta w.op = -1)
    (wide : w.wide = true) {v : Vec}
    (hv : Level s (domain w.op) 7 v) (q : Pure w.lo v) :
    A s w.op (fill s w v) = v := by
  have host := maps_level ev (x:=w.op) (fill_type s w v).1
  rw [self] at host
  have deg := ColumnMaps.acts ev s w.op (fill_type s w v).2
  rw [shift,show (w.lo : Int)+1+ -1 = w.lo by omega] at deg
  apply ext
  intro i r
  by_cases live : Live s (domain w.op) i r
  · by_cases e : degree r = w.lo
    · rw [by_rows ev _ _ _ live.1, ← select _ _ live.1 (fun j => v.val j r)]
      apply isum_congr
      intro j hj
      exact filtered h wide v live e hj ev
    · exact Eq.trans (Classical.byContradiction (fun ne => e (deg i r ne)))
        (Classical.byContradiction (fun ne => e (q i r ne))).symm
  · exact Eq.trans (Classical.byContradiction (fun ne => live (host i r ne).1))
      (Classical.byContradiction (fun ne => live (hv i r ne).1)).symm

/-- At each label of a top generator every bottom chain bounds.
We do not even need to impose the bottom cycle equation. -/
def Narrow (s : St) (w : Window) :=
  (∀ i r, Live s (domain w.op) i r → basis w r) ∧
  ∀ i r, Live s (domain w.op) i r → degree r = ↑w.lo+2 →
    ∀ v, Level s (domain w.op) (r%10) v → Pure w.lo v →
      ∃ y, Level s (domain w.op) (r%10) y ∧ Pure (↑w.lo+1) y ∧ A s w.op y = v

theorem narrow {s : St} {w : Window} (ev : Evidence) (h : Uniform s w)
    (self : codomain w.op = domain w.op) (shift : delta w.op = -1) :
    Narrow s w := by
  have atCell : ∀ i r, Live s (domain w.op) i r → basis w r :=
    fun i r l => (h i i l.1 l.1 r l.2.1 l.2.2).1
  refine ⟨atCell, ?_⟩
  intro i r l ht v hl hv
  obtain ⟨_,b,m⟩ := atCell i r l
  rw [m ht] at hl ⊢
  have hw : w.wide = true := by
    split at b
    · assumption
    · omega
  exact ⟨fill s w v,(fill_type s w v).1,(fill_type s w v).2,onto ev h self shift hw hl hv⟩

def Windows := ∀ s : St, Narrow s (input (family s)) ∧ Narrow s (output (family s))

theorem windows (ev : Evidence) : Windows := by
  intro s
  constructor
  · apply narrow ev (fun _ _ i j => (covered i j).1) <;>
      cases family s <;> rfl
  · apply narrow ev (fun _ _ i j => (covered i j).2) <;>
      cases family s <;> rfl

#print axioms windows
end ColumnWindow
