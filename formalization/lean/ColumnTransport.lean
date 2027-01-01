import ColumnStart

/-!
Transport of one column through an integer translation and a row reflection.
We retain the old coordinate, the horizontal mask and the vertical lane
separately until the comparison with the named cells of ColumnModels.
The signed lists below allow repeated terms and arbitrary old coefficients.
-/

namespace ColumnTransport
open ColumnBranches (Block extend)
open ConeCodes (Lane mask raiseBy)

abbrev Mask := Fin 8

/-- Same increasing bit order as ColumnModels.horizontal. -/
def bits (h : Mask) := [1,2,4].filter (fun l => (h.val &&& l) != 0)
def size (h : Mask) := (bits h).length
def erase (h : Mask) (l : Nat) : Mask := ⟨h.val-l, by omega⟩

def rows (b : Bool) (m : Nat) : Nat :=
  if b then 4*(m%2) + 2*(m/2%2) + m/4%2 else m

theorem block_mask (a : Block) (c : Nat) :
    ColumnStart.mask a c = rows a.flip (c%10) := rfl

def reflect (b : Bool) (h : Mask) : Mask :=
  ⟨rows b h.val, by unfold rows; split <;> omega⟩

def side (b : Bool) (v : Lane) : Lane :=
  if b then match v with
    | .base => .base
    | .left => .right
    | .right => .left
  else v

theorem side_rule (b : Bool) (v : Lane) :
    mask (side b v) = rows b (mask v) ∧ raiseBy (side b v) = raiseBy v ∧
    (side b v = .base ↔ v = .base) := by
  cases b <;> cases v <;> decide

theorem rows_comp :
    ∀ b c : Bool, ∀ h : Mask, rows b (rows c h.val) = rows (xor b c) h.val := by
  decide +kernel

theorem reflect_comp (b c : Bool) (h : Mask) :
    reflect b (reflect c h) = reflect (xor b c) h :=
  Fin.ext (rows_comp b c h)

theorem rows_size : ∀ b : Bool, ∀ h : Mask, size (reflect b h) = size h := by
  decide +kernel

theorem rows_rule : ∀ b : Bool, ∀ h k : Mask,
    (rows b h.val &&& rows b k.val = 0 ↔ h.val &&& k.val = 0) ∧
    (rows b h.val &&& rows b k.val = rows b h.val ↔ h.val &&& k.val = h.val) ∧
    rows b (h.val ||| k.val) = (rows b h.val ||| rows b k.val) ∧
    h.val ||| k.val < 8 := by
  decide +kernel

/-- The index of a deletion after reversing the ordered horizontal bits. -/
def place (b : Bool) (h : Mask) (j : Nat) := if b then size h - 1 - j else j

def reindex (b : Bool) (h : Mask) (t : Nat × Nat) :=
  (rows b t.1, place b h t.2)

theorem bit_order : ∀ b : Bool, ∀ h : Mask,
    (((bits h).zipIdx.map (reindex b h)).isPerm (bits (reflect b h)).zipIdx) = true ∧
    ∀ t ∈ (bits h).zipIdx,
      reflect b (erase h t.1) = erase (reflect b h) (rows b t.1) ∧
      size h = size (erase h t.1) + 1 := by
  decide +kernel

/-- Parity sign for integer exponents, including negative cellular shifts. -/
def sign (n : Int) : Int := if n%2 = 1 then -1 else 1

theorem sign_add (m n : Int) : sign (m+n) = sign m * sign n := by
  unfold sign
  split <;> split <;> split <;> omega

theorem sign_neg (n : Int) : sign (-n) = sign n := by
  unfold sign
  split <;> split <;> omega

theorem sign_sq (n : Int) : sign n * sign n = 1 := by
  unfold sign
  split <;> rfl

/-- The number of inversions in the reversal. -/
def pairs (n : Nat) := n*(n-1)/2

theorem pairs_step (n : Nat) : pairs (n+1) = pairs n + n := by
  cases n with
  | zero => rfl
  | succ n =>
    simp only [pairs, Nat.succ_sub_one]
    rw [Nat.succ_mul, Nat.mul_succ]
    omega

def multiplier (r : Int) (b : Bool) (h : Mask) : Int :=
  sign (r * size h + (if b then (pairs (size h) : Int) else 0))

theorem smaller (r : Int) (b : Bool) {h k : Mask} (e : size h = size k + 1) :
    multiplier r b h = multiplier r b k * sign (r + if b then (size k : Int) else 0) := by
  unfold multiplier
  rw [e, pairs_step, ← sign_add]
  congr 1
  cases b <;> simp only [Int.natCast_add, Int.mul_add, Int.natCast_one, Int.mul_one,
    Bool.false_eq_true, ↓reduceIte] <;> omega

/-- Compare each signed deletion, including its new mask and its exact index. -/
theorem deletion (q r : Int) (b : Bool) (h : Mask) {l j : Nat}
    (hj : (l,j) ∈ (bits h).zipIdx) :
    reflect b (erase h l) = erase (reflect b h) (rows b l) ∧
    (rows b l,place b h j) ∈ (bits (reflect b h)).zipIdx ∧
    multiplier r b (erase h l) * sign (q+j) =
      multiplier r b h * sign (q+r+place b h j) := by
  obtain ⟨p,m⟩ := bit_order b h
  obtain ⟨a,n⟩ := m (l,j) hj
  refine ⟨a,(List.isPerm_iff.mp p).mem_iff.mp (List.mem_map.mpr ⟨_,hj,rfl⟩),?_⟩
  have hj' : j < size h := by simpa [size] using (List.mem_zipIdx hj).2.1
  change size h = size (erase h l) + 1 at n
  rw [smaller r b n, Int.mul_assoc, ← sign_add]
  apply congrArg
  cases b <;> simp only [place,sign,Bool.false_eq_true,↓reduceIte] <;>
    split <;> split <;> omega

theorem multiplier_comp (r s : Int) (b c : Bool) (h : Mask) :
    multiplier r b (reflect c h) * multiplier s c h =
      multiplier (r+s) (xor b c) h := by
  unfold multiplier
  rw [rows_size, ← sign_add, Int.add_mul]
  cases b <;> cases c <;> simp only [Bool.false_eq_true, ↓reduceIte,
    Bool.xor_false, Bool.xor_true, Bool.not_true, Bool.not_false, sign] <;>
    split <;> split <;> omega

variable {α : Type}

/-- The old coordinate can include the site, a cell name and an occurrence. -/
structure Address (α : Type) where
  old : α
  h : Mask
  v : Lane
  deriving DecidableEq

def mirror (b : Bool) (x : Address α) : Address α :=
  ⟨x.old, reflect b x.h, side b x.v⟩

def label (x : Address α) := mask x.v ||| x.h.val

def grade (q : α → Int) (x : Address α) := q x.old + size x.h + raiseBy x.v

def Legal (S : α → Nat) (U : Nat) (x : Address α) : Prop :=
  S x.old &&& x.h.val = 0 ∧ x.h.val &&& mask x.v = 0 ∧ label x &&& U = label x

theorem lane_bound (v : Lane) : mask v < 8 := by cases v <;> decide

theorem new_label (b : Bool) (x : Address α) :
    label (mirror b x) = rows b (label x) ∧ label x < 8 := by
  have h := (rows_rule b ⟨mask x.v,lane_bound _⟩ x.h).2.2
  unfold label mirror
  rw [(side_rule b x.v).1]
  exact ⟨h.1.symm,h.2⟩

theorem new_grade (q : α → Int) (r : Int) (b : Bool) (x : Address α) :
    grade (fun t => q t + r) (mirror b x) = grade q x + r := by
  dsimp only [grade, mirror]
  rw [rows_size, (side_rule b x.v).2.1]
  omega

theorem sublevel (b : Bool) {S : α → Nat} {U : Nat} {x : Address α}
    (hS : S x.old < 8) (hU : U < 8) :
    Legal (fun t => rows b (S t)) (rows b U) (mirror b x) ↔ Legal S U x := by
  unfold Legal
  rw [(new_label b x).1]
  change (rows b (S x.old) &&& rows b x.h.val = 0 ∧
    rows b x.h.val &&& mask (side b x.v) = 0 ∧ _) ↔ _
  rw [(side_rule b x.v).1]
  exact and_congr (rows_rule b ⟨_,hS⟩ x.h).1
    (and_congr (rows_rule b x.h ⟨_,lane_bound _⟩).1
      (rows_rule b ⟨_,(new_label b x).2⟩ ⟨_,hU⟩).2.1)

/-- A signed list represents an arbitrary integral chain. Keeping the
individual terms also records repeated occurrences before cancellation. -/
abbrev Chain (α : Type) := List (α × Int)

def scale (a : Int) (t : α × Int) : α × Int := (t.1,a*t.2)

def move (r : Int) (b : Bool) (t : Address α × Int) : Address α × Int :=
  (mirror b t.1,multiplier r b t.1.h * t.2)

theorem move_comp (r s : Int) (b c : Bool) (t : Address α × Int) :
    move r b (move s c t) = move (r+s) (xor b c) t := by
  have sides : ∀ v : Lane, side b (side c v) = side (xor b c) v := by
    intro v; cases b <;> cases c <;> cases v <;> rfl
  unfold move mirror
  rw [reflect_comp, sides, ← Int.mul_assoc, multiplier_comp]

theorem move_id (t : Address α × Int) : move 0 false t = t := by
  simp only [move,multiplier,Int.zero_mul,↓reduceIte,Bool.false_eq_true,
    Int.add_zero, show sign 0 = 1 from rfl,Int.one_mul]
  rfl

theorem inverse (r : Int) (b : Bool) (z : Chain (Address α)) :
    (z.map (move r b)).map (move (-r) b) = z := by
  simp [List.map_map, Function.comp_def, move_comp, show -r+r = 0 by omega, move_id]

theorem block_comp (a c : Block) (t : Address α × Int) :
    move a.shift a.flip (move c.shift c.flip t) =
      move (extend a c).shift (extend a c).flip t := by
  rw [move_comp,extend,Int.natCast_add]

/-- Vertical first. The base face always has coefficient +1. -/
def baseFace (x : Address α) : Chain (Address α) :=
  if x.v = .base then [] else [({x with v := .base},1)]

def coneSign (v : Lane) : Int := if v = .base then 1 else -1

def oldFace (x : Address α) (a : Int) (t : α × Int) : Address α × Int :=
  ({x with old := t.1},coneSign x.v * (a * t.2))

def bitFace (x : Address α) (q : Int) (t : Nat × Nat) : Address α × Int :=
  ({x with h := erase x.h t.1},coneSign x.v * sign (q+t.2))

/-- Separate the old sign and the degree in the deletion sign. The two
choices below give the orientations in Sections 3 and 6, respectively. -/
def faces (a q : Int) (d : Chain α) (x : Address α) : Chain (Address α) :=
  baseFace x ++ d.map (oldFace x a) ++ (bits x.h).zipIdx.map (bitFace x q)

def normal (q : Int) (d : Chain α) (x : Address α) := faces 1 q d x

def front (d : Chain α) (x : Address α) := faces (sign (size x.h)) 0 d x

theorem base_move (r : Int) (b : Bool) (x : Address α) :
    (baseFace x).map (move r b) =
      (baseFace (mirror b x)).map (scale (multiplier r b x.h)) := by
  rcases x with ⟨o,h,v⟩
  cases b <;> cases v <;> rfl

theorem cone_sign (b : Bool) (v : Lane) : coneSign (side b v) = coneSign v := by
  simp only [coneSign, (side_rule b v).2.2]

theorem bit_move (q r : Int) (b : Bool) (x : Address α) (t : Nat × Nat)
    (ht : t ∈ (bits x.h).zipIdx) :
    move r b (bitFace x q t) =
      scale (multiplier r b x.h) (bitFace (mirror b x) (q+r) (reindex b x.h t)) := by
  obtain ⟨a,_,c⟩ := deletion q r b x.h (l:=t.1) (j:=t.2) ht
  simp only [move,bitFace,mirror,scale,reindex,cone_sign,a]
  rw [Int.mul_left_comm, c, Int.mul_left_comm]

theorem basis (q r : Int) (b : Bool) (d : Chain α) (x : Address α) :
    ((normal q d x).map (move r b)).Perm
      ((normal (q+r) d (mirror b x)).map (scale (multiplier r b x.h))) := by
  simp only [normal, faces, List.map_append, List.map_map]
  refine List.Perm.append (List.Perm.append (List.Perm.of_eq (base_move r b x)) ?_) ?_
  · apply List.Perm.of_eq
    apply List.map_congr_left
    intro t _
    simp only [Function.comp_apply,move,oldFace,scale,mirror,cone_sign]
  · have p := (List.isPerm_iff.mp (bit_order b x.h).1).map
      (scale (multiplier r b x.h) ∘ bitFace (mirror b x) (q+r))
    refine List.Perm.trans (List.Perm.of_eq ?_) p
    rw [List.map_map]
    exact List.map_congr_left (bit_move q r b x)

def linear (f : α → Chain α) (z : Chain α) : Chain α :=
  z.flatMap fun t => (f t.1).map (scale t.2)

def reweight (f : α → α) (u : α → Int) (t : α × Int) : α × Int :=
  (f t.1,u t.1*t.2)

theorem linear_map (d e : α → Chain α) (f : α → α) (u : α → Int)
    (h : ∀ x, ((d x).map (reweight f u)).Perm ((e (f x)).map (scale (u x))))
    (z : Chain α) :
    ((linear d z).map (reweight f u)).Perm (linear e (z.map (reweight f u))) := by
  induction z with
  | nil => exact .nil
  | cons t z ih =>
    simp only [linear, List.flatMap_cons, List.map_append, List.map_cons]
    refine List.Perm.append ?_ ih
    have a := (h t.1).map (scale t.2)
    simp only [List.map_map, Function.comp_def, scale, reweight] at a ⊢
    unfold scale
    simpa only [Int.mul_left_comm t.2, Int.mul_assoc] using a

def boundary (q : α → Int) (d : α → Chain α) :=
  linear fun x : Address α => normal (q x.old) (d x.old) x

/-- Translation leaves the old differential unchanged. No homogeneity or
cycle condition on the input chain is required. -/
theorem chain (q : α → Int) (d : α → Chain α) (r : Int) (b : Bool)
    (z : Chain (Address α)) :
    ((boundary q d z).map (move r b)).Perm
      (boundary (fun a => q a + r) d (z.map (move r b))) :=
  linear_map (fun x => normal (q x.old) (d x.old) x)
    (fun x => normal (q x.old+r) (d x.old) x) (mirror b) (fun x => multiplier r b x.h)
    (fun x => basis (q x.old) r b (d x.old) x) z

def evaluate (w : α → Int) (z : Chain α) : Int :=
  (z.map fun t => w t.1 * t.2).sum

theorem evaluate_perm {u v : Chain α} (p : u.Perm v) (w : α → Int) :
    evaluate w u = evaluate w v := by
  induction p with
  | nil => rfl
  | cons _ _ ih =>
    simp only [evaluate,List.map_cons,List.sum_cons] at ih ⊢
    rw [ih]
  | swap => simp only [evaluate,List.map_cons,List.sum_cons]; omega
  | trans _ _ a b => exact a.trans b

theorem coefficients (q : α → Int) (d : α → Chain α) (r : Int) (b : Bool)
    (z : Chain (Address α)) (w : Address α → Int) :
    evaluate w ((boundary q d z).map (move r b)) =
      evaluate w (boundary (fun a => q a + r) d (z.map (move r b))) :=
  evaluate_perm (chain q d r b z) w

/-- The standard three-row masks and the grading are transported on
the same occurrence. This statement applies to arbitrary sublevels. -/
def At (S : α → Nat) (q : α → Int) (U : Nat) (k : Int) (z : Chain (Address α)) :=
  ∀ t ∈ z, Legal S U t.1 ∧ grade q t.1 = k

theorem at_level (r : Int) (b : Bool) (q : α → Int) {S : α → Nat} {U : Nat}
    (hS : ∀ x, S x < 8) (hU : U < 8) (k : Int) (z : Chain (Address α)) :
    At (fun t => rows b (S t)) (fun t => q t + r) (rows b U) (k+r) (z.map (move r b)) ↔
      At S q U k z := by
  have cancel (a : Int) : a+r = k+r ↔ a = k := by omega
  simp only [At,List.forall_mem_map,move,new_grade,sublevel b (hS _) hU,cancel]

/-! With the horizontal cone coordinates first, the old differential
passes all |H| of them and horizontal deletion uses the index alone.
Move these coordinates past the old cell, keeping any vertical first. -/

def crossing (q : α → Int) (x : Address α) := sign (q x.old * size x.h)

def orient (q : α → Int) := reweight id (crossing q)

theorem cross_old (q : α → Int) (x : Address α) (t : α × Int)
    (ht : q t.1 = q x.old - 1) :
    orient q (oldFace x (sign (size x.h)) t) =
      scale (crossing q x) (oldFace x 1 t) := by
  simp only [orient,reweight,id_eq,crossing,oldFace,scale,ht,Int.one_mul]
  rw [Int.mul_left_comm, ← Int.mul_assoc (sign _) (sign _), ← sign_add,
    Int.sub_mul, Int.one_mul, Int.sub_add_cancel, Int.mul_left_comm]

theorem cross_bit (q : α → Int) (x : Address α) (t : Nat × Nat)
    (ht : t ∈ (bits x.h).zipIdx) :
    orient q (bitFace x 0 t) =
      scale (crossing q x) (bitFace x (q x.old) t) := by
  have e := ((bit_order false x.h).2 t ht).2
  simp only [orient,reweight,id_eq,crossing,bitFace,scale,Int.zero_add]
  rw [Int.mul_left_comm, ← sign_add, Int.mul_left_comm (sign _), ← sign_add, e,
    Int.natCast_add, Int.natCast_one, Int.mul_add, Int.mul_one]
  have a (m n p : Int) : sign (m+n+(n+p)) = sign (m+p) := by
    unfold sign; split <;> split <;> omega
  rw [a]

def Lowers (q : α → Int) (d : α → Chain α) : Prop :=
  ∀ a, ∀ t ∈ d a, q t.1 = q a - 1

theorem front_basis {q : α → Int} {d : α → Chain α} (hd : Lowers q d)
    (x : Address α) :
    (front (d x.old) x).map (orient q) =
      (normal (q x.old) (d x.old) x).map (scale (crossing q x)) := by
  simp only [front,normal,faces,List.map_append,List.map_map]
  have h : (baseFace x).map (orient q) = (baseFace x).map (scale (crossing q x)) := by
    unfold baseFace; split <;> rfl
  rw [h, List.map_congr_left (f:=orient q ∘ oldFace x (sign (size x.h)))
    (g:=scale (crossing q x) ∘ oldFace x 1)
    (fun t ht => cross_old q x t (hd _ t ht))]
  exact congrArg (_ ++ ·) (List.map_congr_left (cross_bit q x))

def frontBoundary (d : α → Chain α) := linear fun x : Address α => front (d x.old) x

theorem cellular {q : α → Int} {d : α → Chain α} (hd : Lowers q d)
    (z : Chain (Address α)) :
    ((frontBoundary d z).map (orient q)).Perm (boundary q d (z.map (orient q))) :=
  linear_map (fun x => front (d x.old) x) (fun x => normal (q x.old) (d x.old) x)
    id (crossing q) (fun x => .of_eq (front_basis hd x)) z

theorem cellular_shift (a : Block) (h : Mask) :
    multiplier ((a.shift : Int)-1) a.flip h =
      multiplier a.shift a.flip h * sign (size h) := by
  unfold multiplier
  rw [Int.sub_mul,Int.one_mul,← sign_add]
  unfold sign
  split <;> split <;> omega

/-! Compare the structured coordinates to the original named-cell
construction. The predecessor flag is part of the old address. -/

open ColumnModels (Cell Face Site hor ver pos horizontal vertical)

abbrev Slot := Nat × Bool

def readFace (t : Face) : Slot × Int := ((t.name,t.prev),ColumnTables.sign t.neg)

def source (x : Address Cell) : Address Slot := ⟨(x.old.name,false),x.h,x.v⟩

def encoded (x : Address Slot) : Nat :=
  let n := hor x.h.val x.old.1
  if x.v = .base then n else ver (mask x.v) n

def pack (t : Address Slot × Int) : Slot × Int := ((encoded t.1,t.1.old.2),t.2)

def terms (x : Address Cell) :=
  normal x.old.degree (x.old.bd.map readFace) (source x)

def horizontalCell (h : Mask) (x : Cell) : Cell :=
  let old := x.bd.map fun t => {t with name := hor h.val t.name}
  let remove := (bits h).zipIdx.map fun (l,j) =>
    Face.mk (hor (h.val-l) x.name) false ((x.degree + j)%2 == 1)
  ⟨hor h.val x.name,x.degree + size h,h.val,old ++ remove⟩

def coneCell (l : Nat) (x : Cell) : Cell :=
  let faces := x.bd.map fun t => Face.mk (ver l t.name) t.prev (!t.neg)
  ⟨ver l x.name,x.degree+1,l ||| x.mask,pos x.name :: faces⟩

def physical (x : Address Cell) : Cell :=
  let y := horizontalCell x.h x.old
  if x.v = .base then y else coneCell (mask x.v) y

def lane (s : Site) (v : Lane) : List (Address Cell) :=
  (List.finRange 8).flatMap fun h =>
    (s.filter (fun x => h.val &&& mask v == 0 && x.mask &&& h.val == 0)).map
      fun x => ⟨x,h,v⟩

def raw (s : Site) := [Lane.base,.left,.right].flatMap (lane s)

theorem horizontal_model (s : Site) :
    horizontal s = (lane s .base).map physical := by
  simp only [lane,mask,Nat.and_zero,beq_self_eq_true,Bool.true_and,
    List.map_flatMap,List.map_map,Function.comp_def]
  rfl

theorem vertical_model (s : Site) :
    vertical (horizontal s) = (raw s).map physical := by
  rw [vertical, horizontal_model]
  simp only [raw,List.flatMap_cons,List.flatMap_nil,List.append_nil,List.map_append,
    lane,mask,Nat.and_zero,beq_self_eq_true,Bool.true_and,List.filter_flatMap,
    List.map_flatMap,List.map_map,List.filter_map,List.filter_filter,Function.comp_def]
  rfl

theorem bool_sign (n j : Nat) :
    ColumnTables.sign ((n+j)%2 == 1) = sign ((n : Int) + j) := by
  simp only [ColumnTables.sign,beq_iff_eq,sign]
  split <;> split <;> omega

theorem bool_neg (a : Bool) :
    ColumnTables.sign (!a) = -ColumnTables.sign a := by cases a <;> rfl

theorem model_cell (x : Address Cell) :
    (physical x).name = encoded (source x) ∧
    (physical x).mask = label x ∧
    ((physical x).degree : Int) = grade (fun c => c.degree) x ∧
    (physical x).bd.map readFace = (terms x).map pack := by
  rcases x with ⟨c,h,v⟩
  cases v <;> simp only [physical,horizontalCell,coneCell,terms,source,
    pack,encoded,label,grade,normal,faces,oldFace,bitFace,baseFace,coneSign,
    mask,raiseBy,readFace,erase,pos,List.map_append,List.map_map,List.map_cons,
    List.nil_append,List.cons_append,Function.comp_def,↓reduceIte,
    reduceCtorEq,Int.natCast_add,Int.natCast_one,Int.natCast_zero,
    Int.add_zero,Int.one_mul,Int.neg_one_mul,Nat.zero_or,bool_neg,bool_sign,
    show ColumnTables.sign false = 1 from rfl, and_self]

/-- Cell degrees in ColumnModels are natural numbers. Here the shift is
natural so the result is again an actual Site. The earlier chain theorem
uses integers throughout. -/
def shifted (r : Nat) (b : Bool) (x : Cell) : Cell :=
  {x with degree := x.degree+r, mask := rows b x.mask}

def shiftedAddress (r : Nat) (b : Bool) (x : Address Cell) : Address Cell :=
  {mirror b x with old := shifted r b x.old}

theorem translate_model (r : Nat) (b : Bool) (s : Site) :
    s.map (shifted r b) = ColumnModels.translate r (s.map (shifted 0 b)) := by
  rw [ColumnModels.translate,List.map_map]
  rfl

theorem lane_perm (r : Nat) (b : Bool) {s : Site} (hs : ∀ x ∈ s, x.mask < 8)
    (v : Lane) :
    ((lane s v).map (shiftedAddress r b)).Perm
      (lane (s.map (shifted r b)) (side b v)) := by
  have p : ((List.finRange 8).map (reflect b)).Perm (List.finRange 8) := by
    apply List.isPerm_iff.mp; cases b <;> decide +kernel
  unfold lane
  refine List.Perm.trans (List.Perm.of_eq ?_) (p.flatMap_right _)
  rw [List.map_flatMap,List.flatMap_map]
  apply congrArg (fun f => List.flatMap f (List.finRange 8))
  funext h
  simp only [List.filter_map,List.map_map,Function.comp_def,shiftedAddress,mirror,shifted]
  apply congrArg
  apply List.filter_congr
  intro x hx
  apply Bool.eq_iff_iff.mpr
  simp only [Bool.and_eq_true,beq_iff_eq,reflect,(side_rule b v).1]
  exact and_congr (rows_rule b h ⟨_,lane_bound v⟩).1.symm
    (rows_rule b ⟨_,hs x hx⟩ h).1.symm

theorem raw_perm (r : Nat) (b : Bool) {s : Site} (hs : ∀ x ∈ s, x.mask < 8) :
    ((raw s).map (shiftedAddress r b)).Perm (raw (s.map (shifted r b))) := by
  simp only [raw,List.flatMap_cons,List.flatMap_nil,List.append_nil,List.map_append]
  have a := lane_perm r b hs
  have p := (a .base).append ((a .left).append (a .right))
  cases b
  · exact p
  · exact p.trans (List.Perm.append_left _ List.perm_append_comm)

theorem model_sites (r : Nat) (b : Bool) {s : Site} (hs : ∀ x ∈ s, x.mask < 8) :
    ((lane s .base).map (physical ∘ shiftedAddress r b)).Perm
      (horizontal (s.map (shifted r b))) ∧
    ((raw s).map (physical ∘ shiftedAddress r b)).Perm
      (vertical (horizontal (s.map (shifted r b)))) := by
  have e : side b .base = .base := by cases b <;> rfl
  rw [vertical_model, horizontal_model,
    ← List.map_map, ← List.map_map]
  exact ⟨by simpa only [e] using (lane_perm r b hs .base).map physical,
    (raw_perm r b hs).map physical⟩

theorem model_transport (r : Nat) (b : Bool) (x : Address Cell) :
    let y := shiftedAddress r b x
    (physical y).mask = rows b (physical x).mask ∧
    (physical y).degree = (physical x).degree + r ∧
    ((terms x).map (pack ∘ move r b)).Perm
      (((physical y).bd.map readFace).map (scale (multiplier r b x.h))) := by
  dsimp only
  obtain ⟨_,m,g,_⟩ := model_cell x
  obtain ⟨_,m',g',bd⟩ := model_cell (shiftedAddress r b x)
  rw [m',m,bd]
  refine ⟨(new_label b x).1,?_,?_⟩
  · apply Int.natCast_inj.mp
    rw [Int.natCast_add,g',g]
    dsimp only [grade,shiftedAddress,mirror,shifted]
    rw [rows_size,(side_rule b x.v).2.1,Int.natCast_add]
    omega
  · have p := (basis x.old.degree r b (x.old.bd.map readFace) (source x)).map pack
    simp only [List.map_map] at p ⊢
    unfold terms
    dsimp only [shiftedAddress,shifted]
    rw [Int.natCast_add]
    exact p

open ThreeRanks (St)
open ThreeColumnData (positions Evidence)
open ColumnModels (input family residue atPos model splitFamily AllModels)

theorem live_mask (ev : Evidence) {s : St} {o i c : Nat} (h : ColumnActions.Live s o i c) :
    c%10 < 8 :=
  ((ColumnTables.allowed (ThreeColumnData.specialize ev s) rfl h.1 h.1).2.2.1 c h.2.1).2.2.2

theorem block_label (ev : Evidence) (a c : Block) {o i k : Nat}
    (hk : ColumnActions.Live c.st o i k) :
    ColumnStart.mask (extend a c) k = rows a.flip (ColumnStart.mask c k) :=
  (rows_comp a.flip c.flip ⟨k%10,live_mask ev hk⟩).symm

/-- Read the masks of the actual inputs from the diagonal cell lists. -/
theorem input_masks (ev : Evidence) (am : AllModels) {s : St} {i : Nat}
    (hi : i < positions s) : ∀ x ∈ input s i, x.mask < 8 := by
  intro x hx
  have a := (am s i i hi hi).1
  rw [show ColumnModels.rowType i i = .same by simp [ColumnModels.rowType]] at a
  have mem : (0,x.name,x.degree,x.mask) ∈
      ColumnModels.names (family s) (residue s) (atPos s i) := by
    exact List.mem_flatMap.mpr ⟨.source,by simp [ColumnModels.objects],
      List.mem_map.mpr ⟨x,hx,rfl⟩⟩
  obtain ⟨c,hc,e⟩ := List.mem_map.mp (a.mem_iff.mpr mem)
  simp only [Prod.mk.injEq] at e
  rw [← e.2.2.2]
  exact live_mask ev (s:=s) (o:=0) (i:=i) ⟨hi,hc,e.1⟩

def coordinates (s : St) (i : Nat) :=
  if splitFamily (family s) then lane (input s i) .base else raw (input s i)

def operation (s : St) (t : Site) :=
  if splitFamily (family s) then horizontal t else vertical (horizontal t)

theorem state_model (s : St) (i : Nat) :
    model (family s) (residue s) (atPos s i) .raw = (coordinates s i).map physical := by
  change operation s (input s i) = _
  unfold operation coordinates
  split
  · exact horizontal_model _
  · exact vertical_model _

theorem state_transport (ev : Evidence) (am : AllModels) {s : St} {i : Nat}
    (hi : i < positions s) (r : Nat) (b : Bool) :
    ((coordinates s i).map (physical ∘ shiftedAddress r b)).Perm
      (operation s ((input s i).map (shifted r b))) := by
  have p := model_sites r b (input_masks ev am hi)
  unfold coordinates operation
  split
  · exact p.1
  · exact p.2

/-- In the front-coordinate convention a degree shift alone introduces
no new sign. Both routes through the orientation square agree. -/
theorem orient_move (q : α → Int) (r : Int) (b : Bool) (t : Address α × Int) :
    orient (fun x => q x + r) (move r b t) = move 0 b (orient q t) := by
  simp only [orient,reweight,id_eq,move,mirror,crossing,multiplier,rows_size,
    Int.zero_mul,Int.zero_add,Int.add_mul]
  rw [← Int.mul_assoc, ← Int.mul_assoc _ (sign _), ← sign_add, ← sign_add]
  cases b <;> simp only [sign,Bool.false_eq_true,↓reduceIte] <;>
    split <;> split <;> first | rfl | omega

theorem orient_inverse (q : α → Int) (z : Chain (Address α)) :
    (z.map (orient q)).map (orient q) = z := by
  simp [orient,reweight,List.map_map,Function.comp_def,crossing,← Int.mul_assoc,sign_sq]

/-- Direction needed for the section from the small output to the
cellular column. In a block of size shift d, take r = d - 1. -/
theorem to_cellular {q : α → Int} {d : α → Chain α} (hd : Lowers q d)
    (r : Int) (b : Bool) (z : Chain (Address α)) :
    let f := orient (fun x => q x + r) ∘ move r b
    ((boundary q d z).map f).Perm (frontBoundary d (z.map f)) := by
  let q' := fun x => q x + r
  have hd' : Lowers q' d := by
    intro a t ht
    unfold q'
    rw [hd a t ht]
    omega
  have p := (cellular hd' ((z.map (move r b)).map (orient q'))).map (orient q')
  rw [orient_inverse,orient_inverse] at p
  have w := ((chain q d r b z).map (orient q')).trans p.symm
  simpa only [List.map_map] using w

#print axioms deletion
#print axioms block_comp
#print axioms inverse
#print axioms at_level
#print axioms coefficients
#print axioms model_cell
#print axioms model_transport
#print axioms state_model
#print axioms state_transport
#print axioms to_cellular

end ColumnTransport
