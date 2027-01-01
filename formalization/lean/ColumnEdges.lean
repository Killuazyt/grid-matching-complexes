import ColumnGrid

/-!
The graph has three rows and columns numbered from 1 through n.
Edges are represented by their two endpoints in increasing coordinate
order. The matching condition is pairwise disjointness of endpoints.
The list order fixes a simplicial orientation, with newest vertical
first and newest horizontals last in increasing row order.
-/
namespace ColumnSpace.Grid
open ColumnTransport (Mask bits size)
open ConeCodes (Lane mask raiseBy)

abbrev Row := Fin 3
abbrev Vertex := Row × Nat
abbrev Edge := Vertex × Vertex

def inside (n : Nat) (x : Vertex) : Prop := 1 ≤ x.2 ∧ x.2 ≤ n

def distance (x y : Vertex) : Nat :=
  (x.1.val - y.1.val) + (y.1.val - x.1.val) + (x.2-y.2) + (y.2-x.2)

def edge (n : Nat) (e : Edge) : Prop :=
  inside n e.1 ∧ inside n e.2 ∧ distance e.1 e.2 = 1 ∧
    e.1.1.val ≤ e.2.1.val ∧ e.1.2 ≤ e.2.2

def touches (e : Edge) (x : Vertex) : Prop := e.1 = x ∨ e.2 = x

def disjoint (e f : Edge) : Prop := ∀ x, touches e x → ¬touches f x

def matching (n : Nat) (l : List Edge) : Prop :=
  (∀ e ∈ l, edge n e) ∧ l.Pairwise disjoint

def occupies (n : Nat) (r : Row) (l : List Edge) : Prop :=
  ∃ e ∈ l, touches e (r,n)

def bit (r : Row) : Nat := 2^r.val

def level (n U : Nat) (l : List Edge) : Prop :=
  if n = 0 then 7 &&& U = 7 else ∀ r, occupies n r l → bit r &&& U = bit r

/-- Each unordered adjacent pair has exactly one of the two orders. -/
theorem orientation {n : Nat} {a b : Vertex} (ha : inside n a) (hb : inside n b)
    (h : distance a b = 1) :
    (edge n (a,b) ∨ edge n (b,a)) ∧ ¬(edge n (a,b) ∧ edge n (b,a)) := by
  simp only [edge,ha,hb,true_and,distance] at *
  omega

theorem disjoint_sym {e f : Edge} (h : disjoint e f) : disjoint f e :=
  fun x b a => h x a b

theorem disjoint_ne {e f : Edge} (h : disjoint e f) : e ≠ f := by
  rintro rfl
  exact h e.1 (.inl rfl) (.inl rfl)

theorem nodup {n : Nat} {l : List Edge} (h : matching n l) : l.Nodup :=
  h.2.imp disjoint_ne

theorem matching_perm {n : Nat} {l t : List Edge} (p : l.Perm t) :
    matching n l ↔ matching n t := by
  simp only [matching,p.mem_iff,p.pairwise_iff disjoint_sym]

theorem matching_append {n : Nat} {l t : List Edge} :
    matching n (l++t) ↔ matching n l ∧ matching n t ∧
      ∀ e ∈ l, ∀ f ∈ t, disjoint e f := by
  simp only [matching,List.pairwise_append,List.mem_append]
  grind

def across (n : Nat) (r : Row) : Edge := ((r,n),(r,n+1))
def upper (n : Nat) : Edge := ((0,n+1),(1,n+1))
def lower (n : Nat) : Edge := ((1,n+1),(2,n+1))

def readBit (m : Nat) : Row := if m = 1 then 0 else if m = 2 then 1 else 2
def rows (h : Mask) := (bits h).map readBit
def horiz (n : Nat) (h : Mask) := (rows h).map (across n)
def vert (n : Nat) : Lane → List Edge
  | .base => []
  | .left => [upper n]
  | .right => [lower n]

def edges : (n : Nat) → Words n → List Edge
  | 0,_ => []
  | n+1,(h,v,w) => vert n v ++ (edges n w ++ horiz n h)

theorem edges_step (n : Nat) (h : Mask) (v : Lane) (w : Words n) :
    edges (n+1) (h,v,w) = vert n v ++ (edges n w ++ horiz n h) := rfl

theorem vert_len (n : Nat) (v : Lane) : (vert n v).length = raiseBy v := by
  cases v <;> rfl

theorem horiz_len (n : Nat) (h : Mask) : (horiz n h).length = size h := by
  simp only [horiz,rows,size,List.length_map]

theorem length_step (n : Nat) (h : Mask) (v : Lane) (w : Words n) :
    (edges (n+1) (h,v,w)).length = raiseBy v + ((edges n w).length + size h) := by
  simp only [edges_step,List.length_append,vert_len,horiz_len]

theorem row_info : ∀ h : Mask,
    (rows h).Nodup ∧ (rows h = [] ↔ h.val = 0) ∧
    ∀ r : Row, (r ∈ rows h ↔ bit r &&& h.val = bit r) ∧
      (r ∉ rows h ↔ bit r &&& (7-h.val) = bit r) := by decide +kernel

theorem rows_eq {h k : Mask} (a : ∀ r, r ∈ rows h ↔ r ∈ rows k) : h = k := by
  have t : ∀ x y : Mask, (∀ r, r ∈ rows x ↔ r ∈ rows y) → x = y := by decide +kernel
  exact t h k a

theorem horiz_mem {n : Nat} {h : Mask} {e : Edge} :
    e ∈ horiz n h ↔ ∃ r ∈ rows h, across n r = e := List.mem_map

theorem across_mem (n : Nat) (h : Mask) (r : Row) :
    across n r ∈ horiz n h ↔ r ∈ rows h := by
  simp [horiz,across]

theorem matching_horiz (n : Nat) (h : Mask) :
    matching (n+1) (horiz n h) ↔ n ≠ 0 ∨ h.val = 0 := by
  constructor
  · intro a
    by_cases z : n = 0
    · right
      apply (row_info h).2.1.mp
      apply List.eq_nil_iff_forall_not_mem.mpr
      intro r hr
      have b := (a.1 _ ((across_mem n h r).mpr hr)).1.1
      simp [across,z] at b
    · exact .inl z
  · intro a
    constructor
    · intro e he
      obtain ⟨r,hr,rfl⟩ := horiz_mem.mp he
      have nz : n ≠ 0 := a.resolve_right (fun eq => by
        rw [(row_info h).2.1.mpr eq] at hr
        contradiction)
      simp [edge,inside,distance,across]
      omega
    · rw [horiz,List.pairwise_map]
      apply List.Pairwise.imp _ (row_info h).1
      intro r t ne x
      rcases x with ⟨j,k⟩
      simp only [touches,across,Prod.mk.injEq]
      grind

theorem matching_vert (n : Nat) (v : Lane) : matching (n+1) (vert n v) := by
  cases v <;> simp [matching,edge,inside,distance,vert,upper,lower]

theorem vert_height {n : Nat} {v : Lane} {e : Edge} (he : e ∈ vert n v) :
    e.1.2 = n+1 ∧ e.2.2 = n+1 := by
  cases v <;> simp [vert,upper,lower] at he <;> subst e <;> exact ⟨rfl,rfl⟩

theorem vert_row (n : Nat) (v : Lane) (r : Row) :
    occupies (n+1) r (vert n v) ↔ bit r &&& mask v = bit r := by
  have t : ∀ a : Row, occupies (n+1) a (vert n v) ↔ bit a &&& mask v = bit a := by
    cases v <;> simp only [occupies,vert,upper,lower,List.mem_singleton,List.not_mem_nil,
      false_and,exists_false,exists_eq_left,touches,Prod.mk.injEq,and_true] <;> decide +kernel
  exact t r

def below (n : Nat) (l : List Edge) := ∀ e ∈ l, e.1.2 ≤ n ∧ e.2.2 ≤ n

theorem edges_below (n : Nat) (w : Words n) : below n (edges n w) := by
  induction n with
  | zero => simp [below,edges]
  | succ n ih =>
    obtain ⟨h,v,w⟩ := w
    intro e he
    rw [edges_step,List.mem_append,List.mem_append] at he
    rcases he with a|a|a
    · obtain ⟨l,r⟩ := vert_height a
      omega
    · obtain ⟨l,r⟩ := ih w e a
      omega
    · obtain ⟨r,_,rfl⟩ := horiz_mem.mp a
      exact ⟨Nat.le_succ n,Nat.le_refl _⟩

theorem touch_below {n : Nat} {l : List Edge} (b : below n l)
    {e : Edge} (he : e ∈ l) {x : Vertex} (t : touches e x) : x.2 ≤ n := by
  obtain ⟨a,c⟩ := b e he
  rcases t with rfl|rfl <;> assumption

theorem first_step {n : Nat} {l : List Edge} (b : below n l) :
    matching (n+1) l ↔ matching n l := by
  constructor
  · intro h
    refine ⟨?_,h.2⟩
    intro e he
    obtain ⟨x,y,c⟩ := h.1 e he
    exact ⟨⟨x.1,(b e he).1⟩,⟨y.1,(b e he).2⟩,c⟩
  · intro h
    refine ⟨?_,h.2⟩
    intro e he
    obtain ⟨x,y,c⟩ := h.1 e he
    exact ⟨⟨x.1,Nat.le_succ_of_le x.2⟩,⟨y.1,Nat.le_succ_of_le y.2⟩,c⟩

end ColumnSpace.Grid

namespace ColumnSpace.Grid
open ColumnTransport (Mask size)
open ConeCodes (Lane mask raiseBy)

theorem horiz_cross {n : Nat} {l : List Edge} (b : below n l) (h : Mask) :
    (∀ e ∈ l, ∀ f ∈ horiz n h, disjoint e f) ↔
    ∀ r, occupies n r l → r ∉ rows h := by
  constructor
  · rintro a r ⟨e,he,t⟩ hr
    exact a e he _ ((across_mem n h r).mpr hr) (r,n) t (.inl rfl)
  · intro a e he f hf x te tf
    obtain ⟨r,hr,rfl⟩ := horiz_mem.mp hf
    rcases tf with rfl|rfl
    · exact a r ⟨e,he,te⟩ hr
    · exact Nat.not_succ_le_self _ (touch_below b he te)

theorem horizontal_match {n : Nat} {l : List Edge} (b : below n l) (h : Mask) :
    matching (n+1) (l ++ horiz n h) ↔ matching n l ∧ level n (7-h.val) l := by
  rw [matching_append,first_step b,matching_horiz,horiz_cross b]
  apply and_congr_right
  intro _
  by_cases z : n = 0
  · have a : ∀ k : Mask, 7 &&& (7-k.val) = 7 ↔ k.val = 0 := by decide +kernel
    simp only [level,z,ite_true,a,ne_eq,not_true_eq_false,false_or]
    exact ⟨And.left,fun e => ⟨e,by simp [(row_info h).2.1.mpr e]⟩⟩
  · simp only [level,↓reduceIte,z,ne_eq,not_false_eq_true,true_or,true_and,
      (row_info h).2.2 _ |>.2]

theorem last_rows {n : Nat} {l : List Edge} (b : below n l) (h : Mask) (r : Row) :
    occupies (n+1) r (l ++ horiz n h) ↔ r ∈ rows h := by
  constructor
  · rintro ⟨e,he,t⟩
    rcases List.mem_append.mp he with a|a
    · exact (Nat.not_succ_le_self n (touch_below b a t)).elim
    obtain ⟨s,hs,rfl⟩ := horiz_mem.mp a
    simp [touches,across] at t
    subst r
    exact hs
  · intro a
    exact ⟨_,List.mem_append.mpr (.inr ((across_mem n h r).mpr a)),.inr rfl⟩

theorem vertical_cross {n : Nat} {l : List Edge} (b : below n l) (h : Mask) (v : Lane) :
    (∀ e ∈ vert n v, ∀ f ∈ l ++ horiz n h, disjoint e f) ↔ h.val &&& mask v = 0 := by
  have a : ∀ k : Mask,
      (∀ r : Row, bit r &&& mask v = bit r → r ∉ rows k) ↔ k.val &&& mask v = 0 := by
    cases v <;> decide +kernel
  rw [←a h]
  constructor
  · intro p r tv hr
    obtain ⟨e,he,te⟩ := (vert_row n v r).mpr tv
    obtain ⟨f,hf,tf⟩ := (last_rows b h r).mpr hr
    exact p e he f hf (r,n+1) te tf
  · intro p e he f hf x te tf
    obtain ⟨r,c⟩ := x
    have z : c = n+1 := by
      obtain ⟨l',r'⟩ := vert_height he
      rcases te with t|t
      · exact (congrArg Prod.snd t).symm.trans l'
      · exact (congrArg Prod.snd t).symm.trans r'
    subst c
    exact p r ((vert_row n v r).mp ⟨e,he,te⟩) ((last_rows b h r).mp ⟨f,hf,tf⟩)

theorem matching_step (n : Nat) (h : Mask) (v : Lane) (w : Words n) :
    matching (n+1) (edges (n+1) (h,v,w)) ↔
      matching n (edges n w) ∧ level n (7-h.val) (edges n w) ∧ h.val &&& mask v = 0 := by
  rw [edges_step,matching_append,horizontal_match (edges_below n w),
    vertical_cross (edges_below n w)]
  simp only [matching_vert,true_and,and_assoc]

theorem occupied_step (n : Nat) (h : Mask) (v : Lane) (w : Words n) (r : Row) :
    occupies (n+1) r (edges (n+1) (h,v,w)) ↔
      bit r &&& (mask v ||| h.val) = bit r := by
  have a : ∀ k : Mask, ∀ i : Row,
      (bit i &&& mask v = bit i ∨ i ∈ rows k) ↔ bit i &&& (mask v ||| k.val) = bit i := by
    cases v <;> decide +kernel
  rw [←a h r,←vert_row n,←last_rows (edges_below n w) h r]
  simp [occupies,edges_step,List.mem_append,or_and_right,exists_or]

theorem level_step (n : Nat) (h : Mask) (v : Lane) (w : Words n)
    {U : Nat} (hU : U < 8) :
    level (n+1) U (edges (n+1) (h,v,w)) ↔
      (mask v ||| h.val) &&& U = (mask v ||| h.val) := by
  have a : ∀ k b : Mask,
      (∀ r : Row, bit r &&& (mask v ||| k.val) = bit r → bit r &&& b.val = bit r) ↔
      (mask v ||| k.val) &&& b.val = (mask v ||| k.val) := by
    cases v <;> decide +kernel
  simp only [level,Nat.succ_ne_zero,↓reduceIte,occupied_step]
  exact a h ⟨U,hU⟩

def face (n U : Nat) (q : Int) (w : Words n) : Prop :=
  matching n (edges n w) ∧ level n U (edges n w) ∧ q = (edges n w).length

theorem face_step (n : Nat) (h : Mask) (v : Lane) (w : Words n)
    {U : Nat} (hU : U < 8) (q : Int) :
    face (n+1) U q (h,v,w) ↔ legal U h v ∧ face n (7-h.val) (oldDegree q h v) w := by
  unfold face
  rw [matching_step n h v w,level_step n h v w hU,length_step n h v w,legal,oldDegree]
  constructor
  · rintro ⟨⟨a,b,c⟩,d,e⟩
    exact ⟨⟨c,d⟩,a,b,by omega⟩
  · rintro ⟨⟨c,d⟩,a,b,e⟩
    exact ⟨⟨a,b,c⟩,d,by omega⟩

/-- Actual grid-chain support in all sublevels and integer degrees. -/
theorem grid_ok (n : Nat) {U : Nat} (hU : U < 8) (q : Int) (z : V (Words n)) :
    (grid n).ok U q z ↔ ∀ w, z w ≠ 0 → face n U q w := by
  induction n generalizing U q with
  | zero =>
    change (∀ w, z w ≠ 0 → 7 &&& U = 7 ∧ q = 0) ↔ _
    simp [face,matching,edges,level]
  | succ n ih =>
    constructor
    · intro h
      rintro ⟨k,v,w⟩ ne
      apply (face_step n k v w hU q).mpr
      have hv := h k v
      refine ⟨?_,(ih (by omega : 7-k.val < 8) _ _).mp hv.1 w ne⟩
      apply Classical.byContradiction
      intro bad
      exact ne (congrFun (hv.2 bad) w)
    · intro a k v
      constructor
      · apply (ih (by omega : 7-k.val < 8) _ _).mpr
        intro w e
        exact ((face_step n k v w hU q).mp (a (k,v,w) e)).2
      · intro bad
        funext w
        exact Classical.byContradiction (fun ne =>
          bad ((face_step n k v w hU q).mp (a (k,v,w) ne)).1)

#print axioms grid_ok
#print axioms matching_step
#print axioms occupied_step
end ColumnSpace.Grid
