import GridTheorem

/- Independent checks on the public presentation. The only use of the
   column words below is to enumerate a finite list of basis elements. -/
namespace Referee
open GridPresentation
open ColumnSpace.Grid (Vertex Edge edge inside distance touches disjoint)
open Classical

def rightOrDown (a b : Vertex) : Prop :=
  (a.1 = b.1 ∧ a.2 + 1 = b.2) ∨ (a.2 = b.2 ∧ a.1.val + 1 = b.1.val)

theorem edges_exactly (n : Nat) (a b : Vertex) :
    edge n (a,b) ↔ (1 ≤ a.2 ∧ a.2 ≤ n) ∧ (1 ≤ b.2 ∧ b.2 ≤ n) ∧ rightOrDown a b := by
  simp only [edge, inside, distance, rightOrDown, Fin.ext_iff]
  omega

theorem pair_exactly (a b : Edge) :
    disjoint a b ↔ a.1 ≠ b.1 ∧ a.1 ≠ b.2 ∧ a.2 ≠ b.1 ∧ a.2 ≠ b.2 := by
  simp only [disjoint,touches]
  grind

theorem no_key_ties {n : Nat} {e f : Edge}
    (a : edge n e) (b : edge n f) (k : key e = key f) : e = f := by
  rcases e with ⟨⟨r,c⟩,⟨s,d⟩⟩
  rcases f with ⟨⟨t,u⟩,⟨v,w⟩⟩
  rw [edges_exactly] at a b
  simp only [rightOrDown, key, Prod.mk.injEq, Fin.ext_iff] at a b k ⊢
  split at k <;> split at k <;> omega

open ColumnSpace.Grid (edges words all_words words_once unique_word select sum_zero)
variable {n : Nat} {q : Int}

noncomputable def faces (n : Nat) (q : Int) : List Face :=
  ((words n).map (edges n)).filter (fun l => decide (Legal n q l))

theorem covers {l : Face} : l ∈ faces n q ↔ Legal n q l := by
  simp only [faces, List.mem_filter, List.mem_map, decide_eq_true_eq]
  constructor
  · exact And.right
  · intro h
    obtain ⟨w, hw⟩ := represents h
    exact ⟨⟨w, all_words n w, hw⟩, h⟩

theorem once (n : Nat) (q : Int) : (faces n q).Nodup := by
  unfold faces
  apply List.Pairwise.filter
  rw [List.pairwise_map]
  apply List.Pairwise.imp _ (words_once n)
  intro u v h e
  exact h (unique_word _ _ _ (List.Perm.of_eq e))

abbrev Value := Face → Int

def Supported (n : Nat) (q : Int) (v : Value) : Prop :=
  ∀ t, ¬Legal n q t → v t = 0

def incidence (l t : Face) : Int :=
  ((List.range l.length).map fun i =>
    if l.eraseIdx i = t then (-1 : Int)^i else 0).sum

noncomputable def d (n : Nat) (q : Int) (v : Value) (t : Face) : Int :=
  ((faces n q).map fun l => v l * incidence l t).sum

theorem d_add (n : Nat) (q : Int) (x y : Value) (t : Face) :
    d n q (fun s => x s + y s) t = d n q x t + d n q y t := by
  unfold d
  generalize faces n q = l
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [List.map_cons,List.sum_cons,ih]
    rw [Int.add_mul]
    omega

theorem d_agrees {c : Chain} (h : Valid n q c) (t : Face) :
    d n q (coeff c) t = del c t := by
  induction c with
  | nil =>
    exact sum_zero (fun _ _ => by simp [coeff])
  | cons a c ih =>
    rcases a with ⟨r,l⟩
    have a : Legal n q l := h _ (List.mem_cons_self ..)
    have b : Valid n q c := fun v e => h v (.tail _ e)
    have e : coeff ((r,l)::c) = fun s => (if l = s then r else 0) + coeff c s := by
      funext s
      simp only [coeff, List.map_cons,List.sum_cons]
    rw [e,d_add,ih b]
    have k : d n q (fun s => if l = s then r else 0) t = r * incidence l t := by
      unfold d
      rw [select (once n q) (covers.mpr a) _ (fun v _ hne => by simp [Ne.symm hne])]
      simp
    rw [k]
    rfl

noncomputable def listOf (n : Nat) (q : Int) (x : Value) : Chain :=
  (faces n q).map fun l => (x l,l)

theorem list_valid (n : Nat) (q : Int) (x : Value) : Valid n q (listOf n q x) := by
  intro a h
  obtain ⟨l,e,rfl⟩ := List.mem_map.mp h
  exact covers.mp e

theorem list_coeff {x : Value} (h : Supported n q x) : coeff (listOf n q x) = x := by
  funext t
  by_cases ht : Legal n q t
  · simp only [coeff,listOf,List.map_map,Function.comp_def]
    rw [select (once n q) (covers.mpr ht) _ (fun v _ hne => by simp [hne]),ite_eq_left rfl]
  · exact (coeff_out (list_valid n q x) ht).trans (h _ ht).symm

theorem supported_coeff {c : Chain} (h : Valid n q c) : Supported n q (coeff c) :=
  fun _ a => coeff_out h a

theorem d_squared {x : Value} (h : Supported n q x) :
    Supported n (q-1) (d n q x) ∧ ∀ t, d n (q-1) (d n q x) t = 0 := by
  have g := list_valid n q x
  obtain ⟨b, hb⟩ := is_cycle_boundary g
  have e : d n q x = coeff b.val := by
    funext t
    rw [hb,←d_agrees g,list_coeff h]
  rw [e]
  exact ⟨supported_coeff b.property.1,fun t => (d_agrees b.property.1 t).trans (b.property.2 t)⟩

def Z (n : Nat) (q : Int) := {x : Value // Supported n q x ∧ ∀ t, d n q x t = 0}

def add (x y : Z n q) : Z n q :=
  ⟨fun t => x.val t + y.val t, fun t h => by simp [x.property.1 t h,y.property.1 t h],
   fun t => by rw [d_add,x.property.2,y.property.2]; rfl⟩

def differs (x y : Z n q) : Prop :=
  ∃ z : Value, Supported n (q+1) z ∧ ∀ t, d n (q+1) z t + y.val t = x.val t

noncomputable def asList (x : Z n q) : Cycle n q :=
  ⟨listOf n q x.val, list_valid n q x.val, by
    intro t
    rw [←d_agrees (list_valid n q x.val),list_coeff x.property.1,x.property.2]⟩

theorem asList_coeff (x : Z n q) : coeff (asList x).val = x.val := list_coeff x.property.1

theorem exact_direct (x y : Z n q) :
    cls (asList x) = cls (asList y) ↔ differs x y := by
  rw [quotient_exact]
  constructor
  · rintro ⟨z,h,e⟩
    refine ⟨coeff z,supported_coeff h,fun t => ?_⟩
    specialize e t
    rw [asList_coeff,asList_coeff] at e
    rw [d_agrees h,e]
  · rintro ⟨z,h,e⟩
    refine ⟨listOf n (q+1) z,list_valid n (q+1) z,fun t => ?_⟩
    rw [←d_agrees (list_valid n (q+1) z),list_coeff h,asList_coeff,asList_coeff]
    exact e t

theorem eq_of_coeff {x y : Cycle n q} (h : coeff x.val = coeff y.val) : cls x = cls y := by
  apply quotient_exact _ _ |>.mpr
  refine ⟨[],by simp [Valid],fun t => ?_⟩
  simp [del,h]

theorem onto_direct (n : Nat) (q : Int) :
    Function.Surjective (fun x : Z n q => cls (asList x)) := by
  intro a
  refine Quot.inductionOn a ?_
  intro v
  let x : Z n q := ⟨coeff v.val,supported_coeff v.property.1,fun t =>
    (d_agrees v.property.1 t).trans (v.property.2 t)⟩
  exact ⟨x,eq_of_coeff (asList_coeff x)⟩

theorem plus_direct (x y : Z n q) :
    cls (asList (add x y)) = cls (GridPresentation.plus (asList x) (asList y)) := by
  apply eq_of_coeff
  funext t
  change coeff (asList _).val t = coeff ((asList x).val ++ (asList y).val) t
  rw [coeff_append, asList_coeff, asList_coeff, asList_coeff]
  rfl

def DirectBasis (n : Nat) (q : Int) (r : Nat) : Prop :=
  ∃ b : Z n q → Fin r → Int, Function.Surjective b ∧
    (∀ x y, b x = b y ↔ differs x y) ∧
    ∀ x y i, b (add x y) i = b x i + b y i

theorem direct {r : Nat} (h : FreeOfRank n q r) : DirectBasis n q r := by
  obtain ⟨op,f,act,inj,sur,lin⟩ := h
  refine ⟨fun x => f (cls (asList x)),?_,?_,?_⟩
  · intro z
    obtain ⟨x,hx⟩ := sur z
    obtain ⟨y,hy⟩ := onto_direct n q x
    exact ⟨y,(congrArg f hy).trans hx⟩
  · intro x y
    exact (show f (cls (asList x)) = f (cls (asList y)) ↔ cls (asList x) = cls (asList y)
      from ⟨fun e => inj e, congrArg f⟩).trans (exact_direct x y)
  · intro x y i
    simp only [plus_direct,←act,lin]

theorem by_dimension :
    ∃ f, Series f ∧ (∀ g, Series g → g = f) ∧
      ∀ (n : Nat) (m : Int), 0 ≤ f (m+1-n) n ∧
        DirectBasis n (m+1) (f (m+1-n) n).toNat ∧
        ((∃ x y : Z n (m+1), ¬differs x y) ↔
          (n : Int)-1 ≤ m ∧ m ≤ (n : Int)-1+(n : Int)/10) := by
  obtain ⟨f, hf, hu, a⟩ := classification
  refine ⟨f,hf,hu,fun n m => ?_⟩
  specialize a n (m+1-n)
  rw [show (n : Int)+(m+1-n) = m+1 by omega] at a
  refine ⟨a.1,direct a.2.1,?_⟩
  have p : (∃ x y : Z n (m+1), ¬differs x y) ↔ Nonzero n (m+1) := by
    constructor
    · rintro ⟨x,y,e⟩
      exact ⟨cls (asList x),cls (asList y),fun h => e ((exact_direct x y).mp h)⟩
    · rintro ⟨x,y,e⟩
      obtain ⟨u, rfl⟩ := onto_direct n (m+1) x
      obtain ⟨v, rfl⟩ := onto_direct n (m+1) y
      exact ⟨u,v,fun h => e ((exact_direct u v).mpr h)⟩
  rw [p,a.2.2]
  omega

#print axioms edges_exactly
#print axioms pair_exactly
#print axioms no_key_ties
#print axioms d_squared
#print axioms by_dimension
end Referee
