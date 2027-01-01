import ColumnRepresent

/-!
A purely combinatorial description of the oriented faces. The word
of the ith face is obtained by removing one edge at its owning column.
Decoding the terms gives the literal ordered list of simplicial faces.
-/
namespace ColumnSpace.Grid
open ColumnTransport (Mask bits erase sign sign_add coneSign)
open ConeCodes (Lane)
variable {A B : Type}

def removed : List A → List (List A × Int)
  | [] => []
  | a::l => (l,1) :: (removed l).map fun t => (a::t.1,-t.2)

theorem removed_formula (l : List A) :
    removed l = (List.range l.length).map fun i => (l.eraseIdx i,(-1:Int)^i) := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [removed,List.length_cons,List.range_succ_eq_map,List.map_cons,
      List.eraseIdx_zero,List.tail_cons,Int.pow_zero,List.map_map,Function.comp_def,
      List.eraseIdx_cons_succ,Int.pow_succ,ih]
    simp

theorem removed_map (f : A → B) (l : List A) :
    removed (l.map f) = (removed l).map fun t => (t.1.map f,t.2) := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [List.map_cons,removed,ih,List.map_map,Function.comp_def]

theorem sign_inc (n : Nat) : sign (n.succ : Int) = -sign n := by
  rw [Int.natCast_succ,sign_add,show sign 1 = -1 from rfl]
  simp

theorem sign_pow (n : Nat) : sign n = (-1:Int)^n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [sign_inc,ih,Int.pow_succ]; simp

theorem removed_append (l t : List A) :
    removed (l++t) =
      ((removed l).map fun a => (a.1++t,a.2)) ++
      ((removed t).map fun a => (l++a.1,sign l.length * a.2)) := by
  induction l with
  | nil => simp [removed,show sign 0 = 1 from rfl]
  | cons a l ih =>
    simp only [List.cons_append,removed,ih,List.map_cons,List.map_append,
      List.map_map,Function.comp_def,List.length_cons,sign_inc,Int.neg_mul]

theorem removed_vert (n : Nat) (v : Lane) (l : List Edge) :
    removed (vert n v ++ l) =
      (if v = .base then [] else [(l,1)]) ++
      ((removed l).map fun a => (vert n v ++ a.1,coneSign v * a.2)) := by
  cases v <;> simp [vert,removed,coneSign]

theorem removed_rows : ∀ h : Mask, removed (rows h) =
    ((bits h).zipIdx.map fun t => (rows (erase h t.1),sign t.2)) := by
  decide +kernel

theorem removed_horiz (n : Nat) (h : Mask) : removed (horiz n h) =
    ((bits h).zipIdx.map fun t => (horiz n (erase h t.1),sign t.2)) := by
  simp only [horiz,removed_map,removed_rows,List.map_map,Function.comp_def]

def coneTerm (n : Nat) (h : Mask) (v : Lane) (w : Words n) : List (Words (n+1) × Int) :=
  if v = .base then [] else [((h,Lane.base,w),1)]

def oldTerm (n : Nat) (h : Mask) (v : Lane) (t : Words n × Int) : Words (n+1) × Int :=
  ((h,v,t.1),coneSign v*t.2)

def horTerm (n : Nat) (h : Mask) (v : Lane) (w : Words n) (t : Nat × Nat) :
    Words (n+1) × Int :=
  ((erase h t.1,v,w),coneSign v * sign ((edges n w).length + (t.2 : Int)))

def terms : (n : Nat) → Words n → List (Words n × Int)
  | 0, _ => []
  | n+1, (h,v,w) => coneTerm n h v w ++
      ((terms n w).map (oldTerm n h v) ++ (bits h).zipIdx.map (horTerm n h v w))

def readTerm (n : Nat) (t : Words n × Int) : List Edge × Int := (edges n t.1,t.2)

theorem cone_image (n : Nat) (h : Mask) (v : Lane) (w : Words n) :
    (coneTerm n h v w).map (readTerm (n+1)) =
      if v = .base then [] else [(edges n w ++ horiz n h,1)] := by
  cases v <;> rfl

theorem image_terms (n : Nat) (w : Words n) :
    (terms n w).map (readTerm n) = removed (edges n w) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    obtain ⟨h,v,w⟩ := w
    rw [terms,List.map_append,List.map_append,cone_image n h v w,edges_step n h v w,
      removed_vert,removed_append,←ih,removed_horiz]
    simp only [List.map_append,List.map_map,Function.comp_def,oldTerm,horTerm,readTerm,
      edges_step,sign_add]

theorem simplicial_terms (n : Nat) (w : Words n) :
    (terms n w).map (readTerm n) =
      (List.range (edges n w).length).map fun i => ((edges n w).eraseIdx i,(-1:Int)^i) :=
  (image_terms n w).trans (removed_formula _)

theorem terms_length (n : Nat) (w : Words n) : (terms n w).length = (edges n w).length := by
  simpa only [List.length_map,List.length_range] using congrArg List.length (simplicial_terms n w)

theorem face_at (n : Nat) (w : Words n) {i : Nat} (hi : i < (edges n w).length) :
    ∃ y : Words n, (terms n w)[i]? = some (y,(-1:Int)^i) ∧
      edges n y = (edges n w).eraseIdx i := by
  have p := congrArg (fun l => l[i]?) (simplicial_terms n w)
  have a := List.getElem?_eq_getElem (show i < (List.range (edges n w).length).length by simpa)
  simp only [List.getElem?_map,a,List.getElem_range,Option.map_some] at p
  cases t : (terms n w)[i]? with
  | none => simp [t] at p
  | some x =>
    obtain ⟨y,c⟩ := x
    simp only [t,Option.map_some,readTerm,Option.some.injEq,Prod.mk.injEq] at p
    exact ⟨y,by rw [p.2],p.1⟩

#print axioms simplicial_terms
#print axioms face_at
end ColumnSpace.Grid
