import ConeCodes

/-!
The address translation between a vector in W and a triple
of vectors on Z respects every sublevel and has a two-sided inverse.
-/

namespace ConeCodes
open ColumnTables ColumnActions
open ColumnModels (family Family)
open ThreeRanks (St)
open Lane

theorem encoding {f : Family} {a : Lane} {z : Nat} {k : Key}
    (h : encode f a z = some k) : k ∈ keys f ∧ k.side = a ∧ k.z = z := by
  exact ⟨List.mem_of_find?_eq_some h, by simpa [encode] using List.find?_some h⟩

theorem parsing {f : Family} {w : Nat} {k : Key}
    (h : parse f w = some k) : k ∈ keys f ∧ k.w = w := by
  exact ⟨List.mem_of_find?_eq_some h, by simpa [parse] using List.find?_some h⟩

def part (u : Cone) : Lane → Vec
  | base => u.base
  | left => u.left
  | right => u.right

def extract (f : Family) (a : Lane) (v : Vec) : Vec := ⟨fun i z =>
  match encode f a z with
  | some k => v.val i k.w
  | none => 0⟩

def unpack (s : St) (v : Vec) : Cone :=
  ⟨extract (family s) base v, extract (family s) left v, extract (family s) right v⟩

def pack (s : St) (u : Cone) : Vec := ⟨fun i w =>
  match parse (family s) w with
  | some k => (part u k.side).val i k.z
  | none => 0⟩

theorem piece (s : St) (v : Vec) (a : Lane) :
    part (unpack s v) a = extract (family s) a v := by cases a <;> rfl

theorem parts {u v : Cone} (h : ∀ a, part u a = part v a) : u = v :=
  cone_ext (h base) (h left) (h right)

theorem extract_at {f : Family} {k : Key} (hk : k ∈ keys f) (v : Vec) (i : Nat) :
    (extract f k.side v).val i k.z = v.val i k.w := by
  simp [extract, (key_rule f k hk).1]

theorem pack_at {s : St} {k : Key} (hk : k ∈ keys (family s)) (u : Cone) (i : Nat) :
    (pack s u).val i k.w = (part u k.side).val i k.z := by
  simp [pack, (key_rule _ _ hk).2.1]

def Ready (s : St) (U : Nat) (a : Lane) (v : Vec) :=
  ∀ i z, v.val i z ≠ 0 →
    Live s 2 i z ∧ inside U z ∧ fits a z = true ∧ (mask a &&& U) = mask a

theorem permitted {s : St} {U : Nat} {u : Cone} :
    Allowed s 2 U u ↔ ∀ a, Ready s U a (part u a) := by
  constructor
  · rintro ⟨a,b,c,d,e,l,r⟩ m i z h
    cases m with
    | base =>
      exact ⟨(a i z h).1,(a i z h).2,rfl,Nat.zero_and _⟩
    | left =>
      refine ⟨(b i z h).1,(b i z h).2,?_,?_⟩
      · exact beq_iff_eq.mpr (d i z h).2
      · apply Classical.byContradiction
        intro x
        exact h (by simp [part, l x])
    | right =>
      refine ⟨(c i z h).1,(c i z h).2,?_,?_⟩
      · exact beq_iff_eq.mpr (e i z h).2
      · apply Classical.byContradiction
        intro x
        exact h (by simp [part, r x])
  · intro h
    refine ⟨?_,?_,?_,?_,?_,?_,?_⟩
    · intro i z t; exact ⟨(h base i z t).1,(h base i z t).2.1⟩
    · intro i z t; exact ⟨(h left i z t).1,(h left i z t).2.1⟩
    · intro i z t; exact ⟨(h right i z t).1,(h right i z t).2.1⟩
    · intro i z t; exact ⟨(h left i z t).1,beq_iff_eq.mp (h left i z t).2.2.1⟩
    · intro i z t; exact ⟨(h right i z t).1,beq_iff_eq.mp (h right i z t).2.2.1⟩
    · intro g; apply ext; intro i r
      exact Classical.byContradiction (fun t => g (h left i r t).2.2.2)
    · intro g; apply ext; intro i r
      exact Classical.byContradiction (fun t => g (h right i r t).2.2.2)

theorem mask_union (a b U : Nat) :
    ((a ||| b) &&& U) = a ||| b ↔ (a &&& U) = a ∧ (b &&& U) = b := by
  constructor
  · intro h
    constructor <;> apply Nat.eq_of_testBit_eq <;> intro i <;>
      have e := congrArg (fun n => Nat.testBit n i) h <;>
      simp only [Nat.testBit_and, Nat.testBit_or] at e ⊢ <;>
      cases ha : a.testBit i <;> cases hb : b.testBit i <;> cases hU : U.testBit i <;>
      simp_all
  · rintro ⟨h,g⟩
    rw [Nat.and_or_distrib_right, h, g]

theorem inside_key {f : Family} {k : Key} (hk : k ∈ keys f) (U : Nat) :
    inside U k.w ↔ inside U k.z ∧ (mask k.side &&& U) = mask k.side := by
  unfold inside
  rw [(key_rule f k hk).2.2.2.2.2.1, mask_union]

theorem key_live {s : St} (hs : Split s) {k : Key} (hk : k ∈ keys (family s)) (i : Nat) :
    Live s 2 i k.z ↔ Live s 3 i k.w := by
  have e := key_rule _ _ hk
  have a := ((compatible hs i i).2 k hk).1
  simp only [Live, e.2.2.1, e.2.2.2.1, and_true, cell]
  exact and_congr_right fun _ => a

theorem unpacked {s : St} (hs : Split s) {U : Nat} {v : Vec} (hv : Level s 3 U v) :
    Allowed s 2 U (unpack s v) := by
  apply permitted.mpr
  intro a
  rw [piece]
  intro i z h
  cases hp : encode (family s) a z with
  | none => simp [extract,hp] at h
  | some k =>
    obtain ⟨hk,h1,h2⟩ := encoding hp
    subst a z
    rw [extract_at hk] at h
    have g := hv i k.w h
    have q := (inside_key hk U).mp g.2
    exact ⟨(key_live hs hk i).mpr g.1,q.1,(key_rule _ _ hk).2.2.2.2.1,q.2⟩

theorem packed {s : St} (hs : Split s) {U : Nat} {u : Cone} (hu : Allowed s 2 U u) :
    Level s 3 U (pack s u) := by
  intro i w h
  cases hp : parse (family s) w with
  | none => simp [pack,hp] at h
  | some k =>
    obtain ⟨hk,h1⟩ := parsing hp
    subst w
    rw [pack_at hk] at h
    obtain ⟨live,level,_,a⟩ := (permitted.mp hu k.side) i k.z h
    exact ⟨(key_live hs hk i).mp live,(inside_key hk U).mpr ⟨level,a⟩⟩

theorem z_present {s : St} (hs : Split s) {i z : Nat} (hr : Live s 2 i z)
    {a : Lane} (ha : fits a z = true) : ∃ k, encode (family s) a z = some k := by
  have q := (compatible hs i i).1 z hr.2.1
  simp only [codedCell, hr.2.2, ite_true] at q
  have e := List.all_eq_true.mp q a (by cases a <;> simp)
  exact Option.isSome_iff_exists.mp (by simpa [ha] using e)

theorem w_present {s : St} (hs : Split s) {i w : Nat} (hr : Live s 3 i w) :
    ∃ k, parse (family s) w = some k := by
  have q := (compatible hs i i).1 w hr.2.1
  exact Option.isSome_iff_exists.mp (by simpa [codedCell,hr.2.2] using q)

theorem restore {s : St} (hs : Split s) {U : Nat} {v : Vec} (hv : Level s 3 U v) :
    pack s (unpack s v) = v := by
  apply ext
  intro i w
  cases hp : parse (family s) w with
  | none =>
    have q : v.val i w = 0 := by
      apply Classical.byContradiction
      intro e
      obtain ⟨_,hk⟩ := w_present hs (hv i w e).1
      simp [hp] at hk
    simp [pack,hp,q]
  | some k =>
    obtain ⟨hk,h1⟩ := parsing hp
    subst w
    rw [pack_at hk, piece, extract_at hk]

theorem recover {s : St} (hs : Split s) {U : Nat} {u : Cone} (hu : Allowed s 2 U u) :
    unpack s (pack s u) = u := by
  apply parts
  intro a
  rw [piece]
  apply ext
  intro i z
  cases hp : encode (family s) a z with
  | none =>
    have q : (part u a).val i z = 0 := by
      apply Classical.byContradiction
      intro e
      obtain ⟨hr,_,ha,_⟩ := (permitted.mp hu a) i z e
      obtain ⟨_,hk⟩ := z_present hs hr ha
      simp [hp] at hk
    simp [extract,hp,q]
  | some k =>
    obtain ⟨hk,h1,h2⟩ := encoding hp
    subst a z
    rw [extract_at hk, pack_at hk]

#print axioms restore
#print axioms recover
end ConeCodes
