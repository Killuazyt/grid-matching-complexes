# Independent review of the column windows and the start at four

**Verdict.** I found no discrepancy between the five new modules and the local algebra required in Sections 3–6. For each input and each complete single-step reduced output, any generator two degrees above the lower endpoint has a label at which every bottom chain admits an integral filling. The fourth-column calculation also works in the original dimensions. The formal statements leave a specific interface to the written proof. One must identify the coordinates of a reduced output with the separate inputs for the next step and transport the column operation through translations and row reflections. I checked this interface mathematically and by an independent finite computation.

This is a source review of `ColumnWindow`, `ColumnFill`, `ColumnBranches`, `ColumnStart`, `ColumnComplete` and their relevant dependencies. I did not run a second Lean elaboration. The [companion program](review.py) is an independent integer calculation using the published numerical tables as data. Its finite tests do not certify arbitrary indices.

## 1. The two sides of a transition

In Section 4 write $s_k=\lfloor(2k+2)/3\rfloor$ and $c_k=\lfloor2k/3\rfloor$. In Lean, `J` and `U` denote $J_7$ and $J_3$, respectively. A bar swaps bits 1 and 4. All intervals below are inclusive bounds in matching-size degrees before the common translation. The left side always uses the differential `X` on object 0. The right side uses the indicated differential on the **entire reduced output**, including copies.

| Input | Input interval | Output operator | Output interval | Inputs for the next column |
|---|---|---|---|---|
| $J_7$ | $[0,1]$ | Z | $[0,1]$ | $A_0$ |
| $A_k$ | $[0,2]$ | B | $[1,3]$ | $A_{k+1}[1]$ and $s_k$ copies of $(J_3\oplus J_6)[2]$ |
| $J_3$ | $[0,1]$ | Z | $[0,2]$ | $D$ and $J_6[1]$ |
| $D$ | $[0,2]$ | Z | $[2,3]$ | $E[2]$ |
| $E$ | $[0,1]$ | Z | $[0,2]$ | $G$ and $J_3[1]$ |
| $G$ | $[0,2]$ | Z | $[1,3]$ | $B_0[1]$ and $C_0[2]$ |
| $B_k$ | $[0,2]$ | B | $[1,3]$ | $B_{k+1}[1]$ and $s_k$ copies of $(C_0\oplus\overline C_0)[2]$ |
| $C_0$ | $[0,1]$ | Z | $[1,2]$ | $C_1[1]$ |
| $C_k$, $k>0$ | $[0,1]$ | B | $[1,2]$ | $C_{k+1}[1]$ and $c_k$ copies of $J_7[2]$ |

The distinction between Z and B matters. For the six single cases the raw object Y already contains both vertical cones, and Z is the final small complex. For $A_k,B_k$ and the positive-index paths, Y is horizontal, Z is its horizontal reduction, W is the cone extension of Z and B is the final object 4. Here the letter B for an operator is independent of the family name $B_k$. The raw target in Section 6 can be much wider.

`ColumnMaps.Direct` uses the section J, projection Q and homotopy K. In the split cases the section first uses M from B to W, unpacks the cone coordinates, then lifts J. The projection lifts Q, packs the cone coordinates, then uses I. The boundary on a triple is $(dy+l+r,-dl,-dr)$ and the homotopy is $(Ky,-Kl,-Kr)$. These signs agree with the vertical-first orientation. With section $F$ and projection $P$, the identities include $PF=1$ and $FP+dK+Kd=1$ on the declared supports. In particular the small-to-raw map has the direction required for realization.

## 2. What the window test proves

A coordinate is a position and a cell code $10000o+100t+10q+m$. The object $o$, type $t$, local degree $q$ and mask $m$ have distinct roles. `Live` demands membership in the diagonal cell list at a genuine position of the indicated object. `Level` requires every nonzero coordinate to be live with mask contained in the requested mask. `Pure` checks the degree of every nonzero coordinate as an integer. Together these conditions exclude nonzero entries at unused positions and in other objects.

For a window with bottom $a$, `basis` bounds all live degrees and forces every cell of degree $a+2$ to have mask 7. `covered` transfers the tests on all 375 pattern indices of each of 15 books to every actual pair of positions, using the diagonal **at the row position**. Off-diagonal layers have no cells, although their arrows can be nonempty. The signed row condition therefore tests the off-diagonal contributions too.

In a wide window, for each bottom row the selected columns have one positive incidence at the same position and no incidence from other positions. The selected cell is live and has degree $a+1$. In the $A$ model the choices are $\gamma_{i+1}$ for $i<p$ and $\nu$ at $p$. In $B$ use $\gamma_{i+1}$ for each actual vertex, skipping the exceptional zero-boundary $\gamma_1$ of mask 5. For $D$ the choice is $e_3$, and for $G$ it is $e_1$. The same rules cover the translated principal outputs. The surplus generators never add another bottom row in a wide window.

`fill` copies the bottom coefficient to the selected coordinates. The default code 0 used by the lookup does not supply a missing pivot. The diagonal test identifies the lookup with the actual row wherever the identity must hold. `filtered` proves the contribution from position $j$ to bottom row $(i,r)$ is $\mathbf 1_{i=j}v_{j,r}$. Support and grading dispose of every other row. Thus `onto` gives $d\,\mathrm{fill}(v)=v$ for every full-mask bottom chain in a wide window, without a cycle hypothesis.

`Narrow` asks for this filling only at labels of cells of degree $a+2$. That clause is intentionally vacuous in a two-degree interval, and also for $A_0$ as input, which lacks a degree-two generator. The interval bounds remain substantive. Even for $A_0$, the separate wide-window right-inverse argument works. Requiring the bottom homology to vanish at **all** masks would be false. For instance $D(0)$ contains the point and no edge.

`ColumnComplete` applies the established `evidence` to close `full_windows` and `start_filling`, along with the retractions, grading, input square-zero law and terminal homology. The named-model comparison `all_models` separately uses `inspected`. A proof about the table entries alone would not identify their geometric meaning. There is no new assumption about topological realization in the window proof.

## 3. Passing to the next input

`ColumnModels.Agrees` compares the lists of named cells and signed faces up to permutation, including the predecessor offset. `ColumnModels.distinct` rules out two coordinates of the same object with the same name at one position. The signed incidence data in `outputA`, `outputB`, `outputC` and `special_outputs` give the next principal state and the extra generators. The counts follow from `counted_AB` and `counted_C`. The following reindexing explains how to use them.

* Retain the position and name of each principal cell, decoding with the old output dictionary and encoding with the new input dictionary. Remove the local translation when returning to the next X and add it to the accumulated shift. The sizes and padding lemmas account for any new empty final position. For example, the $J_7$ output vertex has code 20300 and becomes code 700 in $A_0$. Copying the numerical code directly would fail.
* Write $r=k\bmod 3$ and $a=\mathbf 1_{r=0}$. For $j=a,\ldots,a+s_k-1$, the two $A$ surplus points occur at $j$. The $B$ pair of mask 3 occurs at $j$ and its mask-6 partner at $j+1$. In each pair the upper generator maps to the lower by $+1$. Move each separate point or pair to position 0 in its own input. Pairing both $B$ copies at the same address would give an incorrect identification.
* For a positive path, the new word starts at $4,1,2$ in residues $1,2,0$ of the **new** length. Retain the first vertex of colour other than 2 for the vertical filling. Each other such vertex supplies a separate $J_7[2]$. This gives $k-\lceil k/3\rceil=c_k$. For $C_0$, use the single case directly. The other special extras are precisely one point for each of $J_3,E$ and one pair for $G$.

These assignments give a signed-boundary-preserving bijection, with each repeated copy in its own summand. `ColumnBranches.ends` specifies the resulting block list separately. The five modules do not supply a Lean map intertwining all of those output vectors with the direct sum of the next input vectors. In particular, the existing W-to-cone reindexing is internal to **one** step. This is the main remaining interface between the local certificates and an iterated chain theorem.

For a block with accumulated size shift $d$ and reflection bit $b$, the cell dimension is $q+d-1$ and the mask is $\rho^b(m)$, where $\rho$ interchanges 1 and 4. The stored X coefficients use the transported basis. A new column brings an additional orientation issue. On a horizontal choice $H$ of size $h$, transport through $T$ multiplies by

$$
(-1)^{rh+b\binom h2}.
$$

Translation changes the deletion sign by $(-1)^r$. Reflection reverses the ordered bits of $H$, with $\binom h2$ inversions. The same multiplier applies to a vertical copy with the vertical kept first. Use $r=d$ when comparing size-graded chains and $r=d-1$ when appending to the translated cellular model. This is the argument of Section 3. The XOR in `extend` records the composite reflection and `ColumnStart.mask` relabels cells. `full` checks that mask 7 is fixed. These facts alone do not prove the signed transport through $T$.

## 4. Branch counts, grading and the fourth column

`local_eq`, `all_steps` and `tally` evaluate weighted occurrence lists for either unlabelled terminal ranks or returns to $J_7$. Terminal ranks for $A_k,B_k$ are $s_k+1$ in local degree 1, and $G$ has rank 1 in degree 1. The points and $E$ have rank 1 in degree 0, while $D$ and all $C_k$ are acyclic. The return weight instead counts just terminal $J_7$ occurrences. The function `value` ignores the reflection bit by definition. Thus a change of all reflection bits would evade the rank test. The two occurrences in a pair are counted separately, and subtraction of the accumulated shift is in the integers. For the grid, $j=q-n$ in size degree $q$. The earlier `ThreeRanks` results give the coefficient equations $(Q-tR)F=P$ and $(Q-tR)D_{\rm ret}=Q$, with support and uniqueness. The five new files do not derive the finite binomial formula of Section 5 or identify the recurrence directly with simplicial homology at every length.

Starting from $J_7$, the successive sums are $A_0$, $A_1[1]$, then $A_2[2]\oplus(J_3\oplus J_6)[3]$. Since $s_2=2$, the principal branch produces two pairs of points at step four. The previous two points give $D,\overline D$ and one further pair. Thus `at_four` has nine occurrences, including repeated copies.

| Summand | Cells in dimension 2 | Dimension 3 | Dimension 4 | Full rank in dimension 3 |
|---|---:|---:|---:|---:|
| $A_3[3]$ | 3 | 8 | 2 | 3 |
| $(J_3\oplus J_6)^{\oplus3}[4]$ | 0 | 6 | 0 | 6 |
| $(D\oplus\overline D)[3]$ | 2 | 4 | 2 | 0 |
| Total | 5 | 18 | 4 | 9 |

`initial` counts these 27 model generators after conversion to cell dimensions. All degree-four cells have mask 7. `Start` is an occurrence-wise statement about arbitrary full two-chains. The six shift-four points have no dimension-two coordinate, since their local degree would be $-1$. The other three blocks contribute five genuine bottom coordinates, filled by the input X operators. A finite direct sum of these fillings suffices, including repetitions. `degree_three` is a weight at matching size **4**. Its interpretation as a rank uses the separate integral terminal homology result and additivity. `ready` gives shifts at least 3 for all occurrences after four columns, hence cellular bottom dimension at least 2. It asserts no global upper width bound.

Two checks show why Section 6 must work one input at a time.

* At ten columns the sum contains $A_9[9]$ and $C_3[10]$. The path word 241 has an edge of mask 5 in cell dimension 10. In $A_9(5)$ the vertex $v_0$ survives, since the allowed $\beta_i$ start at 1. It gives nonzero $H_8$ at precisely that top label. Thus the top-label vanishing condition fails for the whole sum even while its width is two.
* At twelve columns $A_{11}[11]$ has a cell in dimension 10 and $A_1[12]$ has one in dimension 13. The latter branch comes from the length-ten return to $J_7[11]$. The entire sum now exceeds width two.

## 5. Independent finite tests

Run `python3 -B review.py ThreeColumnData.lean` with Python 3.9 or later, supplying the actual file locations as needed. The program reads the numerical layers, their dispatch trees and the type-name legends. It builds the Section 3 operation and the Section 4 coordinate assignments independently of the Lean proof scripts.

1. I checked 125 inputs, covering $A_k,B_k,C_k$ for $0\le k\le39$ and the five other states. The tests compare the reduced output with all next X coordinates, their labels, degrees and signed differentials. They also reconstruct the integral retraction, including cones, and check the selected fillings. Each of the 15 table families was tested with both shift parities and both orientations on representative inputs.
2. For lengths 1 through 5, direct enumeration by Manhattan adjacency gave 3, 22, 131, 823 and 5,096 matchings including the empty one. The small models have 3, 8, 11, 27 and 58 generators. I compared the oriented face deletions and composed the integral sections, projections and homotopies on all generators. The identities and mask containment passed. Omitting the translation factor breaks the section chain identity at step 3. Omitting the reflection factor breaks it at step 5.
3. At four columns the genuine face counts by size are $1,17,102,267,302,123,11$. I also checked the quotient by the first vertical vertex and the empty face, a unit pair of mask 0. Eliminating integral unit pivots on the genuine augmented chains and on the model yields the same homology at each mask. No nonunit residue remained.

| Mask | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Rank in dimension 2 | 5 | 4 | 5 | 0 | 4 | 1 | 0 | 0 |
| Rank in dimension 3 | 0 | 0 | 0 | 3 | 0 | 0 | 3 | 9 |

All other reduced groups vanish at this length. Using terminal ranks computed by integral elimination, I checked both cleared coefficient equations through length 40. These computations also confirmed the whole-sum counterexamples above.

## 6. Publication scope

The checked algebra supplies the interval and filling hypotheses used in the relative Hurewicz argument. The written proof still supplies the interpretation of iterated labelled chains as matching complexes, functoriality through shifts and reflection, the topological cone comparisons, simple connectivity, the relative Hurewicz realization, and the homotopy classification. The new files contain no formal theorem asserting those topological conclusions.

Two editorial details would improve precision. The verification section's two-stage description should distinguish the six direct cases from the three split families. The older comment over `ThreeRanks.strip_window` mentions three suspensions in Section 6. The current Section 6 instead starts at four columns and uses relative Hurewicz in the original dimensions. That comment is obsolete and has no effect on the arithmetic theorem.
