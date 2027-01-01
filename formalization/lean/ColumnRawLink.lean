import ColumnRawNames

/-! The address relation is a bijection on live cells. Both directions
preserve the full new mask and the degree including the vertical lane. -/
namespace ColumnEncoding
open ColumnModels (family input symbol splitFamily AllModels Cell)
open ColumnTransport (Address Mask lane raw coordinates source physical encoded label grade)
open ColumnMaps (degree)
open ColumnActions (Live Cone)
open ColumnTransport.Vectors (Column)
open ConeCodes (mask raiseBy Lane)
open ThreeRanks (St)

theorem in_lane (l : ColumnModels.Site) (v : Lane) (x : Address Cell) :
    x ∈ lane l v ↔
      x.old ∈ l ∧ x.old.mask &&& x.h.val = 0 ∧ x.h.val &&& mask v = 0 ∧ x.v = v := by
  constructor
  · intro hx
    obtain ⟨h,_,hm⟩ := List.mem_flatMap.mp hx
    obtain ⟨c,hc,rfl⟩ := List.mem_map.mp hm
    have hf := List.mem_filter.mp hc
    simp only [Bool.and_eq_true,beq_iff_eq] at hf
    exact ⟨hf.1,hf.2.2,hf.2.1,rfl⟩
  · rintro ⟨hc,a,b,e⟩
    subst v
    exact List.mem_flatMap.mpr ⟨x.h,List.mem_finRange _,List.mem_map.mpr
      ⟨x.old,List.mem_filter.mpr ⟨hc,by simp [a,b]⟩,rfl⟩⟩

theorem in_coordinates (s : St) (i : Nat) (x : Address Cell) :
    x ∈ coordinates s i ↔
      x.old ∈ input s i ∧ x.old.mask &&& x.h.val = 0 ∧ x.h.val &&& mask x.v = 0 ∧
      (splitFamily (family s) = true → x.v = .base) := by
  unfold coordinates
  split
  · next h =>
    rw [in_lane]
    constructor
    · rintro ⟨hx,a,b,e⟩
      exact ⟨hx,a,e.symm ▸ b,fun _ => e⟩
    · rintro ⟨hx,a,b,e⟩
      exact ⟨hx,a,by rw [← e h]; exact b,e h⟩
  · next h =>
    constructor
    · intro hx
      obtain ⟨v,_,hv⟩ := List.mem_flatMap.mp hx
      obtain ⟨hc,a,b,e⟩ := (in_lane _ _ _).mp hv
      subst v
      exact ⟨hc,a,b,fun w => (h w).elim⟩
    · rintro ⟨hc,a,b,_⟩
      exact List.mem_flatMap.mpr ⟨x.v,by cases x.v <;> simp,
        (in_lane _ _ _).mpr ⟨hc,a,b,rfl⟩⟩

def placed (s : St) (a : Addr) (x : Cell) : Address Cell := ⟨x,a.h,inner s a.v⟩

theorem placed_mem {s : St} {i : Nat} {a : Addr} (ha : Active s i a)
    {x : Cell} (hx : x ∈ input s i) (h : Named s a.old x) :
    placed s a x ∈ coordinates s i := by
  rw [in_coordinates]
  refine ⟨hx,by dsimp only [placed]; rw [h.2.1]; exact ha.2.1,?_,?_⟩
  · dsimp only [placed,inner]
    split
    · exact Nat.and_zero _
    · exact ha.2.2
  · intro e
    simp [placed,inner,e]

theorem placed_site {s : St} {i : Nat} {a : Addr} (ha : Active s i a)
    {x : Cell} (hx : x ∈ input s i) (h : Named s a.old x) :
    physical (placed s a x) ∈ site s i .raw := by
  rw [site,ColumnTransport.state_model]
  exact List.mem_map_of_mem (placed_mem ha hx h)

theorem placed_name {s : St} {a : Addr} {x : Cell} (h : Named s a.old x) :
    (physical (placed s a x)).name = tag s a := by
  rw [(ColumnTransport.model_cell _).1]
  simp only [tag,source,placed,h.1]

def packedMask (p : Port) := p.2%10 ||| mask p.1

def Meta (a : Addr) (p : Port) :=
  packedMask p = label a ∧ degree p.2 + raiseBy p.1 = grade degree a

theorem connect (am : AllModels) {s : St} {i : Nat} {a : Addr} (ha : Active s i a) :
    ∃ p, Rel s i a p ∧ Meta a p := by
  obtain ⟨x,hx,e⟩ := at_name am .source ha.1
  obtain ⟨y,hy,n⟩ := named_live am .raw ha.1.1 (placed_site ha hx e)
  obtain ⟨_,m,g,_⟩ := ColumnTransport.model_cell (placed s a x)
  have maskEq := n.2.1.symm.trans m
  have degEq := n.2.2.symm.trans g
  refine ⟨(outer s a.v,y),⟨ha,⟨hy,?_,?_⟩,rfl,n.1.symm.trans (placed_name e)⟩,?_⟩
  · rw [maskEq]
    simp only [label,placed,outer,inner]
    split
    · rw [mask,Nat.zero_or]
      exact ha.2.2
    · exact Nat.and_zero _
  · intro h
    simp [outer,h]
  · dsimp only [Meta,packedMask]
    rw [maskEq,degEq]
    dsimp only [placed,label,outer,inner,grade]
    rw [e.2.2]
    split <;> simp [mask,raiseBy,Nat.or_comm]

theorem lift_port (am : AllModels) {s : St} {i : Nat} {p : Port} (hp : Present s i p) :
    ∃ a, Rel s i a p := by
  obtain ⟨w,hw,n,m,_⟩ := ColumnTransport.Rows.y_name am hp.1
  obtain ⟨hx,e,f,g⟩ := (in_coordinates s i w).mp hw
  obtain ⟨x,live,a⟩ := named_live am .source hp.1.1 hx
  let v := if splitFamily (family s) then p.1 else w.v
  have out : p.1 = outer s v := by
    unfold outer v
    split
    · rfl
    · next h => exact hp.2.2 (Bool.eq_false_iff.mpr h)
  have inn : inner s v = w.v := by
    unfold inner v
    split
    · next h => exact (g h).symm
    · rfl
  refine ⟨⟨x,w.h,v⟩,⟨live,by rw [← a.2.1]; exact e,?_⟩,hp,out,?_⟩
  · unfold v
    dsimp only
    split
    · next h =>
      have q := hp.2.1
      rw [← m,label,g h,mask,Nat.zero_or] at q
      exact q
    · exact f
  · simp only [tag,inn,← a.1]
    exact n.symm

theorem same_port {s : St} {i : Nat} {a : Addr} {p q : Port}
    (h : Rel s i a p) (k : Rel s i a q) : p = q :=
  Prod.ext (h.2.2.1.trans k.2.2.1.symm)
    (same_code h.2.1.1 k.2.1.1 (h.2.2.2.trans k.2.2.2.symm))

theorem same_addr (am : AllModels) {s : St} {i : Nat} {a u : Addr} {p : Port}
    (h : Rel s i a p) (k : Rel s i u p) : a = u := by
  have t := h.2.2.2.symm.trans k.2.2.2
  unfold tag at t
  rw [encoded_inj (short_name am h.1.1) (short_name am k.1.1)] at t
  have o := h.2.2.1.symm.trans k.2.2.1
  have v : a.v = u.v := by
    by_cases b : splitFamily (family s) = true
    · simpa only [outer,ite_eq_left b] using o
    · simpa only [inner,ite_eq_right b] using t.2.1
  exact Address.mk.injEq .. |>.mpr ⟨same_code h.1.1 k.1.1 t.2.2,t.1,v⟩

theorem metadata (am : AllModels) {s : St} {i : Nat} {a : Addr} {p : Port}
    (h : Rel s i a p) : Meta a p := by
  obtain ⟨w,hw,m⟩ := connect am h.1
  exact (same_port hw h) ▸ m

theorem at_enc (am : AllModels) {s : St} {i : Nat} {a : Addr} {p : Port}
    (h : Rel s i a p) (z : Column) : packed (enc s z) i p = old z i a := by
  have l : a.v ∈ lanes := by cases a.v <;> simp [lanes]
  have m : a ∈ addresses s i := List.mem_flatMap.mpr ⟨a.old,h.1.1.2.1,
    List.mem_flatMap.mpr ⟨a.h,List.mem_finRange _,List.mem_map.mpr ⟨a.v,l,rfl⟩⟩⟩
  have some : (parse s i p).isSome := List.find?_isSome.mpr ⟨a,m,decide_eq_true h⟩
  obtain ⟨w,e⟩ := Option.isSome_iff_exists.mp some
  have hw : Rel s i w p := by simpa using List.find?_some e
  rw [enc,packed_of,e,same_addr am hw h]

theorem at_dec {s : St} {i : Nat} {a : Addr} {p : Port}
    (h : Rel s i a p) (u : Cone) : old (dec s u) i a = packed u i p := by
  have l : p.1 ∈ lanes := by cases p.1 <;> simp [lanes]
  have m : p ∈ ports s i := List.mem_flatMap.mpr ⟨p.2,h.2.1.1.2.1,
    List.mem_map.mpr ⟨p.1,l,rfl⟩⟩
  have some : (locate s i a).isSome := List.find?_isSome.mpr ⟨p,m,decide_eq_true h⟩
  obtain ⟨w,e⟩ := Option.isSome_iff_exists.mp some
  have hw : Rel s i a w := by simpa using List.find?_some e
  rw [dec,old_of,e,same_port hw h]

theorem enc_nonzero {s : St} {i : Nat} {p : Port} {z : Column}
    (h : packed (enc s z) i p ≠ 0) : ∃ a, Rel s i a p ∧ old z i a ≠ 0 := by
  rw [enc,packed_of] at h
  cases q : parse s i p with
  | none => simp [q] at h
  | some a => exact ⟨a,by simpa using List.find?_some q,by simpa [q] using h⟩

theorem dec_nonzero {s : St} {i : Nat} {a : Addr} {u : Cone}
    (h : old (dec s u) i a ≠ 0) : ∃ p, Rel s i a p ∧ packed u i p ≠ 0 := by
  rw [dec,old_of] at h
  cases q : locate s i a with
  | none => simp [q] at h
  | some p => exact ⟨p,by simpa using List.find?_some q,by simpa [q] using h⟩

#print axioms connect
#print axioms lift_port
#print axioms metadata
#print axioms at_enc
#print axioms at_dec
end ColumnEncoding
