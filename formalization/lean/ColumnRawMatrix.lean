import ColumnRawColumn

/-!
Compare a pair of coefficients before summing against an input chain.
Read the X and Y columns from the same site dictionary. The sign of a
bit deletion and the sign of a cone copy are obtained independently.
-/

namespace ColumnEncoding
open ColumnActions (Live)
open ColumnMaps (degree)
open ColumnTransport (Address Slot Chain coneSign bits erase sign encoded oldFace bitFace
  baseFace evaluate readFace physical source pack normal)
open ColumnTransport.Rows (test)
open ColumnTransport.Vectors (incidence)
open ColumnModels (family symbol rowType Cell Face Position AllModels)
open ConeCodes (Lane)
open ThreeColumnData (Evidence)
open ThreeRanks (St)

/-- d denotes the horizontal entry, and e the matching identity entry. -/
def coneEntry (v w : Lane) (e d : Int) : Int :=
  (if v = .base ∧ w ≠ .base then e else 0) +
    if v = w then coneSign w * d else 0

def hit (p : Position) (t : Address Slot) (l : Chain (Address Slot)) : Int :=
  evaluate (test p (encoded t)) (l.map pack)

theorem hit_append (p : Position) (t : Address Slot) (l m : Chain (Address Slot)) :
    hit p t (l ++ m) = hit p t l + hit p t m := by
  simp [hit,evaluate,List.sum_append]

theorem hit_cons (p : Position) (t a : Address Slot) (c : Int) (l : Chain (Address Slot))
    (ht : t.old.1 < 100) (ha : a.old.1 < 100) :
    hit p t ((a,c)::l) =
      (if t.h = a.h ∧ t.v = a.v then test p t.old.1 a.old * c else 0) + hit p t l := by
  simp only [hit,evaluate,pack,List.map_cons,List.sum_cons,test,encoded_inj ha ht]
  by_cases k : t.h = a.h <;> by_cases w : t.v = a.v <;>
    simp [k,w,Ne.symm]

theorem hit_old (p : Position) (t a : Address Slot) (l : List Face)
    (ht : t.old.1 < 100) (hl : ∀ f ∈ l, f.name < 100) :
    hit p t ((l.map readFace).map (oldFace a 1)) =
      if t.h = a.h ∧ t.v = a.v then
        coneSign a.v * evaluate (test p t.old.1) (l.map readFace) else 0 := by
  induction l with
  | nil => simp [hit,evaluate]
  | cons f l ih =>
    rw [List.map_cons,List.map_cons]
    have hf : ({a with old := (readFace f).1} : Address Slot).old.1 < 100 := hl f (by simp)
    rw [oldFace,hit_cons _ _ _ _ _ ht hf,ih (fun x h => hl x (by simp [h]))]
    simp only [evaluate,List.map_cons,List.sum_cons,Int.one_mul]
    split <;> simp only [Int.mul_add,Int.mul_left_comm (coneSign a.v),Int.zero_add]

theorem hit_bits (p : Position) (t a : Address Slot) (q : Int)
    (ht : t.old.1 < 100) (ha : a.old.1 < 100) :
    hit p t ((bits a.h).zipIdx.map (bitFace a q)) =
      if t.v = a.v then coneSign a.v * (test p t.old.1 a.old * incidence q a.h t.h)
      else 0 := by
  unfold incidence
  generalize (bits a.h).zipIdx = l
  induction l with
  | nil => simp [hit,evaluate]
  | cons x l ih =>
    rw [List.map_cons,List.map_cons,List.sum_cons,bitFace,
      hit_cons _ _ {a with h := erase a.h x.1} _ _ ht ha,ih]
    by_cases h : t.h = erase a.h x.1 <;> by_cases e : t.v = a.v <;>
      simp only [eq_comm (a:=erase a.h x.1) (b:=t.h),h,e,↓reduceIte,and_self,
        and_true,and_false,Int.zero_add,Int.mul_add,
        Int.mul_left_comm (coneSign a.v)]

theorem hit_base (p : Position) (t a : Address Slot)
    (ht : t.old.1 < 100) (ha : a.old.1 < 100) :
    hit p t (baseFace a) =
      if t.v = .base ∧ a.v ≠ .base then
        (if t.h = a.h then test p t.old.1 a.old else 0) else 0 := by
  unfold baseFace
  split
  · next h => simp [hit,evaluate,h]
  · next h =>
    rw [hit_cons _ _ {a with v := .base} _ _ ht ha]
    by_cases e : t.v = Lane.base <;> simp [h,e,hit,evaluate]

theorem hit_normal (p : Position) (t a : Address Slot) (q : Int) (l : List Face)
    (ht : t.old.1 < 100) (ha : a.old.1 < 100) (hl : ∀ f ∈ l, f.name < 100) :
    hit p t (normal q (l.map readFace) a) =
      coneEntry t.v a.v
        (if t.h = a.h then test p t.old.1 a.old else 0)
        ((if t.h = a.h then evaluate (test p t.old.1) (l.map readFace) else 0) +
           test p t.old.1 a.old * incidence q a.h t.h) := by
  rw [normal,ColumnTransport.faces,hit_append,hit_append,hit_base _ _ _ ht ha,
    hit_old _ _ _ _ ht hl,hit_bits _ _ _ _ ht ha,coneEntry]
  by_cases h : t.h = a.h <;> by_cases v : t.v = a.v <;>
    simp only [h,v,and_self,and_true,and_false,↓reduceIte,Int.mul_add,
      Int.add_assoc,Int.zero_add,Int.add_zero]

def diagonal (i j : Nat) (a u : Addr) : Int :=
  if i = j ∧ a.old = u.old then 1 else 0

def sameEntry (i j : Nat) (a u : Addr) :=
  if a.h = u.h then diagonal i j a u else 0

def horizontalEntry (s : St) (i j : Nat) (a u : Addr) :=
  (if a.h = u.h then mat s .source i j a.old u.old else 0) +
    diagonal i j a u * incidence (degree u.old) u.h a.h

def columnEntry (s : St) (i j : Nat) (a u : Addr) :=
  coneEntry a.v u.v (sameEntry i j a u) (horizontalEntry s i j a u)

theorem old_diagonal {s : St} {i j : Nat} {a u : Addr}
    (ha : Active s i a) (hu : Active s j u) :
    test (rowType i j) (symbol (family s) a.old) (symbol (family s) u.old,false)
      = diagonal i j a u := by
  by_cases h : i = j
  · subst j
    have iff : symbol (family s) u.old = symbol (family s) a.old ↔ a.old = u.old :=
      ⟨fun e => same_code ha.1 hu.1 e.symm,fun e => by rw [e]⟩
    simp [test,diagonal,rowType,iff]
  · simp only [test,diagonal,rowType,h,false_and,↓reduceIte,Bool.false_eq_true]
    split <;> simp

def addressName (s : St) (a : Addr) : Address Slot :=
  ⟨(symbol (family s) a.old,false),a.h,inner s a.v⟩

/-- Entry of the actual Y table, including vertical terms in a direct
case, and with both lane arguments equal to base in a split case. -/
theorem y_entry (ev : Evidence) (am : AllModels) {s : St} {i j : Nat} {a u : Addr}
    {p w : Port} (r : Rel s i a p) (c : Rel s j u w) :
    mat s .raw i j p.2 w.2 =
      coneEntry (inner s a.v) (inner s u.v) (sameEntry i j a u) (horizontalEntry s i j a u) := by
  obtain ⟨x,hx,n⟩ := at_name am .source c.1.1
  have ny : (physical (placed s u x)).name = symbol (family s) w.2 :=
    (placed_name n).trans c.2.2.2.symm
  have orig := matrix_cell ev am .source r.1.1 c.1.1 hx n.1
  rw [matrix_cell ev am .raw r.2.1.1 c.2.1.1 (placed_site c.1 hx n) ny,
    (ColumnTransport.model_cell _).2.2.2,r.2.2.2]
  have t : source (placed s u x) = addressName s u := by
    simp only [placed,source,addressName,n.1]
  rw [ColumnTransport.terms,t]
  change hit (rowType i j) (addressName s a)
    (normal x.degree (x.bd.map readFace) (addressName s u)) = _
  have hl := ColumnTransport.Rows.short_input (family s) (ColumnModels.residue s)
    (ColumnModels.atPos s j) x hx
  rw [hit_normal _ _ _ _ _ (short_name am r.1.1) (short_name am c.1.1) hl.2]
  simp only [addressName,n.2.2,old_diagonal r.1 c.1,sameEntry,horizontalEntry,orig]
  rfl

theorem same_y (am : AllModels) {s : St} {i j : Nat} {a u : Addr} {p w : Port}
    (r : Rel s i a p) (c : Rel s j u w) (sp : ColumnModels.splitFamily (family s) = true) :
    (if i = j ∧ p.2 = w.2 then (1:Int) else 0) = sameEntry i j a u := by
  by_cases h : i = j
  · subst j
    have same : p.2 = w.2 ↔ tag s a = tag s u := by
      rw [← r.2.2.2,← c.2.2.2]
      exact ⟨congrArg _,same_code r.2.1.1 c.2.1.1⟩
    unfold tag at same
    rw [encoded_inj (short_name am r.1.1) (short_name am c.1.1)] at same
    have orig : symbol (family s) a.old = symbol (family s) u.old ↔ a.old = u.old :=
      ⟨same_code r.1.1 c.1.1,congrArg _⟩
    simp only [inner,sp,↓reduceIte,true_and,orig] at same
    simp only [same,sameEntry,diagonal,true_and]
    split <;> simp_all
  · simp [sameEntry,diagonal,h]

def rawEntry (s : St) (i j : Nat) (p w : Port) :=
  coneEntry p.1 w.1 (if i = j ∧ p.2 = w.2 then 1 else 0) (mat s .raw i j p.2 w.2)

/-- The virtual cone in a direct case is supported only in the base. -/
theorem matching (ev : Evidence) (am : AllModels) {s : St} {i j : Nat} {a u : Addr}
    {p w : Port} (r : Rel s i a p) (c : Rel s j u w) :
    rawEntry s i j p w = columnEntry s i j a u := by
  have base (e d : Int) : coneEntry .base .base e d = d := by simp [coneEntry,coneSign]
  rw [rawEntry,y_entry ev am r c,r.2.2.1,c.2.2.1,columnEntry]
  by_cases h : ColumnModels.splitFamily (family s) = true
  · simp only [inner,outer,h,↓reduceIte,base,same_y am r c h]
  · simp only [inner,outer,h,Bool.false_eq_true,↓reduceIte,base]

#print axioms y_entry
#print axioms matching
end ColumnEncoding
