# Signed transport and the one-column retraction

## Result

The sign in Sections 3 and 6 agrees with the ordered deletion rules, the two vertical cones and the integer matrices of the checked states. The proof covers every state parameter, every accumulated shift in `ColumnBranches.Block` and both reflection choices. At the chain level the translation parameter can be any integer.

The following applications import `ColumnCellular` and use the certificates exported by `ColumnConclusion`. In this review the proofs were checked in [Application.lean](Application.lean).

```lean
open ThreeColumnData (evidence all_models)
open ColumnSpace

theorem checked (a : ColumnBranches.Block) :
    Retr (blocks (ColumnHandoff.step a)) (T (block a)) :=
  ColumnSpace.next evidence all_models a

theorem checked_cellular (a : ColumnBranches.Block) (r : Int) :
    Good (Cellular.translate r (blocks (ColumnHandoff.step a))) ∧
    Good (Cellular.front (Cellular.translate r (block a))) ∧
    Retr (Cellular.translate r (blocks (ColumnHandoff.step a)))
      (Cellular.front (Cellular.translate r (block a))) :=
  Cellular.next evidence all_models a r
```

For a small complex $X$ and a full column $Y$, `Retr X Y` gives additive maps $F:X\to Y$, $G:Y\to X$ and $K:Y\to Y$. The same maps work at all masks $U<8$. On valid homogeneous chains $F,G$ have degree zero and commute with the differential, $K$ has degree one, and

$$
GF=1_X,\qquad FG+dK+Kd=1_Y .
$$

`Good` includes closure under addition and negation, monotonicity in the mask, additivity of the differential, degree lowering and $d^2=0$ on valid chains. The translation convention shifts degrees and leaves the old differential unchanged.

## The sign and the mask

Write $h=|H|$ for a horizontal mask $H\subseteq\{1,2,4\}$. Let $\rho$ swap bits 1 and 4, let $b\in\{0,1\}$ select reflection and take $q,t\in\mathbb Z$. Put

$$
\mu_{t,b}(H)=(-1)^{th+b\binom h2}.
$$

For a bit $l$ at zero-based index $j$ in increasing order, the reflected index $j'$ is $j$ for $b=0$ and $h-1-j$ for $b=1$. `ColumnTransport.deletion` proves membership at that index, equality of the two resulting masks and

$$
\mu_{t,b}(H\setminus\{l\})(-1)^{q+j}
   =\mu_{t,b}(H)(-1)^{q+t+j'} .
$$

The proof derives the parity from the decrease in $\binom h2$. Finite kernel checks handle the eight masks and their bit orders. The integer degrees and shifts are unbounded.

The old label $S$ restricts the horizontal choice by $S\cap H=\varnothing$. A vertical lane has mask $V\in\{0,3,6\}$ with $H\cap V=\varnothing$. The new label is $H\cup V$. `sublevel` and `at_level` transport these restrictions and the grading to the reflected mask $\rho^b U$. Reflection exchanges lanes 3 and 6, keeps the vertical first and preserves the coefficient $+1$ of its base face. The cone negates both the old differential and horizontal deletion. `block_comp` and `block_label` agree with `ColumnBranches.extend` and `ColumnStart.mask`.

`basis` and `chain` compare signed lists up to permutation before cancellation. They allow arbitrary finite integral terms in the old differential, repeated occurrences and arbitrary finite input chains. `coefficients` compares their evaluations against every integer weight. The separate comparison of orientations in `cellular` and `to_cellular` requires the old terms to lower the degree by one.

## From named cells to integer matrices

| Modules | What is checked |
| --- | --- |
| `ColumnTransport` | `horizontal_model`, `vertical_model` and `model_cell` recover the actual `ColumnModels` generators, names, labels, degrees and signed faces, including the predecessor flag. `state_model` and `state_transport` cover both forms of the stored raw object. |
| `ColumnTransportVectors` | `Vectors.commuting` uses `ColumnActions.boundary s .X` plus the signed deletion sum. It applies to arbitrary padded integer arrays. `Vectors.compatible` adds inverse, support and degree statements. `Vectors.block` specializes to the accumulated shift $d$ and to $d-1$. |
| `ColumnTransportRows` and `ColumnTransportTables` | `Rows.matrix_object` recovers the numeric differential from the named signed faces. `Tables.recompute` independently rebuilds the translated and reflected raw differential at the original numeric indices. `entry_move`, `commuting` and `cone_commuting` compare entries, padded `Y` vectors and external cones. `target_basis`, `unique_target` and `target_entry` check the interpretation of the target indices. |
| `ColumnRaw`, `ColumnRawNames`, `ColumnRawLink` and `ColumnRawTypes` | `ColumnEncoding.Rel` matches each active old code, horizontal mask and lane at a position with a unique live raw code and external lane. `connect`, `lift_port`, `same_addr`, `same_port` and `metadata` justify the executable searches used by `enc` and `dec`. |
| `ColumnRawColumn`, `ColumnRawMatrix`, `ColumnRawSpike` and `ColumnEncoding` | `y_entry` and `matching` compare the actual table with the old differential, horizontal deletions and vertical incidence. `spike_chain` checks any integer at one address. `expansion` and `by_units` lift this to arbitrary supported arrays using the table bounds. `enc_chain` and `dec_chain` give both directions of the chain isomorphism. |

For $A_k,B_k$ and positive $C_k$, the stored `Y` contains the horizontal column. `Raw` uses `ColumnActions.Allowed` and `rawD` uses the existing cone boundary on `Y`. For $J_7,J_3,D,E,G,C_0$ the vertical coordinates already belong to `Y`. The two external side components must vanish and `rawD` acts on the base alone. The two encoding maps are additive and preserve zero on the ambient arrays. Their inverse and chain laws require the relevant support condition, with no cycle or purity hypothesis. The degree claims additionally require purity.

The named `ColumnModels.Cell` has a natural degree, so comparisons with literal translated sites use natural translations. The rebuilt signed entries, vector transport and shifted chain complexes use integer translations. The direct replay of `Y` in `ColumnTransportTables` is an additional check. The one-step theorem uses the encoding isomorphism and the `X` transport.

## The section and the cellular grading

`ColumnLocal` packages `ColumnMaps.direct` and `ColumnMaps.extended`. `ColumnOutput` uses `ColumnEnumerate` and `ColumnHandoff` to preserve the individual output occurrences, at local mask $\rho^b U$ and local degree $q-d$. `ColumnRawSpace` connects the homogeneous `T (block a)` arrays with the full table coordinates. `ColumnNext` composes these maps. Its `ColumnSpace.Step.laws` proves all retraction equations for the explicit `forward`, `backward` and `homotopy`.

With the horizontal cone coordinates first, `ColumnSpace.Cellular.frontD` gives the old differential sign $(-1)^h$ and the horizontal deletion sign $(-1)^j$, inside the same vertical cone. `front_column` compares this formula with the actual shifted `X` action on arbitrary arrays. `front_chain` and `back_chain` compare the two homogeneous complexes. `transfer` conjugates the two chain maps and the homotopy.

For an old code of local degree $p$, an accumulated shift $d$ and an additional uniform translation $r$, `ColumnSpace.Cellular.section_entry` reads the coefficient of the actual section at the reflected mask and lane. Relative to the decoded local coefficient its factor is

$$
(-1)^{(p+d+r)h}\mu_{d+r,b}(H)
   =(-1)^{(p+d)h}\mu_{d,b}(H).
$$

The first factor moves the horizontal coordinates past the translated old cell. For $r=-1$ the deletion transport therefore uses $d-1$. The retraction at this degree is `ColumnSpace.Cellular.cells`. The coefficient lemma was in `ColumnCellular` in the review snapshot. Its proof is included in [Application.lean](Application.lean) here, independent of the retraction proof.

## Validation and scope

Lean 4.37.1 recompiled the 17 modules above, including `ColumnCellular`, and the two applications with `-j1 -DElab.async=false -DwarningAsError=true`. The verification used the existing compiled dependencies and the existing generated certificates. It did not regenerate the old matrix proofs. All reported `#print axioms` outputs contain only `propext`, `Classical.choice` and `Quot.sound`. The new modules use no mathlib, proof placeholders, custom axioms or native decision procedures.

This is a one-column statement for labelled integral chains. Iteration, comparison with geometric matching complexes and terminal homology require separate arguments. The cellular convention here specifies a boundary formula on arrays. No CW realization, attaching map, Hurewicz argument or homotopy equivalence of spaces is asserted by these modules.
