import ColumnHandoff

/-!
From a reduced vector to the tuple of next input vectors.
The principal part has occurrence index 0. Extra copies use the
physical output position as occurrence index, before renumbering.
Each copy has its own X coordinate vector.
-/
namespace ColumnHandoff
open ColumnTables ColumnActions
open ColumnModels (Family family residue atPos)
open ColumnMaps (degree Pure Additive)
open ColumnBranches (Block ends)
open ColumnStart (mask)
open ConeCodes (row Signal layer total by_rows)
open ThreeColumnData (positions tables period Evidence)
open ThreeRanks (St)
open Part

structure Tuple where
  atPart : Part → Nat → Vec

instance : Zero Tuple := ⟨⟨fun _ _ => 0⟩⟩
instance : Add Tuple := ⟨fun x y => ⟨fun a p => x.atPart a p + y.atPart a p⟩⟩

theorem tup {x y : Tuple} (h : ∀ a p, x.atPart a p = y.atPart a p) : x = y := by
  cases x; cases y
  exact congrArg Tuple.mk (funext fun a => funext (h a))

def Copy (s : St) (a : Part) (p : Nat) :=
  if a = spine then p = 0 else p < positions s ∧ emitted s a p = true

instance (s : St) (a : Part) (p : Nat) : Decidable (Copy s a p) := by
  unfold Copy; infer_instance

def copyAt (a : Part) (i : Nat) := if a = spine then 0 else i
def localAt (a : Part) (i : Nat) := if a = spine then i else 0
def address (a : Part) (p j : Nat) := if a = spine then j else p

abbrev Target (s : St) (a : Part) := (dest s a).st
abbrev Active (s : St) (a : Part) (p j x : Nat) :=
  Copy s a p ∧ Live (Target s a) 0 j x

def AtLevel (s : St) (U : Nat) (v : Tuple) :=
  ∀ a p j x, (v.atPart a p).val j x ≠ 0 →
    Active s a p j x ∧ mask (dest s a) x &&& U = mask (dest s a) x

def AtDegree (s : St) (q : Int) (v : Tuple) :=
  ∀ a p, Pure (q-(dest s a).shift) (v.atPart a p)

abbrev Index (s : St) := domain (op (family s))

theorem tiny (s : St) {a : Part} (ha : a ≠ spine) :
    positions (Target s a) = 1 := by
  rw [Target, dest, ite_eq_right ha]
  generalize family s = f
  cases f <;> rfl

theorem coords {s : St} {a : Part} {p j x : Nat} (h : Active s a p j x) :
    address a p j < positions s ∧ copyAt a (address a p j) = p ∧
    localAt a (address a p j) = j := by
  obtain ⟨hp,hj⟩ := h
  by_cases ha : a = spine
  · subst a
    have e : p = 0 := by simpa [Copy] using hp
    exact ⟨no_pad (s:=s) hj, e.symm, rfl⟩
  · have r := hj.1
    rw [tiny s ha] at r
    rw [Copy, ite_eq_right ha] at hp
    simp [address,copyAt,localAt,ha,hp.1,show j = 0 by omega]

theorem diag {s : St} {a : Part} {i x : Nat} (hi : i < positions s)
    (hx : x/10000 = 0) :
    x ∈ (inputOn (family s) (residue s) (atPos s i) (decide (i=i))
      (layer (nextState s) i i) a).cells ↔
    Active s a (copyAt a i) (localAt a i) x := by
  have b := (sizes s).1
  by_cases ha : a = spine
  · subst a
    simp [inputOn, Active, Copy, copyAt, localAt, Target, dest, Live, hx,
      layer, cell, show i < positions (nextState s) by omega]
  · have h := tiny s ha
    rw [Target, dest, ite_eq_right ha] at h
    simp only [inputOn, firing, ite_eq_right ha, decide_true, Bool.true_and, Active, Copy,
      copyAt, localAt, Target, dest, Live, hi, h, hx, emitted]
    split <;> simp_all [cell,layer,external]

theorem key_live {s : St} {k : Key} (hk : k ∈ keys (family s)) (i : Nat) :
    Live s (Index s) i k.out ↔
    Active s k.side (copyAt k.side i) (localAt k.side i) k.x := by
  have t := (key_rule _ _ hk).2.2
  by_cases hi : i < positions s
  · have e := ((bridge s hi hi).2.2 _ hk).1
    exact ⟨fun h => (diag hi t.1).mp (e.mp h.2.1), fun h =>
      ⟨hi,e.mpr ((diag hi t.1).mpr h),t.2.1⟩⟩
  · refine iff_of_false (fun h => hi h.1) ?_
    intro h
    have b := (coords h).1
    by_cases u : k.side = spine <;> simp [address,localAt,copyAt,u,hi] at b

theorem parse_live {s : St} {i y : Nat} (h : Live s (Index s) i y) :
    ∃ k ∈ keys (family s), k.out = y := by
  have e := (bridge s h.1 h.1).1 y h.2.1 h.2.2
  unfold parse at e
  obtain ⟨k,hk⟩ := Option.isSome_iff_exists.mp e
  exact ⟨k,List.mem_of_find?_eq_some hk, by simpa using List.find?_some hk⟩

theorem encode_live {s : St} {a : Part} {p j x : Nat} (h : Active s a p j x) :
    ∃ k ∈ keys (family s), k.side = a ∧ k.x = x := by
  obtain ⟨hi,e,b⟩ := coords h
  have d := diag (a:=a) hi h.2.2.2
  rw [e,b] at d
  have t := (bridge s hi hi).2.1 a x (d.mpr h) h.2.2.2
  unfold encode at t
  obtain ⟨k,hk⟩ := Option.isSome_iff_exists.mp t
  exact ⟨k,List.mem_of_find?_eq_some hk, by simpa using List.find?_some hk⟩

def extract (f : Family) (a : Part) (v : Vec) : Vec := ⟨fun i x =>
  match encode f a x with
  | none => 0
  | some k => v.val i k.out⟩

def splitVec (s : St) (v : Vec) : Tuple := ⟨fun a p =>
  if Copy s a p then
    let w := extract (family s) a v
    if a = spine then w else ⟨fun j x => if j = 0 then w.val p x else 0⟩
  else 0⟩

def fuse (s : St) (w : Tuple) : Vec := ⟨fun i y =>
  match parse (family s) y with
  | none => 0
  | some k => (w.atPart k.side (copyAt k.side i)).val (localAt k.side i) k.x⟩

theorem extract_add (f : Family) (a : Part) : Additive (extract f a) := by
  intro v w
  apply ext
  intro i x
  cases h : encode f a x <;> simp [extract,h]

theorem split_add (s : St) : Additive (splitVec s) := by
  intro v w
  apply tup
  intro a p
  change _ = (splitVec s v).atPart a p + (splitVec s w).atPart a p
  apply ext
  intro j x
  by_cases e : Copy s a p
  · simp only [splitVec, e, ite_true, extract_add _ _ v w]
    split <;> simp <;> split <;> simp
  · simp [splitVec,e]

theorem fuse_add (s : St) : Additive (fuse s) := by
  intro v w
  apply ext
  intro i y
  cases h : parse (family s) y <;> simp [fuse,h] <;> rfl

theorem split_at {s : St} {k : Key} (hk : k ∈ keys (family s)) (v : Vec)
    {p j : Nat} (h : Active s k.side p j k.x) :
    ((splitVec s v).atPart k.side p).val j k.x =
    v.val (address k.side p j) k.out := by
  by_cases a : k.side = spine
  · simp only [splitVec,h.1,ite_true,ite_eq_left a,address,extract,(key_rule _ _ hk).1]
  · have e := h.2.1
    rw [tiny s a] at e
    simp only [splitVec,h.1,ite_true,ite_eq_right a, show j = 0 by omega,
      address,extract,(key_rule _ _ hk).1]

theorem fuse_at {s : St} {k : Key} (hk : k ∈ keys (family s)) (w : Tuple) (i : Nat) :
    (fuse s w).val i k.out =
      (w.atPart k.side (copyAt k.side i)).val (localAt k.side i) k.x := by
  simp [fuse,(key_rule _ _ hk).2.1]

theorem split_nonzero {s : St} {v : Vec} {a : Part} {p j x U : Nat}
    (hv : Level s (Index s) U v) (h : ((splitVec s v).atPart a p).val j x ≠ 0) :
    Active s a p j x := by
  have cp : Copy s a p := Classical.byContradiction fun e => by simp [splitVec,e] at h
  have loc : a = spine ∨ j = 0 := by
    by_cases b : a = spine
    · exact .inl b
    exact .inr (Classical.byContradiction fun e => by simp [splitVec,b,cp,e] at h)
  have nz : (extract (family s) a v).val (address a p j) x ≠ 0 := by
    by_cases b : a = spine
    · simpa only [splitVec,cp,ite_true,ite_eq_left b,address] using h
    · simpa only [splitVec,cp,ite_true,ite_eq_right b,address,
        ite_eq_left (loc.resolve_left b)] using h
  cases e : encode (family s) a x with
  | none => simp [extract,e] at nz
  | some k =>
    have key := List.mem_of_find?_eq_some e
    have desc : k.side = a ∧ k.x = x := by simpa using List.find?_some e
    simp only [extract,e] at nz
    have t := (key_live key _).mp (hv _ _ nz).1
    rw [desc.1,desc.2] at t
    rcases loc with rfl|rfl
    · simpa [copyAt,localAt,address,Copy,show p = 0 by simpa [Copy] using cp] using t
    · by_cases b : a = spine <;> simp_all [copyAt,localAt,address,Copy] <;> exact t

theorem split_level {s : St} {v : Vec} {U : Nat}
    (hv : Level s (Index s) U v) : AtLevel s U (splitVec s v) := by
  intro a p j x h
  have ac := split_nonzero hv h
  obtain ⟨k,hk,rfl,rfl⟩ := encode_live ac
  rw [split_at hk v ac] at h
  refine ⟨ac,?_⟩
  rw [← (tagged s hk).2]
  exact (hv _ _ h).2

theorem split_degree {s : St} {v : Vec} {q : Int} {U : Nat}
    (hv : Level s (Index s) U v) (pv : Pure q v) :
    AtDegree s q (splitVec s v) := by
  intro a p j x h
  have ac := split_nonzero hv h
  obtain ⟨k,hk,rfl,rfl⟩ := encode_live ac
  rw [split_at hk v ac] at h
  have b := pv _ _ h
  rw [(tagged s hk).1] at b
  omega

theorem fuse_nonzero {s : St} {w : Tuple} {i y U : Nat}
    (hw : AtLevel s U w) (h : (fuse s w).val i y ≠ 0) :
    Live s (Index s) i y := by
  cases e : parse (family s) y with
  | none => simp [fuse,e] at h
  | some k =>
    have hk := List.mem_of_find?_eq_some e
    have d : k.out = y := by simpa using List.find?_some e
    subst y
    rw [fuse_at hk] at h
    exact (key_live hk i).mpr (hw _ _ _ _ h).1

theorem fuse_level {s : St} {w : Tuple} {U : Nat}
    (hw : AtLevel s U w) : Level s (Index s) U (fuse s w) := by
  intro i y h
  have ac := fuse_nonzero hw h
  obtain ⟨k,hk,rfl⟩ := parse_live ac
  rw [fuse_at hk] at h
  refine ⟨ac,?_⟩
  rw [inside,(tagged s hk).2]
  exact (hw _ _ _ _ h).2

theorem fuse_degree {s : St} {w : Tuple} {q : Int} {U : Nat}
    (hw : AtLevel s U w) (pw : AtDegree s q w) : Pure q (fuse s w) := by
  intro i y h
  have ac := fuse_nonzero hw h
  obtain ⟨k,hk,rfl⟩ := parse_live ac
  rw [fuse_at hk] at h
  rw [(tagged s hk).1,pw _ _ _ _ h]
  omega

theorem fuse_split {s : St} {v : Vec} {U : Nat}
    (hv : Level s (Index s) U v) : fuse s (splitVec s v) = v := by
  apply ext
  intro i y
  by_cases h : Live s (Index s) i y
  · obtain ⟨k,hk,rfl⟩ := parse_live h
    rw [fuse_at hk,split_at hk v ((key_live hk i).mp h)]
    by_cases u : k.side = spine <;> simp [address,localAt,copyAt,u]
  · exact Eq.trans (Classical.byContradiction (fun e => h (fuse_nonzero (split_level hv) e)))
      (Classical.byContradiction (fun e => h (hv _ _ e).1)).symm

theorem split_fuse {s : St} {w : Tuple} {U : Nat}
    (hw : AtLevel s U w) : splitVec s (fuse s w) = w := by
  apply tup
  intro a p
  apply ext
  intro j x
  by_cases h : Active s a p j x
  · obtain ⟨k,hk,rfl,rfl⟩ := encode_live h
    obtain ⟨_,e,b⟩ := coords h
    rw [split_at hk (fuse s w) h,fuse_at hk,e,b]
  · exact Eq.trans (Classical.byContradiction (fun e => h (split_nonzero (fuse_level hw) e)))
      (Classical.byContradiction (fun e => h (hw _ _ _ _ e).1)).symm

theorem whole_part {s : St} {w : Tuple} {U : Nat} (h : AtLevel s U w)
    (ev : Evidence) (a : Part) (p : Nat) : Level (Target s a) 0 7 (w.atPart a p) := by
  intro j x e
  have b := (h a p j x e).1.2
  exact ⟨b,ColumnBlank.inside_all ev b⟩

theorem only_active {s : St} {w : Tuple} {U : Nat} (h : AtLevel s U w)
    {a : Part} {p : Nat} (hp : ¬Copy s a p) : w.atPart a p = 0 := by
  apply ext
  intro j x
  exact Classical.byContradiction fun e => hp (h a p j x e).1.1

#print axioms fuse_split
#print axioms split_fuse
end ColumnHandoff
