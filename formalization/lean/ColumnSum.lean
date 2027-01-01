import ColumnCopies

/-!
The direct sum indexed by the successive lists of occurrences.
We take all cycles in one matching-size degree and quotient by
the full set of homogeneous boundaries one degree higher.
-/
namespace ColumnSum
open ColumnBlank (Free Cycles Differs cls)
open ColumnBranches (Block weight value)
open ThreeColumnData (Evidence)
open ThreeRanks (raw count)

def append {m n : Nat} (x : Free m) (y : Free n) : Free (m+n) := fun i =>
  if h : i.val < m then x ⟨i.val,h⟩ else y ⟨i.val-m,by omega⟩

def front {m n : Nat} (z : Free (m+n)) : Free m :=
  fun i => z ⟨i.val,by omega⟩

def back {m n : Nat} (z : Free (m+n)) : Free n :=
  fun i => z ⟨m+i.val,by omega⟩

theorem front_append {m n : Nat} (x : Free m) (y : Free n) :
    front (append x y) = x := by
  funext i
  simp [front,append,i.isLt]

theorem back_append {m n : Nat} (x : Free m) (y : Free n) :
    back (append x y) = y := by
  funext i
  simp [back,append,Nat.not_lt.mpr (Nat.le_add_right m i.val)]

theorem append_all {m n : Nat} (z : Free (m+n)) :
    append (front z) (back z) = z := by
  funext i
  unfold append front back
  split
  · rfl
  · congr 1
    apply Fin.ext
    simp only
    omega

theorem append_add {m n : Nat} (x u : Free m) (y v : Free n) :
    append (x+u) (y+v) = append x y + append u v := by
  funext i
  change _ = append x y i + append u v i
  unfold append
  split <;> rfl

/-- Present a quotient by its representatives, addition and
the relation of differing by a boundary. -/
structure Diagram where
  V : Type
  add : V → V → V
  rel : V → V → Prop

def zero : Diagram := ⟨Unit,fun _ _ => (),fun _ _ => True⟩

def direct (P Q : Diagram) : Diagram :=
  ⟨P.V × Q.V, fun x y => (P.add x.1 y.1,Q.add x.2 y.2),
    fun x y => P.rel x.1 y.1 ∧ Q.rel x.2 y.2⟩

def one (a : Block) (q : Int) : Diagram :=
  ⟨Cycles a.st (q-a.shift), (·+·), Differs⟩

def terms (q : Int) : List Block → Diagram
  | [] => zero
  | a::l => direct (one a q) (terms q l)

def Basis (P : Diagram) (n : Nat) : Prop :=
  ∃ f : P.V → Free n, Function.Surjective f ∧
    (∀ x y, f x = f y ↔ P.rel x y) ∧
    ∀ x y, f (P.add x y) = f x + f y

theorem zero_basis : Basis zero 0 := by
  refine ⟨fun _ => 0, ?_,fun _ _ => iff_of_true rfl trivial,?_⟩
  · intro z
    exact ⟨(),funext (fun i => Fin.elim0 i)⟩
  · intro _ _
    funext i
    exact Fin.elim0 i

theorem append_eq {m n : Nat} {x u : Free m} {y v : Free n}
    (hx : x = u) (hy : y = v) : append x y = append u v := by rw [hx,hy]

theorem direct_basis {P Q : Diagram} {m n : Nat} (p : Basis P m) (q : Basis Q n) :
    Basis (direct P Q) (m+n) := by
  obtain ⟨f,of',if',af⟩ := p
  obtain ⟨g,og,ig,ag⟩ := q
  refine ⟨fun x => append (f x.1) (g x.2), ?_, ?_, ?_⟩
  · intro z
    obtain ⟨x,hx⟩ := of' (front z)
    obtain ⟨y,hy⟩ := og (back z)
    exact ⟨(x,y), (append_eq hx hy).trans (append_all z)⟩
  · intro x y
    constructor
    · intro eq
      exact ⟨(if' _ _).mp (by simpa only [front_append] using congrArg front eq),
             (ig _ _).mp (by simpa only [back_append] using congrArg back eq)⟩
    · intro h
      exact append_eq ((if' _ _).mpr h.1) ((ig _ _).mpr h.2)
  · intro x y
    simp only [direct, af,ag,append_add]

theorem state_basis (ev : Evidence) (a : Block) (q : Int) :
    Basis (one a q) (value .ranks 0 q a) := by
  obtain ⟨plus,f,act,hf,onto,add⟩ := ColumnBlank.state_homology ev a.st (q-a.shift)
  refine ⟨fun x => f (cls x), ?_,?_,?_⟩
  · intro z
    obtain ⟨v,hv⟩ := onto z
    change ∃ x : Cycles a.st (q-a.shift), f (cls x) = z
    revert hv
    refine Quot.inductionOn v ?_
    exact fun x e => ⟨x,e⟩
  · intro x y
    exact Iff.trans (show f (cls x) = f (cls y) ↔ cls x = cls y from
      ⟨fun e => hf e,fun e => congrArg f e⟩) (ColumnBlank.cls_iff ev x y)
  · intro x y
    exact (congrArg f (act x y).symm).trans (add _ _)

theorem sum_basis (ev : Evidence) (q : Int) (l : List Block) :
    Basis (terms q l) (weight (value .ranks 0 q) l) := by
  induction l with
  | nil => exact zero_basis
  | cons a t ih => exact direct_basis (state_basis ev a q) ih

def clsOf (P : Diagram) (x : P.V) : Quot P.rel := Quot.mk P.rel x

def FreeOn (P : Diagram) (n : Nat) :=
  ∃ (plus : Quot P.rel → Quot P.rel → Quot P.rel) (f : Quot P.rel → Free n),
    (∀ x y, plus (clsOf P x) (clsOf P y) = clsOf P (P.add x y)) ∧
    Function.Injective f ∧ Function.Surjective f ∧
    ∀ x y, f (plus x y) = f x + f y

theorem quotient {P : Diagram} {n : Nat} (b : Basis P n) : FreeOn P n := by
  obtain ⟨f,onto,ker,adds⟩ := b
  let g := Quot.lift (r:=P.rel) f (fun x y => (ker x y).mpr)
  have inj : Function.Injective g := by
    intro x y
    refine Quot.inductionOn x ?_
    intro v
    refine Quot.inductionOn y ?_
    intro w eq
    exact Quot.sound ((ker v w).mp eq)
  have sur : Function.Surjective g := by
    intro z
    obtain ⟨v,e⟩ := onto z
    exact ⟨clsOf P v,e⟩
  let lift := fun z => Classical.choose (sur z)
  let plus := fun x y => lift (g x + g y)
  have add : ∀ x y, g (plus x y) = g x + g y :=
    fun x y => Classical.choose_spec (sur (g x + g y))
  refine ⟨plus,g,?_,inj,sur,add⟩
  intro v w
  apply inj
  rw [add]
  exact (adds v w).symm

def states (n : Nat) (q : Int) : Diagram := terms q (ColumnHandoff.iter n)

def EveryLength :=
  ∀ (n : Nat) (q : Int),
    FreeOn (states n q) (count .ranks n (q-n) .J)

theorem full_sum (ev : Evidence) : EveryLength := by
  intro n q
  have h := sum_basis ev q (ColumnHandoff.iter n)
  rw [ColumnHandoff.coefficient, ThreeRanks.normalized] at h
  simpa [states,ThreeRanks.deg] using quotient h

#print axioms full_sum
end ColumnSum
