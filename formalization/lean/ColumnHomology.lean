import ColumnTerminal

/-!
Ordinary homology of X from the direct retraction on the empty mask.
A class is a cycle modulo adding the differential of a chain in the
next degree. All groups have integral coefficients.
-/

namespace ColumnBlank
open ColumnTables ColumnActions
open ThreeColumnData (Evidence)
open ThreeRanks (St endRank deg)
open ColumnMaps (Pure Additive acts)

abbrev Whole (s : St) : Vec → Prop := Level s 0 7
abbrev d (s : St) := A s .X
def liftH (s : St) (z : Coordinates s) := forget s (A s .J (writeZ s z))
def projectH (s : St) (x : Vec) := readZ s (A s .Q (insert s x))
def deformH (s : St) (x : Vec) := forget s (A s .K (insert s x))

theorem whole_d (h : Evidence) {s : St} {x : Vec} (hx : Whole s x) :
    Whole s (d s x) := maps_level h (x:=.X) hx

theorem d_squared (h : Evidence) {s : St} {x : Vec} (hx : Whole s x) :
    d s (d s x) = 0 := by
  rw [← forget_insert (whole_d h (whole_d h hx)), ← insert_chain h (whole_d h hx),
    ← insert_chain h hx, (identities h s).y2, forget_zero]

theorem lift_add (s : St) : Additive (liftH s) := by
  intro u v
  rw [liftH, write_add s u v, preserve_sum, forget_add s _ _]
  rfl

theorem proj_add (s : St) : Additive (projectH s) := by
  intro u v
  rw [projectH, insert_add s u v, preserve_sum, read_add s _ _]
  rfl

theorem whole_lift (h : Evidence) (s : St) (z : Coordinates s) : Whole s (liftH s z) :=
  forget_level h s _

theorem pure_lift (h : Evidence) (s : St) (z : Coordinates s) : Pure (deg s) (liftH s z) := by
  apply forget_degree
  simpa only [delta,Int.add_zero] using acts h s .J (pureZ (write_level s z))

theorem cycle_lift (h : Evidence) (s : St) (z : Coordinates s) : d s (liftH s z) = 0 := by
  have hw := write_level s z
  have hj : Level s 1 0 (A s .J (writeZ s z)) := maps_level h (x:=.J) hw
  rw [d, liftH, forget_chain h hj, (identities h s).dJ, zeroZ h hw,
      preserve_zero, forget_zero]

theorem proj_lift (h : Evidence) (s : St) (z : Coordinates s) :
    projectH s (liftH s z) = z := by
  have hw := write_level s z
  have hj : Level s 1 0 (A s .J (writeZ s z)) := maps_level h (x:=.J) hw
  rw [projectH, liftH, insert_forget h hj, (identities h s).QJ hw, read_write]

theorem project_bd (h : Evidence) {s : St} {x : Vec} (hx : Whole s x) :
    projectH s (d s x) = 0 := by
  have hq : Level s 2 0 (A s .Q (insert s x)) := maps_level h (x:=.Q) (insert_level hx)
  rw [projectH, d, ← insert_chain h hx, ← (identities h s).dQ, zeroZ h hq, read_zero]

theorem project_else (h : Evidence) {s : St} {q : Int} {x : Vec} (hx : Whole s x)
    (px : Pure q x) (hne : q ≠ deg s) : projectH s x = 0 := by
  have u := insert_level hx
  have p : Pure q (A s .Q (insert s x)) := by
    simpa only [delta,Int.add_zero] using acts h s .Q (insert_degree s px)
  have pp := pureZ (maps_level h (x:=.Q) u)
  have e : A s .Q (insert s x) = 0 := by
    apply ext
    intro i r
    exact Classical.byContradiction (fun w => hne ((p i r w).symm.trans (pp i r w)))
  rw [projectH, e, read_zero]

theorem pure_deform (h : Evidence) {s : St} {q : Int} {v : Vec} (p : Pure q v) :
    Pure (q+1) (deformH s v) :=
  forget_degree s (acts h s .K (insert_degree s p))

theorem contraction (h : Evidence) {s : St} {v : Vec} (hy : Whole s v) :
    liftH s (projectH s v) + d s (deformH s v) + deformH s (d s v) = v := by
  have hv := insert_level hy
  have hq := maps_level h (x:=.Q) hv
  have hk := maps_level h (x:=.K) hv
  rw [liftH, projectH, write_read hq, d, deformH, forget_chain h hk,
      deformH, ← insert_chain h hy, ← forget_add s _ _,
      ← forget_add s _ _, (identities h s).deform hv, forget_insert hy]

theorem lifted_cycle (h : Evidence) {s : St} {v : Vec} (hy : Whole s v) (cy : d s v = 0) :
    liftH s (projectH s v) + d s (deformH s v) = v := by
  have e := contraction h hy
  have z : deformH s 0 = 0 := by rw [deformH, insert_zero, preserve_zero, forget_zero]
  have x : ∀ u : Vec, u + 0 = u := by intro u; apply ext; intros; simp
  rwa [cy, z, x] at e

theorem level_add {s : St} {x y : Vec} (hx : Whole s x) (hy : Whole s y) :
    Whole s (x+y) := by
  intro i r hr
  by_cases e : x.val i r = 0
  · exact hy i r (by simpa [e] using hr)
  · exact hx i r e

theorem level_neg {s : St} {x : Vec} (hx : Whole s x) : Whole s (-x) := by
  intro i r hr
  exact hx i r (fun e => hr (by simp [e]))

def Cycles (s : St) (q : Int) :=
  {v : Vec // Whole s v ∧ Pure q v ∧ d s v = 0}

instance (s : St) (q : Int) : Add (Cycles s q) where
  add x y := ⟨x.val + y.val, level_add x.property.1 y.property.1,
    ColumnMaps.pure_add x.property.2.1 y.property.2.1, by
    change A s .X (x.val + y.val) = 0
    rw [preserve_sum, show A s .X x.val = 0 from x.property.2.2,
      show A s .X y.val = 0 from y.property.2.2]
    rfl⟩

def Differs {s : St} {q : Int} (x y : Cycles s q) :=
  ∃ w, Whole s w ∧ Pure (q+1) w ∧ d s w + y.val = x.val

def Homology (s : St) (q : Int) := Quot (@Differs s q)

def cls {s : St} {q : Int} (x : Cycles s q) : Homology s q := Quot.mk Differs x

theorem same_iff (h : Evidence) {s : St} {q : Int} (x y : Cycles s q) :
    Differs x y ↔ projectH s x.val = projectH s y.val := by
  constructor
  · rintro ⟨w,hw,_,eq⟩
    rw [← eq, proj_add s _ _, project_bd h hw]
    funext i
    exact Int.zero_add _
  · intro e
    refine ⟨deformH s x.val + -deformH s y.val,
      level_add (forget_level h s _) (level_neg (forget_level h s _)),
      ColumnMaps.pure_add (pure_deform h x.property.2.1)
        (ColumnMaps.pure_neg (pure_deform h y.property.2.1)),?_⟩
    have a := lifted_cycle h x.property.1 x.property.2.2
    have b := lifted_cycle h y.property.1 y.property.2.2
    rw [e] at a
    change A s .X (deformH s x.val + -deformH s y.val) + y.val = x.val
    rw [preserve_sum, preserve_neg]
    apply ext
    intro i r
    have av := congrArg (fun t => t.val i r) a
    have bv := congrArg (fun t => t.val i r) b
    simp only [val_add, val_neg,d] at av bv ⊢
    omega

def readClass (h : Evidence) (s : St) (q : Int) : Homology s q → Coordinates s :=
  Quot.lift (fun x => projectH s x.val) (fun x y => (same_iff h x y).mp)

theorem read_mk (h : Evidence) {s : St} {q : Int} (v : Cycles s q) :
    readClass h s q (cls v) = projectH s v.val := rfl

theorem cls_iff (h : Evidence) {s : St} {q : Int} (x y : Cycles s q) :
    cls x = cls y ↔ Differs x y := by
  constructor
  · intro e
    exact (same_iff h x y).mpr (congrArg (readClass h s q) e)
  · exact Quot.sound

theorem read_injective (h : Evidence) (s : St) (q : Int) :
    Function.Injective (readClass h s q) := by
  intro x y
  refine Quot.inductionOn x ?_
  intro a
  refine Quot.inductionOn y ?_
  intro b e
  exact Quot.sound ((same_iff h a b).mpr e)

theorem read_onto (h : Evidence) (s : St) :
    Function.Surjective (readClass h s (deg s)) := by
  intro z
  exact ⟨cls ⟨liftH s z,whole_lift h s z,pure_lift h s z,cycle_lift h s z⟩,proj_lift h s z⟩

theorem trivial_else (h : Evidence) {s : St} {q : Int} (hne : q ≠ deg s)
    (x y : Homology s q) : x = y := by
  apply read_injective h s q
  refine Quot.inductionOn x ?_
  intro a
  refine Quot.inductionOn y ?_
  intro b
  exact (project_else h a.property.1 a.property.2.1 hne).trans
    (project_else h b.property.1 b.property.2.1 hne).symm

def zeroClass (s : St) (q : Int) : Homology s q :=
  cls ⟨0, by intro i r e; exact False.elim (e rfl),
    by intro i r e; exact False.elim (e rfl), preserve_zero s .X⟩

theorem project_plus (s : St) {q : Int} (x y : Cycles s q) :
    projectH s (x+y : Cycles s q).val = projectH s x.val + projectH s y.val :=
  proj_add s _ _

def addLeft (h : Evidence) {s : St} {q : Int} (x : Cycles s q) :
    Homology s q → Homology s q :=
  Quot.lift (fun y => cls (x+y)) (by
    intro y w e
    apply Quot.sound
    apply (same_iff h _ _).mpr
    rw [project_plus, project_plus, (same_iff h _ _).mp e])

def addClass (h : Evidence) (s : St) (q : Int) :
    Homology s q → Homology s q → Homology s q :=
  Quot.lift (addLeft h) (by
    intro x y e
    funext z
    refine Quot.inductionOn z ?_
    intro v
    change cls (x+v) = cls (y+v)
    apply Quot.sound
    apply (same_iff h _ _).mpr
    rw [project_plus, project_plus, (same_iff h _ _).mp e])

theorem class_add (h : Evidence) {s : St} {q : Int} (x y : Cycles s q) :
    addClass h s q (cls x) (cls y) = cls (x+y) := rfl

theorem class_project (h : Evidence) (s : St) (q : Int) (x y : Homology s q) :
    readClass h s q (addClass h s q x y) = readClass h s q x + readClass h s q y := by
  refine Quot.inductionOn x ?_
  intro a
  refine Quot.inductionOn y ?_
  intro b
  exact project_plus s a b

/-- An additive bijection from the cycles modulo boundaries to
integer functions on r coordinates. Addition is induced by cycles. -/
def FreeHomology (s : St) (q : Int) (r : Nat) :=
  ∃ (add : Homology s q → Homology s q → Homology s q)
    (f : Homology s q → Free r),
    (∀ x y : Cycles s q, add (cls x) (cls y) = cls (x+y)) ∧
    Function.Injective f ∧ Function.Surjective f ∧
    ∀ x y, f (add x y) = f x + f y

def StateHomology : Prop :=
  ∀ (s : St) (q : Int),
    FreeHomology s q (ThreeRanks.raw .ranks 0 q s)

theorem state_homology (h : Evidence) : StateHomology := by
  intro s q
  simp only [ThreeRanks.raw, ThreeRanks.terminal]
  split
  · next e =>
    subst q
    exact ⟨addClass h s _, readClass h s _, class_add h, read_injective h _ _,
      read_onto h s, class_project h _ _⟩
  · next e =>
    refine ⟨addClass h s q, fun _ => 0, class_add h, ?_, ?_, ?_⟩
    · intro x y _
      exact trivial_else h e x y
    · intro z
      refine ⟨zeroClass s q,?_⟩
      funext i
      exact Fin.elim0 i
    · intro x y
      funext i
      exact Fin.elim0 i

#print axioms state_homology
#print axioms cls_iff
#print axioms d_squared

end ColumnBlank
