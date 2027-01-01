# Independent review of the ordinary state homology in Proposition 4.1

## Verdict

The integral homology assertion holds for every unshifted state in the proposition. I found no counterexample or missing integrality argument. The Lean statement `ThreeColumnData.terminal_homology` gives an additive bijection from cycles modulo boundaries to integer coordinates in each degree for every state in `ThreeRanks.St`. It establishes freeness, including the absence of torsion. Its scope and the few identifications made outside this statement are described below.

This review compares the manuscript definitions with the source of the Lean statements and proofs. It includes a separate calculation over the integers. It does not report a fresh kernel replay.

## Direct calculation from the manuscript

Write $p=\lfloor(2k+1)/3\rfloor$, $r=k\bmod 3$, $l=\mathbf 1_{r=1}$ and $b_k=1+\lfloor(2k+2)/3\rfloor$. The grading here is matching size. All homology groups absent from the table vanish.

| State | Degree zero | Degree one |
|---|---|---|
| $A_k,B_k$ | $0$ | $\mathbb Z^{b_k}$ |
| $C_k,D$ | $0$ | $0$ |
| $E,J_S$ | $\mathbb Z$ | $0$ |
| $G$ | $0$ | $\mathbb Z$ |

For $A_k$ and $B_k$, replace each $\beta_i$ with $i\ge1$ in the degree-one basis by $d r_i=\alpha_i-\beta_i+\gamma_i$. In $B_k$ replace $L_6$ and $R_3$ by the other two relations as well. Each pivot has coefficient $-1$ and occurs in just one relation. These are integral basis changes. In particular $d_2$ is injective and its image is a direct summand.

In the remaining degree-one coordinates use the fillings
$$
a_i=\mu-\sum_{j=i+1}^p\alpha_j\quad(A_k),\qquad
a_i=\sum_{j=l}^i\alpha_j\quad(B_k).
$$
In $A_k$ these run from $0$ to $p$, and the inverse change uses $\mu=a_p$ and $\alpha_i=a_i-a_{i-1}$. In $B_k$ use indices $l$ through $p$, with $\alpha_l=a_l$ and subsequent differences as before. They map bijectively to the vertex basis. For $B_k$ with $l=1$ set $a_0=v_0=0$ as a convention. Neither is an extra basis element.

The leftover coordinates are $g_i$ for $0\le i\le p$ and, only for $r=2$, $\beta_0$. Here $g_i=\gamma_{i+1}$ except for $g_p=\nu$ in $A_k$. Subtract the corresponding $a_i$ from each $g_i$ and $a_0$ from $\beta_0$ when present. This last triangular basis change gives cycles. Together the boundaries, these cycles and the fillings form an integral basis of degree one. Thus the cycles give a basis modulo boundaries of size $p+1+\mathbf 1_{r=2}=b_k$.

This handles $A_0$ and $B_0$ with no interior relation and one surviving class each. The two end relations of $B_0$ retain distinct pivots even though their vertices coincide. In $B_1$ the exceptional $\gamma_1$ is a genuine cycle of mask $5$ and supplies $w_0$. For $r=2$ omitting $\beta_0-a_0$ would lose one independent class.

For $C_k$ with $k\ge1$, the differences along the path and any one chosen vertex form an integral basis of the vertex group. Summing differences along the unique path from the chosen vertex recovers every vertex. The square boundary matrix is therefore unimodular. The differential of $C_0$ is separately a unit. For $D$, the relation $e_4-e_3$ and the lift $e_3$ give a degree-one basis. For $G$, use $e_1-e_6$, $e_1-e_2$, $e_2$ as boundary, surviving cycle and lift. For $E$, the difference $x_6-x_5$ together with $x_5$ is a vertex basis. Every $J_S$ has one degree-zero generator.

## From the encoded vectors to the manuscript

1. **Coordinates and signs.** In `ColumnActions`, `Vec` has arbitrary integer entries indexed by position and code. The predicate `Whole` in `ColumnHomology` is `Level s 0 7`. It forces zero outside the finitely many live input cells. All such cells have masks below eight and codes below 50000 by the typing conditions, so no legitimate coordinate is omitted by the mask or the finite sum. The matrix acts on columns, with the source at position $j$ and target at $i$. Its coefficient is the signed sum of the corresponding arrows. The degree digit defines `Pure`, and `ColumnMaps.acts` gives the shift $-1$ for the differential.

2. **Identification of the input.** `ThreeColumnData.all_models` and `ColumnModels.distinct` identify cells and signed faces by object, position and name. Only role `X` has both source object zero and degree change $-1$. The input definitions in `ColumnModels.start` reproduce the manuscript. In particular $g$ at position $j$ denotes $\gamma_{j+1}$, so the previous-position term in the relation at $i$ is exactly $+\gamma_i$. The final padding position in each infinite family has no input cell. For positive path length the color at zero-based position $j$ is $2^{(r+j+1)\bmod 3}$. The chosen vertex is at position one for $r=0$ and position zero otherwise. The former case has $k\ge3$. The separate case `Czero` covers $C_0$.

3. **Why mask zero works.** The full input $X(7)$ becomes the empty-mask subcomplex $Y(0)$ of the next column. No new edge has been selected there. For the single cases $Y$ already includes verticals, each of which has nonempty mask. `ColumnBlank.blank_matches` checks the cell correspondence, its inverse on live addresses and the signed rows after filtering to empty-mask sources. The proof uses the bounded pattern index and its reduction lemmas for arbitrary admissible lengths. `ColumnForget` proves the inverse identities and chain equations on the two supported spaces. One must distinguish $Y(0)$ from $X(0)$, which generally loses input cells.

4. **The reduced empty mask.** In `ColumnTerminal`, `liveZ` determines the exact support in $Z(0)$. For both $A_k$ and $B_k$ the inclusive position intervals for $r=0,1,2$ are $[1,p+1]$, $[0,p]$, $[0,p+1]$, respectively. Each contains $b_k$ entries of degree one. In particular at $k=0$ the only address is one, even though the input vertex is at zero. For $J_7,J_3,E,G$ there is one coordinate of degree $0,0,0,1$, respectively. For $D,C_k$ the window is empty. The dummy code for an empty window can never be live. Since the differential preserves the sublevel and lowers degree, it is zero there. The read and write maps are additive and mutually inverse on the indicated spaces.

## Quotient and integral coefficients

Write $P,L,H$ for `projectH`, `liftH`, `deformH`. Transport of the verified retraction through the preceding identifications gives
$$
PL=1,\qquad dL=0,\qquad Pd=0,\qquad LP+dH+Hd=1.
$$
The input differential squares to zero on supported vectors by `input_complex`. For degree-$q$ cycles $x,y$, equality $Px=Py$ gives $x-y=d(Hx-Hy)$. The witness is supported on the full input and is homogeneous of degree $q+1$. Conversely every such difference projects to zero. This is the substance of `same_iff`. In particular `cls_iff` ensures that using Lean's `Quot` does not enlarge the intended equivalence relation.

The quotient addition in `FreeHomology` is required to send representatives $x,y$ to the class of $x+y$. This specifies the operation on every pair of classes. The map to `Fin r → Int` preserves this addition and is bijective. Consequently the abelian group laws follow by transport, the zero class maps to zero, and the map respects all integer multiples. This suffices for an integral group isomorphism. The formal statement uses a custom quotient and additive bijection without a bundled mathlib group isomorphism.

For $q\ne\mathrm{deg}(s)$ the projection vanishes by homogeneity and the quotient is a singleton. At the assigned degree of an acyclic state the target is also a singleton since it consists of functions on the empty type. Thus the arbitrary degree assignments to $D$ and $C_k$ do not introduce a class. The argument covers all integer $q$, including negative degrees.

## Claim boundary and reproducibility

The theorem specializes `ThreeRanks.raw .ranks 0 q s` at **zero additional columns**. It covers the unreflected inputs enumerated in `St`, including $J_7$ and $J_3$. The assertion for arbitrary $J_S$ follows directly from its definition. Reflection merely permutes labels on the underlying state and translation reindexes degrees. The explicit cycles above are a manuscript basis. No identification of these particular basis vectors with the particular columns of `liftH` is needed or asserted.

The homology theorem alone does not compute all input sublevel homologies or justify discarding acyclic labelled summands before the last column. It supplies the terminal data used with the separate transition arguments in the rank series and the full-mask vanishings used in the width check. The matching-complex interpretation, iteration, realization and desuspension require their own arguments.

Run `python3 check_terminal_bases.py` for an independent finite check of the manuscript matrices. The script verifies the cycle and lift equations and absolute determinant one for 62 cases of $A_k,B_k$ and 466 cases of $C_k$ through $k=30$, including every permitted path anchor. All passed. This calculation checks the unlabelled formulas only. The integral basis argument above applies for arbitrary $k$.
