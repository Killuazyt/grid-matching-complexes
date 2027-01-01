import MarkedGap
/-!
Unbounded sparse integer tables. Each layer describes one pair of positions.
The index of a Layer consists of the order and the capped blank lengths.
An Arrow is one signed nonzero entry. The five differential letters are
X Y Z W B, with J Q K M I the five witness matrices.
The code of a basis cell is 10000*object + 100*type + 10*degree + mask.
Objects X Y Z W B are numbered 0 to 4. Type numbers begin at one.

The conclusion is "Verified" below. It asserts the typing of every arrow
and, for each of the sixteen equations, signed balance at each matrix
entry, summed over all intermediate positions and cell codes.
-/

namespace ColumnTables
open MarkedGap

inductive Role where | X | Y | Z | W | B | J | Q | K | M | I

def domain : Role → Nat
  | .X => 0
  | .Y | .Q | .K => 1
  | .Z | .J => 2
  | .W | .I => 3
  | .B | .M => 4

def codomain : Role → Nat
  | .X => 0
  | .Y | .J | .K => 1
  | .Z | .Q => 2
  | .W | .M => 3
  | .B | .I => 4

def delta : Role → Int
  | .X | .Y | .Z | .W | .B => -1
  | .K => 1
  | _ => 0

structure Arrow where
  kind : Role
  row : Nat
  col : Nat
  neg : Bool

structure Layer where
  arrows : List Arrow
  cells : List Nat

def valid (row col : List Nat) (t : Arrow) : Bool :=
  (t.row / 10000 == codomain t.kind) &&
  (t.col / 10000 == domain t.kind) &&
  row.contains t.row && col.contains t.col &&
  ((t.row%10 &&& t.col%10) == t.row%10) &&
  ((Int.ofNat (t.col/10%10)) + delta t.kind == Int.ofNat (t.row/10%10))

/-- Test names correspond to the signed sums in compose.
The four tests beginning with id require an identity matrix. -/
inductive Test where
  | xx | yy | zz | ww | bb | dJ | dQ | idZ | kj | idY
  | qk | kk | dM | idB | dI | idW
  deriving BEq, ReflBEq, LawfulBEq, DecidableEq

structure Term where
  test : Test
  row : Nat
  col : Nat
  neg : Bool
  deriving BEq, ReflBEq, LawfulBEq

def compose (u v : Arrow) : Option Term :=
  if u.col != v.row then none else
  let t := fun k => some (Term.mk k u.row v.col (xor u.neg v.neg))
  let minus := fun k => some (Term.mk k u.row v.col (!xor u.neg v.neg))
  match u.kind, v.kind with
  | .X,.X => t .xx
  | .Y,.Y => t .yy
  | .Z,.Z => t .zz
  | .W,.W => t .ww
  | .B,.B => t .bb
  | .Y,.J => t .dJ
  | .J,.Z => minus .dJ
  | .Z,.Q => t .dQ
  | .Q,.Y => minus .dQ
  | .Q,.J => t .idZ
  | .K,.J => t .kj
  | .J,.Q => t .idY
  | .Y,.K => t .idY
  | .K,.Y => t .idY
  | .Q,.K => t .qk
  | .K,.K => t .kk
  | .W,.M => t .dM
  | .M,.B => minus .dM
  | .I,.M => t .idB
  | .B,.I => t .dI
  | .I,.W => minus .dI
  | .M,.I => t .idW
  | _,_ => none

def identities (c : Nat) : Option Term :=
  let t := fun k => some (Term.mk k c c true)
  match c / 10000 with
  | 1 => t .idY
  | 2 => t .idZ
  | 3 => t .idW
  | 4 => t .idB
  | _ => none

def cancel (v : Term) (vs : List Term) : List Term :=
  let u := { v with neg := !v.neg }
  if vs.contains u then vs.erase u else v::vs

def pairs (x y : Layer) : List Term :=
  x.arrows.flatMap (fun a => y.arrows.filterMap (compose a))


/-- Extract an integer entry of a given test from a list of signed paths. -/
def weight (t : Test) (r c : Nat) (v : Term) : Int :=
  if v.test = t ∧ v.row = r ∧ v.col = c then (if v.neg then -1 else 1) else 0

def value (t : Test) (r c : Nat) (s : List Term) : Int :=
  (s.map (weight t r c)).sum

theorem erase_one (t : Test) (r c : Nat) (v : Term) (vs : List Term) (h : v ∈ vs) :
    value t r c vs = weight t r c v + value t r c (vs.erase v) := by
  induction vs with
  | nil => simp at h
  | cons w ws ih =>
    by_cases e : w = v
    · subst w
      simp [value]
    have hn : v ∈ ws := by simpa [Ne.symm e] using h
    rw [List.erase_cons_tail (by simpa using e)]
    have e' := ih hn
    simp [value] at e' ⊢
    omega

theorem balance (t : Test) (r c : Nat) (v : Term) (vs : List Term) :
    value t r c (cancel v vs) = weight t r c v + value t r c vs := by
  let u := {v with neg := !v.neg}
  have neg : weight t r c u = -weight t r c v := by
    unfold weight u
    cases v.neg <;> simp <;> split <;> decide
  unfold cancel
  dsimp only
  split
  · next h =>
      have mem : u ∈ vs := List.contains_iff_mem.mp h
      have eq := erase_one t r c u vs mem
      change value t r c (vs.erase u) = _
      omega
  · simp [value]

theorem folding (t : Test) (r c : Nat) (vs : List Term) :
    value t r c (vs.foldr cancel []) = value t r c vs := by
  induction vs with
  | nil => rfl
  | cons x xs ih =>
    rw [List.foldr_cons, balance, ih]
    simp [value]

theorem append_value (t : Test) (r c : Nat) (u v : List Term) :
    value t r c (u ++ v) = value t r c u + value t r c v := by
  simp [value]

theorem sum_paths (t : Test) (r c : Nat) (n : Nat) (f : Nat → List Term) :
    value t r c ((List.range n).flatMap f) =
      isum n (fun k => value t r c (f k)) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.range_succ, List.flatMap_append, append_value, ih, isum]
    simp

/-- The order followed by the three digits in base five. -/
def code (p : Pattern) : Nat :=
  (match p.order with | .eq => 0 | .lt => 1 | .gt => 2) * 125 +
   p.left*25 + p.middle*5 + p.right

theorem code_bound {d : Nat} (hd : d = 1 ∨ d = 3) (n i j : Nat) :
    code (pattern d n i j) < 375 := by
  have h : ∀ g, cap d g < 5 := by
    intro g
    rcases hd with rfl|rfl <;> unfold cap <;> split <;> omega
  unfold pattern
  split
  · have := h i
    have := h (j-i-1)
    have := h (n-j-1)
    simp only [code]
    omega
  split
  · have := h i
    have := h (n-i-1)
    simp only [code]
    omega
  · have := h j
    have := h (i-j-1)
    have := h (n-i-1)
    simp only [code]
    omega

abbrev Book := Nat → Layer

def readLayer (b : Book) (d n i j : Nat) := b (code (pattern d n i j))

def strictly : List Nat → Bool
  | [] | [_] => true
  | a::b::xs => (a/100 < b/100) && strictly (b::xs)

def goodCell (a : Nat) : Bool :=
  (a < 50000) && (a/100%100 != 0) && (a/10%10 < 4) && (a%10 < 8)

def typed (b : Book) (d n i j : Nat) : Bool :=
  let l := readLayer b d n
  let diag := (l i j).cells
  ((i == j) || diag.isEmpty) && strictly diag && diag.all goodCell &&
    (l i j).arrows.all (valid (l i i).cells (l j j).cells)

/-- Test one ordered pair of marked positions simultaneously for all cells. -/
def slot (b : Book) (d n i j : Nat) : Bool :=
  let l := readLayer b d n
  let paths := (List.range n).flatMap (fun k => pairs (l i k) (l k j))
  let diag := (l i j).cells.filterMap identities
  typed b d n i j && ((paths ++ diag).foldr cancel []).isEmpty

/-- The signed sum at test t, row code r at i and column code c at j.
Each arrow product checks the complete intermediate code including
its object, degree and mask. The identity contributions have sign -1. -/
def residual (b : Book) (d : Nat) (t : Test) (r c : Nat) : Mat := fun n i j =>
  let l := readLayer b d n
  isum n (fun k => value t r c (pairs (l i k) (l k j))) +
    value t r c ((l i j).cells.filterMap identities)

theorem evaluate (b : Book) (d n i j : Nat)
    (h : slot b d n i j = true) :
    typed b d n i j = true ∧ ∀ t r c, residual b d t r c n i j = 0 := by
  obtain ⟨ht, he⟩ := (Bool.and_eq_true ..).mp h
  refine ⟨ht, ?_⟩
  intro t r c
  have e := congrArg (value t r c) (List.isEmpty_iff.mp he)
  rw [folding, append_value, sum_paths] at e
  exact e

theorem equality (a d i j : Nat) : (shift a d i == shift a d j) = (i == j) := by
  have t : shift a d i = shift a d j ↔ i = j := by
    unfold shift
    split <;> split <;> omega
  have aux : ∀ b c : Bool, (b = true ↔ c = true) → b = c := by
    intro b c; cases b <;> cases c <;> decide
  exact aux _ _ (by simpa using t)

def failed (b : Book) (d : Nat) : Mat := fun n i j =>
  if typed b d n i j then 0 else 1

theorem typing_local (b : Book) (d : Nat) : LocalEntry d (failed b d) := by
  intro n i j a h
  have ii : gap n i i a 2 := ⟨h.1,h.1,h.2.2.1,h.2.2.2.1,h.2.2.2.1⟩
  have jj : gap n j j a 2 := ⟨h.2.1,h.2.1,h.2.2.1,h.2.2.2.2,h.2.2.2.2⟩
  simp only [failed, typed, readLayer, same_pattern d h, same_pattern d ii,
    same_pattern d jj, equality]
  rfl

theorem isum_plus (n : Nat) (u v : Nat → Int) :
    isum n (fun i => u i + v i) = isum n u + isum n v := by
  induction n with
  | zero => rfl
  | succ n ih => rw [isum, isum, isum, ih]; omega

theorem isum_comm (m n : Nat) (f : Nat → Nat → Int) :
    isum m (fun i => isum n (f i)) = isum n (fun j => isum m (fun i => f i j)) := by
  induction m with
  | zero => induction n with
    | zero => rfl
    | succ n ih => rw [isum, isum, ← ih]; rfl
  | succ m ih =>
    rw [isum, ih]
    simp only [isum]
    exact (isum_plus _ _ _).symm

theorem select (k n : Nat) (h : k < n) (f : Nat → Int) :
    isum n (fun i => (if k = i then 1 else 0) * f i) = f k := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [isum]
    by_cases e : k = n
    · subst n
      have hv := isum_congr (n:=k)
        (f:=fun i => (if k = i then 1 else 0) * f i) (g:=fun _ => 0)
        (by intro i hi; simp [show k ≠ i by omega])
      have hz : ∀ n, isum n (fun _ => 0) = 0 := by
        intro i
        induction i with
        | zero => rfl
        | succ j h => simp [isum, h]
      simp [hv, hz]
    · rw [ih (by omega)]
      simp [e]

/-- Sum over the intermediate position for any function of the two layers.
Separate it into products using the first layer's finite code. -/
theorem convolution (b : Book) {d : Nat} (hd : d = 1 ∨ d = 3)
    (f : Layer → Layer → Int) :
    LinearGap d (fun n i j => isum n (fun k =>
      f (readLayer b d n i k) (readLayer b d n k j))) := by
  let X := fun a => table d (fun p => if code p = a then 1 else 0)
  let Y := fun a => table d (fun p => f (b a) (b (code p)))
  have w := block_product (d:=d) 375 X Y
    (fun _ _ => table_local _ _) (fun _ _ => table_local _ _)
  have eq : (fun n i j => isum 375 (fun a => mul (X a) (Y a) n i j)) =
      (fun n i j => isum n (fun k => f (readLayer b d n i k) (readLayer b d n k j))) := by
    funext n i j
    unfold mul
    rw [isum_comm 375 n (fun a k => X a n i k * Y a n k j)]
    apply isum_congr
    intro k _
    exact select _ _ (code_bound hd n i k) (fun a => f (b a) (readLayer b d n k j))
  rw [eq] at w
  exact w

theorem linear (b : Book) {d : Nat} (hd : d = 1 ∨ d = 3) (t : Test) (r c : Nat) :
    LinearGap d (residual b d t r c) := by
  have hp := convolution b hd (fun x y => value t r c (pairs x y))
  have hi := table_local d (fun p => value t r c ((b (code p)).cells.filterMap identities))
  exact plus_linear hp (local_linear hi)

/-- All sizes, ordered pairs of positions, equations and basis codes. -/
def Verified (b : Book) (d : Nat) (ok : Nat → Prop) :=
  ∀ n, ok n → ∀ i j, i < n → j < n →
    typed b d n i j = true ∧ ∀ t r c, residual b d t r c n i j = 0

def Through (m : Nat) (f : Nat → Prop) := ∀ i, i < m → f i
theorem empty (f : Nat → Prop) : Through 0 f := by
  intro i hi
  omega

theorem add {m : Nat} {f : Nat → Prop} (u : f m) (w : Through m f) :
    Through (m+1) f := by
  intro i hi
  by_cases h : i = m
  · exact h.symm ▸ u
  · exact w i (by omega)

def Row (b : Book) (d n i : Nat) := Through n (fun j => slot b d n i j = true)
def Size (b : Book) (d n : Nat) := Through n (Row b d n)
def FiniteCheck (b : Book) (d : Nat) (ok : Nat → Prop) :=
  Through (11+6*d+1) (fun n => ok n → Size b d n)

/-- The finite checks imply all equations without an upper size bound. -/
theorem verify (b : Book) {d : Nat} (hd : d = 1 ∨ d = 3)
    (ok : Nat → Prop) (down : ∀ m, 4 ≤ m → ok (m+d) → ok m)
    (h : FiniteCheck b d ok) : Verified b d ok := by
  have dp : 0 < d := by omega
  have ty : ∀ n, ok n → ∀ i j, i < n → j < n → failed b d n i j = 0 := by
    apply cutoff dp (local_linear (typing_local b d)) ok down
    intro n hn hs i j hi hj
    have ht := (evaluate b d n i j (h n (by omega) hn i hi j hj)).1
    simp [failed, ht]
  intro n hn i j hi hj
  constructor
  · have g := ty n hn i j hi hj
    unfold failed at g
    split at g
    · assumption
    · contradiction
  · intro t r c
    have z := cutoff dp (linear b hd t r c) ok down
    apply z _ n hn i j hi hj
    intro m hm hs p q hp hq
    exact (evaluate b d m p q (h m (by omega) hm p hp q hq)).2 t r c

theorem verifyAB (b : Book) (p : Nat) (hp : p ≤ 4)
    (h : FiniteCheck b 1 (fun n => p ≤ n)) :
    Verified b 1 (fun n => p ≤ n) :=
  verify b (Or.inl rfl) _ (by intro m hm _; omega) h

theorem verifyC (b : Book) (r : Nat)
    (h : FiniteCheck b 3 (fun n => 2 ≤ n ∧ n % 3 = (r+1) % 3)) :
    Verified b 3 (fun n => 2 ≤ n ∧ n % 3 = (r+1) % 3) :=
  verify b (Or.inr rfl) _ (by intro m hm hg; omega) h

theorem sorted {l : List Nat} (h : strictly l = true) :
    l.Pairwise (fun x y => x/100 < y/100) := by
  induction l with
  | nil => simp
  | cons x l ih =>
    cases l with
    | nil => simp
    | cons y l =>
      simp only [strictly, Bool.and_eq_true, decide_eq_true_iff] at h
      have hy := ih h.2
      refine List.pairwise_cons.mpr ⟨?_,hy⟩
      intro z hz
      rcases List.mem_cons.mp hz with rfl | hz
      · exact h.1
      · exact Nat.lt_trans h.1 ((List.pairwise_cons.mp hy).1 z hz)

/-- In particular the encodings specify unique live cells at each
position. Arrows can only go to live cells with a subset of the mask. -/
theorem allowed {b : Book} {d : Nat} {ok : Nat → Prop} (v : Verified b d ok)
    {n i j : Nat} (hn : ok n) (hi : i < n) (hj : j < n) :
    let l := readLayer b d n
    (i ≠ j → (l i j).cells = []) ∧
    (l i j).cells.Pairwise (fun x y => x/100 < y/100) ∧
    (∀ a ∈ (l i j).cells, a < 50000 ∧ a/100%100 ≠ 0 ∧ a/10%10 < 4 ∧ a%10 < 8) ∧
    (∀ x ∈ (l i j).arrows,
      x.row / 10000 = codomain x.kind ∧ x.col / 10000 = domain x.kind ∧
      x.row ∈ (l i i).cells ∧ x.col ∈ (l j j).cells ∧
      (x.row%10 &&& x.col%10) = x.row%10 ∧
      Int.ofNat (x.col/10%10) + delta x.kind = Int.ofNat (x.row/10%10)) := by
  have h := (v n hn i j hi hj).1
  simp [typed, valid, goodCell, and_assoc] at h
  exact ⟨Or.resolve_left h.1, sorted h.2.1, h.2.2⟩

#print axioms verifyAB
#print axioms verifyC
#print axioms allowed

end ColumnTables
