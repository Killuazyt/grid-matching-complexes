import Std

/-!
Two independent integral 10-cocycles on the open 3 by 10 matching complex,
plus a decision tree predicate on its prefixes. The file uses only Std.
The results of the pairing argument are two_maximal, alternating_cocycles,
pairing_matrix and independent. No Morse calculation is assumed.

The optional script experiments/verification/check_threshold.py appends
kernel-checked derivations in the predicate Cells for lengths 1 through 10.
Each set of edges is a natural-number bit mask.
Entry k of the coefficient list records terminal contributions of size k.
Only these combinatorial data, not the topological interpretation, are formalized.
-/

namespace ThreeStripTree

abbrev Edge := Nat × Nat

/-- Column-major numbering, including only edges of the open rectangle. -/
def edgeList : List Edge :=
  (List.range 10).flatMap fun j =>
    let v := 3*j
    if j < 9 then
      [(v, v+1),(v, v+3),(v+2, v+5),(v+1, v+2),(v+1, v+4)]
    else [(v,v+1),(v+1,v+2)]

def edge (i : Nat) : Edge := edgeList[i]?.getD (0,0)
def bit (i : Nat) := 1 <<< i

def select (ok : Edge → Bool) :=
  (List.range edgeList.length).foldl (fun mask i =>
    if ok (edge i) then mask ||| bit i else mask) 0

def grid (n : Nat) := select fun e => e.1 < 3*n && e.2 < 3*n

def closed (i : Nat) :=
  let e := edge i
  select fun f => e.1 == f.1 || e.2 == f.1 || e.1 == f.2 || e.2 == f.2

def add : List Nat → List Nat → List Nat
  | [], ys => ys
  | xs, [] => xs
  | x :: xs, y :: ys => (x+y) :: add xs ys

def attach (d l : List Nat) := add d (if l.isEmpty then [] else 0 :: l)

/-- Formal derivations. All masks use valid edges only.
A legal deletion always leaves another edge.
In the third rule the right premise discards the chosen edge and its
whole closed neighborhood. No rule refers to an expected answer. -/
inductive Cells : Nat → List Nat → Prop where
  | empty : Cells 0 [1]
  | cone (s i : Nat)
      (h : s < bit edgeList.length ∧ i < edgeList.length ∧ s &&& closed i = bit i) : Cells s []
  | split (s i : Nat) {d l : List Nat}
      (h : s < bit edgeList.length ∧ i < edgeList.length ∧ s &&& bit i = bit i ∧ s ≠ bit i)
      (hd : Cells (s ^^^ bit i) d)
      (hl : Cells (s ^^^ (s &&& closed i)) l) :
      Cells s (attach d l)

theorem Cells.valid_mask {s : Nat} {p : List Nat} (deriv : Cells s p) :
    s < bit edgeList.length := by
  cases deriv with
  | empty => decide +kernel
  | cone _ _ h => exact h.1
  | split _ _ h _ _ => exact h.1

#print axioms Cells.valid_mask
end ThreeStripTree

namespace StripWitness

/-! An ordered simplex is a list of edge indices. A block is an integer
chain. We use evaluation on arbitrary functions on lists, so the join
calculation does not require expanding 12^3 * 2^2 terms. -/

abbrev Face := List Nat
abbrev Term := Face × Int
abbrev Block := List Term
abbrev Rule := Face → Int

/-- Coboundary by deleting successive entries with alternating signs. -/
def boundary (f : Rule) : Face → Int
  | [] => 0
  | v :: vs => f vs - boundary (fun u => f (v :: u)) vs

def pair (z : Block) (f : Rule) : Int :=
  (z.map (fun p => p.2 * f p.1)).sum

def Closed (z : Block) := ∀ f : Rule, pair z (boundary f) = 0

/-- Oriented square antiprism on the edges of an eight-cycle. -/
def octagon (a b c d e f g h : Nat) : Block :=
  [([a,c,f],1),([c,f,h],-1),([a,d,f],-1),([a,c,e],-1),([b,f,h],1),
   ([c,e,h],1),([b,d,f],1),([a,d,g],1),([a,e,g],-1),([b,e,h],-1),
   ([b,d,g],-1),([b,e,g],1)]

def path (a b : Nat) : Block := [([a],-1),([b],1)]

theorem octagon_closed (a b c d e f g h : Nat) :
    Closed (octagon a b c d e f g h) := by
  intro φ
  simp [pair,octagon,boundary,Int.neg_mul,Int.one_mul]
  omega

theorem path_closed (a b : Nat) : Closed (path a b) := by
  intro φ
  simp [pair,path,boundary,Int.neg_mul,Int.one_mul]
  omega

theorem pair_sub (z : Block) (f g : Rule) :
    pair z (fun s => f s - g s) = pair z f - pair z g := by
  induction z with
  | nil => simp [pair]
  | cons p z ih =>
    simp only [pair, List.map_cons,List.sum_cons, Int.mul_sub] at *
    omega

abbrev Piece := Block × Face

def eval : List Piece → Rule → Int
  | [], f => f []
  | (z, _) :: parts, f => pair z fun s => eval parts fun t => f (s ++ t)

theorem eval_sub (p : List Piece) (f g : Rule) :
    eval p (fun u => f u - g u) = eval p f - eval p g := by
  induction p generalizing f g with
  | nil => rfl
  | cons b p ih =>
    rcases b with ⟨z, a⟩
    simp only [eval, ih, pair_sub]

theorem append_boundary (p : List Piece)
    (hc : ∀ f, eval p (boundary f) = 0) (s : Face) (f : Rule) :
    eval p (fun u => boundary f (s ++ u)) =
    boundary (fun r => eval p fun u => f (r ++ u)) s := by
  induction s generalizing f with
  | nil => simpa [boundary] using hc f
  | cons a s ih =>
    simp only [List.cons_append,boundary,eval_sub]
    rw [ih (fun t => f (a :: t))]

theorem join_closed (p : List Piece) (h : ∀ b ∈ p, Closed b.1) :
    ∀ f, eval p (boundary f) = 0 := by
  induction p with
  | nil => intro f; rfl
  | cons b p ih =>
    rcases b with ⟨z,a⟩
    have hc := ih (fun t ht => h t (List.mem_cons_of_mem _ ht))
    intro f
    simp only [eval, append_boundary p hc]
    exact h (z,a) (List.mem_cons_self) _

/-- A cochain on ordered faces is supported at the chosen tuple if
on each product simplex it takes the specified value at just that tuple. -/
def Supported : List Piece → Rule → Int → Prop
  | [], f, k => f [] = k
  | (z, a) :: p, f, k =>
      ∀ t ∈ z, Supported p (fun u => f (t.1 ++ u)) (if t.1 = a then k else 0)

def marked (b : Piece) : Int := pair b.1 (fun u => if u = b.2 then 1 else 0)

theorem pair_congr (z : Block) (f g : Rule)
    (h : ∀ t ∈ z, f t.1 = g t.1) : pair z f = pair z g := by
  unfold pair
  congr 1
  exact List.map_congr_left (fun t ht => by rw [h t ht])

theorem pair_weight (z : Block) (a : Face) (k : Int) :
    pair z (fun u => if u = a then k else 0) = marked (z,a) * k := by
  induction z with
  | nil => simp [marked,pair]
  | cons t z ih =>
    simp only [marked,pair,List.map_cons,List.sum_cons,Int.add_mul] at *
    rw [ih]
    split <;> simp

theorem eval_supported (p : List Piece) (f : Rule) (k : Int)
    (h : Supported p f k) (hm : ∀ b ∈ p, marked b = 1) :
    eval p f = k := by
  induction p generalizing f k with
  | nil => exact h
  | cons b p ih =>
    rcases b with ⟨z,a⟩
    have hp := fun t ht => hm t (List.mem_cons_of_mem _ ht)
    rw [eval]
    rw [pair_congr z _ (fun u => if u = a then k else 0) (fun t ht => ih _ _ (h t ht) hp)]
    rw [pair_weight, hm _ List.mem_cons_self, Int.one_mul]

theorem no_primitive (p : List Piece) (hc : ∀ b ∈ p, Closed b.1)
    (hm : ∀ b ∈ p, marked b = 1) (f : Rule) (k : Int)
    (h : Supported p (boundary f) k) : k = 0 :=
  (eval_supported p (boundary f) k h hm).symm.trans (join_closed p hc f)

def ring8 (a b c d e f g h : Nat) : Piece :=
  (octagon a b c d e f g h, [a,c,f])
def path3 (a b : Nat) : Piece := (path a b, [b])

/-- Cyclic edge orders in the diagram, followed by the two paths in the top row.
The reflection of the entire pattern gives the second product. -/
def upper : List Piece :=
  [ring8 9 5 1 0 3 2 7 13, ring8 24 19 18 17 22 27 33 29,
   ring8 42 46 45 41 40 39 38 37, path3 11 16, path3 26 31]

def lower : List Piece :=
  [ring8 9 8 2 3 0 1 6 10, ring8 24 19 15 16 21 26 30 29,
   ring8 41 45 46 42 43 39 35 36, path3 12 17, path3 27 32]

theorem no_primitive_upper (f : Rule) (k : Int) (h : Supported upper (boundary f) k) : k = 0 := by
  refine no_primitive _ ?_ ?_ f k h
  · simp [upper,ring8,path3,octagon_closed,path_closed]
  · simp only [upper,List.forall_mem_cons]
    decide +kernel

theorem no_primitive_lower (f : Rule) (k : Int) (h : Supported lower (boundary f) k) : k = 0 := by
  refine no_primitive _ ?_ ?_ f k h
  · simp [lower,ring8,path3,octagon_closed,path_closed]
  · simp only [lower,List.forall_mem_cons]
    decide +kernel
#print axioms no_primitive_upper
#print axioms no_primitive_lower

def vertices (s : Face) : List Nat :=
  s.flatMap fun i => [(ThreeStripTree.edge i).1,(ThreeStripTree.edge i).2]

abbrev Legal (s : Face) : Prop :=
  (∀ i ∈ s, i < ThreeStripTree.edgeList.length) ∧ (vertices s).Nodup

def chosen (p : List Piece) : Face := p.flatMap Prod.snd
def alphabet (p : List Piece) : Face := p.flatMap (fun b => b.1.flatMap Prod.fst)

def Words : List Piece → Face → Prop
  | [], s => s = []
  | b :: p, s => ∃ t ∈ b.1, ∃ u, Words p u ∧ s = t.1 ++ u

theorem in_alphabet (p : List Piece) (s : Face) (h : Words p s) : s ⊆ alphabet p := by
  induction p generalizing s with
  | nil => simp only [Words] at h; simp [h]
  | cons b p ih =>
    obtain ⟨t, ht, u, hu, rfl⟩ := h
    intro i hi
    simp only [alphabet, List.flatMap_cons,List.mem_append]
    rcases List.mem_append.mp hi with hi | hi
    · exact Or.inl (List.mem_flatMap.mpr ⟨t,ht,hi⟩)
    · exact Or.inr (ih u hu hi)

theorem vertices_mono {u v : Face} (h : u ⊆ v) : vertices u ⊆ vertices v := by
  intro i hi
  obtain ⟨j, hj, hji⟩ := List.mem_flatMap.mp hi
  exact List.mem_flatMap.mpr ⟨j, h hj, hji⟩

def Valid : List Piece → Prop
  | [] => True
  | b :: p =>
    Valid p ∧
    (∀ t ∈ b.1, Legal t.1 ∧ t.1.length = b.2.length ∧
      (b.2 ⊆ t.1 → t.1 = b.2) ∧
      ∀ v ∈ vertices t.1, v ∉ vertices (alphabet p)) ∧
    (∀ i ∈ b.2, i ∉ alphabet p) ∧
    (∀ i ∈ chosen p, i ∉ b.1.flatMap Prod.fst)

theorem valid_words (p : List Piece) (hv : Valid p) (s : Face) (h : Words p s) :
    Legal s ∧ s.length = (chosen p).length ∧ (chosen p ⊆ s → s = chosen p) := by
  induction p generalizing s with
  | nil => rw [show s = [] from h]; simp [chosen, Legal, vertices]
  | cons b p ih =>
    obtain ⟨t,ht,u,hu,rfl⟩ := h
    obtain ⟨hp,hb,hL,hR⟩ := hv
    obtain ⟨⟨he,hn⟩, hl, hs, hd⟩ := hb t ht
    obtain ⟨⟨he',hn'⟩, hl', hs'⟩ := ih hp u hu
    have hu' := in_alphabet p u hu
    have hch : chosen (b :: p) = b.2 ++ chosen p := rfl
    rw [hch]
    refine ⟨⟨?_,?_⟩,by simp only [List.length_append, hl,hl'],?_⟩
    · intro i hi
      exact (List.mem_append.mp hi).elim (he i) (he' i)
    · rw [show vertices (t.1 ++ u) = vertices t.1 ++ vertices u from
           List.flatMap_append,List.nodup_append]
      exact ⟨hn,hn',fun i hi j hj eq => hd i hi (eq.symm ▸ vertices_mono hu' hj)⟩
    · intro hsub
      have h1 : b.2 ⊆ t.1 := by
        intro i hi
        exact (List.mem_append.mp (hsub (List.mem_append.mpr (.inl hi)))).resolve_right
          (fun hh => hL i hi (hu' hh))
      have h2 : chosen p ⊆ u := by
        intro i hi
        exact (List.mem_append.mp (hsub (List.mem_append.mpr (.inr hi)))).resolve_left
          (fun hh => hR i hi (List.mem_flatMap.mpr ⟨t,ht,hh⟩))
      rw [hs h1, hs' h2]

theorem support_from_words (p : List Piece) (hv : Valid p) (f : Rule) (k : Int)
    (hz : ∀ u, Words p u → f u = if u = chosen p then k else 0) :
    Supported p f k := by
  induction p generalizing f k with
  | nil => simpa [chosen,Supported] using hz [] rfl
  | cons b p ih =>
    obtain ⟨hp,hb,_,_⟩ := hv
    rcases b with ⟨z,a⟩
    intro t ht
    refine ih hp _ _ ?_
    intro u hu
    have h := hz (t.1 ++ u) ⟨t,ht,u,hu,rfl⟩
    have hl : t.1.length = a.length := (hb t ht).2.1
    have hh : chosen ((z,a)::p) = a ++ chosen p := rfl
    rw [hh] at h
    have iff1 : (t.1 ++ u = a ++ chosen p) ↔ t.1 = a ∧ u = chosen p :=
      ⟨fun e => List.append_inj e hl, fun ⟨h1,h2⟩ => by rw [h1,h2]⟩
    rw [h]
    by_cases ht' : t.1 = a <;> by_cases hu' : u = chosen p <;> simp [iff1,ht',hu']

set_option synthInstance.maxSize 4096 in
set_option maxHeartbeats 4000000 in
theorem valid_upper : Valid upper := by
  simp only [upper,Valid,Legal]
  decide +kernel

set_option synthInstance.maxSize 4096 in
set_option maxHeartbeats 4000000 in
theorem valid_lower : Valid lower := by
  simp only [lower,Valid,Legal]
  decide +kernel

/-- If a coboundary on ordered eleven-edge matchings vanishes outside
the two selected underlying sets, its value on each marked ordering is zero.
No alternating assumption is needed on the primitive. -/
def Away (f : Rule) : Prop :=
  ∀ w, Legal w → w.length = 11 →
    ¬chosen upper ⊆ w → ¬chosen lower ⊆ w → boundary f w = 0

theorem exclusive :
    ¬chosen upper ⊆ alphabet lower ∧ ¬chosen lower ⊆ alphabet upper := by
  decide +kernel

theorem supported_upper (f : Rule) (h : Away f) :
    Supported upper (boundary f) (boundary f (chosen upper)) := by
  apply support_from_words upper valid_upper
  intro s hs
  obtain ⟨hle,hln,hinc⟩ := valid_words upper valid_upper s hs
  split
  · next heq => rw [heq]
  · next hne =>
      exact h s hle (hln.trans (by decide +kernel)) (fun hsub => hne (hinc hsub))
        (fun hsub => exclusive.2 (List.Subset.trans hsub (in_alphabet upper s hs)))

theorem supported_lower (f : Rule) (h : Away f) :
    Supported lower (boundary f) (boundary f (chosen lower)) := by
  apply support_from_words lower valid_lower
  intro s hs
  obtain ⟨hle,hln,hinc⟩ := valid_words lower valid_lower s hs
  split
  · next heq => rw [heq]
  · next hne =>
      exact h s hle (hln.trans (by decide +kernel))
        (fun hsub => exclusive.1 (List.Subset.trans hsub (in_alphabet lower s hs)))
        (fun hsub => hne (hinc hsub))

theorem two_obstructions (f : Rule) (h : Away f) :
    boundary f (chosen upper) = 0 ∧ boundary f (chosen lower) = 0 :=
  ⟨no_primitive_upper _ _ (supported_upper f h),
   no_primitive_lower _ _ (supported_lower f h)⟩

/-- Test maximality against all 47 grid edges, including all unused chords. -/
abbrev Maximal (s : Face) : Prop :=
  Legal s ∧ s.length = 11 ∧
  (∀ i ∈ List.range ThreeStripTree.edgeList.length, ¬Legal (i :: s)) ∧
  (∀ v ∈ [27,28,29], v ∈ vertices s)

theorem two_maximal : Maximal (chosen upper) ∧ Maximal (chosen lower) := by
  unfold Maximal Legal
  decide +kernel

#print axioms two_obstructions
#print axioms two_maximal
/-! The cochain dual to a maximal simplex. -/

def inversions : Face → Nat
  | [] => 0
  | x :: xs => (xs.filter (· < x)).length + inversions xs

def sign (s : Face) : Int := (-1) ^ inversions s

theorem sign_one (s : Face) : sign s * sign s = 1 := by
  unfold sign
  generalize inversions s = n
  induction n with
  | zero => decide
  | succ n ih =>
      rw [Int.pow_succ]
      simp [Int.mul_neg, Int.neg_mul, ih]

theorem sign_swap (l : Face) (a b : Nat) (r : Face) (h : a ≠ b) :
    sign (l ++ a :: b :: r) = -sign (l ++ b :: a :: r) := by
  induction l with
  | nil =>
    simp only [sign, List.nil_append]
    have e : inversions (a :: b :: r) + 1 = inversions (b :: a :: r) ∨
             inversions (a :: b :: r) = inversions (b :: a :: r) + 1 := by
      by_cases hab : a < b
      · have hba : ¬ b < a := by omega
        simp [inversions, hab, hba]
        omega
      · have hba : b < a := by omega
        simp [inversions, hab, hba]
        omega
    rcases e with e | e
    · rw [← e, Int.pow_succ]; simp
    · rw [e, Int.pow_succ]; simp
  | cons x l ih =>
    have p := (List.Perm.swap b a r).append_left l
    have eq := (p.filter (fun y => decide (y < x))).length_eq
    unfold sign at *
    simp only [List.cons_append, inversions, Int.pow_add]
    rw [eq, ih, Int.mul_neg]

def dual (z : Face) (s : Face) : Int :=
  if s.Perm z then sign s * sign z else 0

def Alternating (f : Rule) : Prop :=
  ∀ (l r : Face) (a b : Nat), a ≠ b → f (l ++ a :: b :: r) = -f (l ++ b :: a :: r)

theorem dual_alternating (z : Face) : Alternating (dual z) := by
  intro l r a b h
  have p := (List.Perm.swap b a r).append_left l
  have iff1 : (l ++ a :: b :: r).Perm z ↔ (l ++ b :: a :: r).Perm z :=
    ⟨fun w => p.symm.trans w, fun w => p.trans w⟩
  unfold dual
  simp only [iff1, sign_swap _ _ _ _ h]
  split <;> simp [Int.neg_mul]

theorem dual_self (s : Face) : dual s s = 1 := by
  simp [dual, List.Perm.refl, sign_one]

theorem dual_absent (z s : Face) (h : ¬z ⊆ s) : dual z s = 0 := by
  have hn : ¬s.Perm z := fun p => h (fun _ hi => p.mem_iff.mpr hi)
  simp [dual,hn]

theorem boundary_zero (s : Face) (f : Rule)
    (h : ∀ i t, s.Perm (i :: t) → f t = 0) : boundary f s = 0 := by
  induction s generalizing f with
  | nil => rfl
  | cons a s ih =>
    rw [boundary, h a s (List.Perm.refl _)]
    have hz : boundary (fun u => f (a :: u)) s = 0 := by
      apply ih
      intro i u p
      exact h i (a :: u) ((p.cons a).trans (List.Perm.swap i a u))
    rw [hz, Int.sub_zero]

theorem legal_perm {s t : Face} (h : Legal s) (p : s.Perm t) : Legal t :=
  ⟨fun i hi => h.1 i (p.mem_iff.mpr hi),
   (List.Perm.flatMap_right _ p).nodup h.2⟩

theorem dual_cocycle (z : Face) (h : Maximal z) (s : Face) (hs : Legal s) :
    boundary (dual z) s = 0 := by
  apply boundary_zero
  intro i t p
  unfold dual
  split
  · next ht =>
    have hleg := legal_perm hs (p.trans (ht.cons i))
    have hi := List.mem_range.mpr (hleg.1 i List.mem_cons_self)
    exact False.elim (h.2.2.1 i hi hleg)
  · rfl

def first : Rule := dual (chosen upper)
def second : Rule := dual (chosen lower)

/-- One marked product has fundamental coefficient one at its own marker.
An exclusion check between the two products then computes the entire pairing. -/
theorem pair_self (p : List Piece) (hv : Valid p)
    (hm : ∀ b ∈ p, marked b = 1) : eval p (dual (chosen p)) = 1 := by
  apply eval_supported p _ _ _ hm
  apply support_from_words p hv
  intro s hs
  split
  · next heq => rw [heq, dual_self]
  · next hne =>
    exact dual_absent _ _ (fun h => hne ((valid_words p hv s hs).2.2 h))

theorem pair_other (p : List Piece) (hv : Valid p) (z : Face)
    (hm : ∀ b ∈ p, marked b = 1) (h : ¬z ⊆ alphabet p) :
    eval p (dual z) = 0 := by
  apply eval_supported p _ _ _ hm
  apply support_from_words p hv
  intro s hs
  have hz : ¬z ⊆ s := fun i => h (List.Subset.trans i (in_alphabet p s hs))
  simp [dual_absent z s hz]

theorem pairing_matrix :
    eval upper first = 1 ∧ eval upper second = 0 ∧
    eval lower first = 0 ∧ eval lower second = 1 := by
  have u : ∀ b ∈ upper, marked b = 1 := by
    simp only [upper, List.forall_mem_cons]
    decide +kernel
  have l : ∀ b ∈ lower, marked b = 1 := by
    simp only [lower, List.forall_mem_cons]
    decide +kernel
  exact ⟨pair_self _ valid_upper u, pair_other _ valid_upper _ u exclusive.2,
         pair_other _ valid_lower _ l exclusive.1, pair_self _ valid_lower l⟩

theorem alternating_cocycles :
    Alternating first ∧ Alternating second ∧
    (∀ s, Legal s → boundary first s = 0 ∧ boundary second s = 0) :=
  ⟨dual_alternating _, dual_alternating _, fun s hs =>
   ⟨dual_cocycle _ two_maximal.1 s hs, dual_cocycle _ two_maximal.2 s hs⟩⟩

/-- Even an unrestricted rule on ordered ten-edge matchings cannot
produce a nontrivial integral linear combination of the duals. -/
theorem independent (a b : Int) (f : Rule)
    (hc : ∀ w, Legal w → w.length = 11 →
        boundary f w = a * first w + b * second w) : a = 0 ∧ b = 0 := by
  have h : Away f := by
    intro w hw hl hu hd
    rw [hc w hw hl]
    simp only [first, second, dual_absent _ _ hu, dual_absent _ _ hd, Int.mul_zero, Int.add_zero]
  have hv := two_obstructions f h
  have h1 := hc _ two_maximal.1.1 two_maximal.1.2.1
  have h2 := hc _ two_maximal.2.1 two_maximal.2.2.1
  have g1 : second (chosen upper) = 0 := by decide +kernel
  have g2 : first (chosen lower) = 0 := by decide +kernel
  rw [g1, first, dual_self, hv.1] at h1
  rw [g2, second, dual_self, hv.2] at h2
  omega
#print axioms pairing_matrix
#print axioms alternating_cocycles
#print axioms independent

end StripWitness

namespace ThreeStripTree
/-- The full edge list agrees, up to permutation, with independently
testing Manhattan distance one on all unordered pairs of vertices. -/
def geometricGrid : List Edge := (List.range 30).flatMap fun i =>
    ((List.range 30).filter fun j => i < j ∧
      (j / 3 - i / 3) + (j % 3 - i % 3) + (i % 3 - j % 3) = 1).map fun j => (i, j)

set_option maxHeartbeats 6000000 in
theorem grid_spec : edgeList.length = 47 ∧ edgeList.Perm geometricGrid := by
  decide +kernel

#print axioms grid_spec
end ThreeStripTree
