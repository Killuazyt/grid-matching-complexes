import ColumnRaw
import ColumnTransportRows

/-!
Dictionary lookup at an actual site. A single column of an X or Y
matrix is recovered by evaluating the corresponding named boundary,
even if several incidences have the same target.
-/
namespace ColumnEncoding
open ColumnModels (Cell Site Object index family residue atPos symbol model rowType input AllModels)
open ColumnTransport (Address Slot encoded evaluate readFace)
open ColumnTransport.Rows (op test matrix_object)
open ColumnActions (Live)
open ColumnMaps (degree)
open ThreeColumnData (Evidence positions period tables)
open ThreeRanks (St)

def site (s : St) (i : Nat) (o : Object) := model (family s) (residue s) (atPos s i) o

def Named (s : St) (c : Nat) (x : Cell) :=
  x.name = symbol (family s) c ∧ x.mask = c%10 ∧ (x.degree : Int) = degree c

theorem inj_index {a b : Object} (h : index a = index b) : a = b := by
  cases a <;> cases b <;> first | rfl | contradiction

theorem at_name (am : AllModels) {s : St} (o : Object) {i c : Nat}
    (h : Live s (index o) i c) : ∃ x ∈ site s i o, Named s c x := by
  have p := (am s i i h.1 h.1).1
  rw [show rowType i i = .same by simp [rowType]] at p
  have m : (index o,symbol (family s) c,c/10%10,c%10) ∈
      ColumnModels.names (family s) (residue s) (atPos s i) :=
    p.mem_iff.mp (List.mem_map.mpr ⟨c,h.2.1,by rw [h.2.2]⟩)
  obtain ⟨u,_,hu⟩ := List.mem_flatMap.mp m
  obtain ⟨x,hx,e⟩ := List.mem_map.mp hu
  simp only [Prod.mk.injEq] at e
  have a : u = o := inj_index e.1
  subst u
  exact ⟨x,hx,e.2.1,e.2.2.2,congrArg Int.ofNat e.2.2.1⟩

theorem named_live (am : AllModels) {s : St} (o : Object) {i : Nat}
    (hi : i < positions s) {x : Cell} (hx : x ∈ site s i o) :
    ∃ c, Live s (index o) i c ∧ Named s c x := by
  have p := (am s i i hi hi).1
  rw [show rowType i i = .same by simp [rowType]] at p
  have ho : o ∈ ColumnModels.objects := by cases o <;> simp [ColumnModels.objects]
  have m : (index o,x.name,x.degree,x.mask) ∈
      ColumnModels.names (family s) (residue s) (atPos s i) :=
    List.mem_flatMap.mpr ⟨o,ho,List.mem_map.mpr ⟨x,hx,rfl⟩⟩
  obtain ⟨c,hc,e⟩ := List.mem_map.mp (p.mem_iff.mpr m)
  simp only [Prod.mk.injEq] at e
  exact ⟨c,⟨hi,hc,e.1⟩,e.2.1.symm,e.2.2.2.symm,congrArg Int.ofNat e.2.2.1.symm⟩

theorem same_code {s : St} {o i c k : Nat} (hc : Live s o i c) (hk : Live s o i k) :
    symbol (family s) c = symbol (family s) k → c = k :=
  (ColumnModels.distinct s i).2 _ hc.2.1 _ hk.2.1 (hc.2.2.trans hk.2.2.symm)

private theorem sub {α β : Type} {a : α} {l : List α} (h : a ∈ l) (f : α → List β) :
    (f a).Sublist (l.flatMap f) := by
  induction l with
  | nil => contradiction
  | cons x l ih =>
    rw [List.flatMap_cons]
    rcases List.mem_cons.mp h with rfl|h
    · exact List.sublist_append_left _ _
    · exact (ih h).trans (List.sublist_append_right _ _)

theorem no_repeats (ev : Evidence) (am : AllModels) {s : St} {i : Nat}
    (hi : i < positions s) (o : Object) : ((site s i o).map Cell.name).Nodup := by
  let key := fun a : ColumnModels.Basis => (a.1,a.2.1)
  have p := (am s i i hi hi).1.map key
  rw [show rowType i i = .same by simp [rowType]] at p
  have nd : ((ColumnModels.labels (family s) (ConeCodes.layer s i i)).map key).Nodup := by
    rw [ColumnModels.labels,List.map_map,List.Nodup,List.pairwise_map]
    refine List.Pairwise.imp_of_mem ?_
      (ColumnTables.allowed (ThreeColumnData.specialize ev s) rfl hi hi).2.1
    intro a b ha hb lt e
    have eq := (ColumnModels.distinct s i).2 _ ha _ hb (congrArg Prod.fst e) (congrArg Prod.snd e)
    exact (Nat.ne_of_lt lt) (congrArg (· / 100) eq)
  have hm : o ∈ ColumnModels.objects := by cases o <;> simp [ColumnModels.objects]
  let f := fun k => (site s i k).map fun x => (index k,x.name,x.degree,x.mask)
  have q := (p.nodup nd).sublist ((sub hm f).map key)
  unfold f at q
  rw [List.map_map,List.Nodup,List.pairwise_map] at q
  rw [List.Nodup,List.pairwise_map]
  exact q.imp fun h e => h (Prod.ext rfl e)

private theorem pick (p : ColumnModels.Position) (r : Nat) (l : Site)
    (hl : (l.map Cell.name).Nodup) {x : Cell} (hx : x ∈ l) :
    ColumnTransport.Rows.value p r x.name l = evaluate (test p r) (x.bd.map readFace) := by
  unfold ColumnTransport.Rows.value
  induction l with
  | nil => contradiction
  | cons y l ih =>
    rw [List.map_cons,List.nodup_cons] at hl
    rw [List.map_cons,List.sum_cons]
    rcases List.mem_cons.mp hx with rfl|hx
    · have zero (m : Site) (hm : x.name ∉ m.map Cell.name) :
          (m.map (ColumnTransport.Rows.cellValue p r x.name)).sum = 0 := by
        induction m with
        | nil => rfl
        | cons a m h =>
          simp only [List.map_cons,List.mem_cons,not_or] at hm
          rw [List.map_cons,List.sum_cons,h hm.2,ColumnTransport.Rows.cellValue,
            ite_eq_right (Ne.symm hm.1),Int.zero_add]
      rw [zero l hl.1,ColumnTransport.Rows.cellValue,ite_eq_left rfl,Int.add_zero]
    · have n : y.name ≠ x.name := by
        intro e
        exact hl.1 (List.mem_map.mpr ⟨x,hx,e.symm⟩)
      rw [ColumnTransport.Rows.cellValue,ite_eq_right n,Int.zero_add,ih hl.2 hx]

abbrev mat (s : St) (o : Object) :=
  ColumnTables.matrix (tables s) (period s) (positions s) (op o)

theorem matrix_cell (ev : Evidence) (am : AllModels) {s : St} (o : Object)
    {i j r c : Nat} (hr : Live s (index o) i r) (hc : Live s (index o) j c)
    {x : Cell} (hx : x ∈ site s j o) (name : x.name = symbol (family s) c) :
    mat s o i j r c =
      evaluate (test (rowType i j) (symbol (family s) r)) (x.bd.map readFace) := by
  rw [mat,matrix_object o ev am hr hc,← name]
  exact pick _ _ _ (no_repeats ev am hc.1 o) hx

theorem short_name (am : AllModels) {s : St} {i x : Nat} (h : Live s 0 i x) :
    symbol (family s) x < 100 := by
  obtain ⟨c,hc,e⟩ := at_name am .source h
  rw [← e.1]
  exact (ColumnTransport.Rows.short_input (family s) (residue s) (atPos s i) c hc).1

theorem encoded_inj {a u : Address Slot} (ha : a.old.1 < 100) (hu : u.old.1 < 100) :
    encoded a = encoded u ↔ a.h = u.h ∧ a.v = u.v ∧ a.old.1 = u.old.1 := by
  rw [ColumnTransport.Rows.numbered,ColumnTransport.Rows.numbered]
  constructor
  · intro h
    have k : a.h = u.h := Fin.ext (by omega)
    have v : ConeCodes.mask a.v = ConeCodes.mask u.v := by omega
    have inj : ∀ d e : ConeCodes.Lane, ConeCodes.mask d = ConeCodes.mask e → d = e := by
      intro d e; cases d <;> cases e <;> decide
    exact ⟨k,inj _ _ v,by omega⟩
  · rintro ⟨p,q,w⟩
    rw [p,q,w]

#print axioms matrix_cell
end ColumnEncoding
