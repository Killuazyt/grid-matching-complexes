# Review of the varying-image retractions

**Recommendation.** Retain both theorems in §11. I found no counterexample, invalid implication, or missing hypothesis in the stated category of inclusions. One ambiguity in the abstract is worth correcting. The argument for arbitrary coefficient groups is valid, and a short addition would make its scope especially clear.

This review concerns the supplied manuscript, with line references to its TeX sources. I checked §11 against the state and restriction calculations in §4, the topological models and splittings in §§6–8, the exterior chain construction in §9, and the short strips in §10. I used no external references, manuscript verification programs, or other reviews. The accompanying calculation starts with the edges of the graphs. The finite calculations do not prove the general topological statements.

## Changes suggested for clarity

1. In the abstract, lines 14–18 of `introduction.tex`, “such retractions” can be read as still referring to the image from the grid alone when the exterior is a four-cycle. That interpretation gives a false statement. Any one exterior edge cones off the grid in the target, making that particular reduced homology image zero. The theorem in §11.2 correctly uses the image from the disjoint union. Suggested replacement for the final two sentences follows.

   > For independent exterior vertices, the grid image admits a natural integral homology retraction exactly at lengths two through ten. With a fixed exterior four-cycle, the image from the disjoint union admits no such retraction at any length.

2. In `obstructions.tex`, lines 64–94, “this old group” correctly refers to the selected $A_{\ell-1}$ component. Repeat that qualification where injectivity is asserted. The full old image can shrink in these very diagrams. At length three the ranks at $g$, at $g,e_4$, and in either branch are $5,4,3$. At length four they are $9,6,3$. The componentwise argument in the text is essential.
3. At the end of that paragraph, consider adding “Tensor the filtration with $D$ before taking its long exact sequences. In every degree its inclusions are split over $\mathbb Z$ by the exterior matching basis, and the projected connecting map on the surviving vertex groups remains $\pm\mathrm{id}$.” This makes explicit why there is no flatness assumption on $D$.

## Verification of the geometric argument

### Prerequisites in §§4 and 6–9

The relevant restriction calculations survive close inspection. In $A_k$, the $a_i$ and $g_i$ give integral filling bases at masks 3 and 6. Mask 5 leaves precisely $v_0$ unfilled in residue zero. In residue one that vertex is absent at mask 5. For $i\ge1$, the relation $[\beta_i-a_i]=w_{i-1}$ follows from the displayed degree-two boundary. At $i=0$ in residue two it is the definition of $w_{-1}$. In $B_k$, the exceptional $\gamma_1$ in residue one has mask 5, so it cannot provide a spurious filling or an extra class at mask 6. The two outer-row deletions give isomorphisms on $H_1$, and the middle-row deletion misses only the possible $w_{-1}$. In $G$, the detector $-e_2^*$ kills the old top boundary. These checks also explain why the detector signs in §11 agree with the chosen bases.

The realization lemma in §6 uses the vanishing condition on the label of each top cell. In the second extension step this forces $H_d$ of the allowed $(d+1)$-skeleton to vanish. That skeleton is simply connected and $d$-connected by Hurewicz. In each step the target pair of successive skeleta is sufficiently connected by cellular approximation. The relative Hurewicz argument then realizes the exact cellular column, with the attaching map adjusted by a collar. The bottom case $d=2$ works because passage to the two-skeleton preserves the fundamental group. The four-column start removes the base vertex and the augmentation as one contractible pair of label zero. The output width check is local to one transition, as required.

For fixed $\ell\ge4$ the base vertex in the first column is compatible with every joining or exterior edge. Collapsing its cone on the exterior matching complex is natural for inclusions. In the resulting model the closure of a cell indexed by an exterior matching involves only submatchings, including that matching itself, and allowed old sublevels. Thus the smallest-board choices in §11 apply to the actual attaching maps of this model. The single fixed zigzag of labelled equivalences gives natural isomorphisms in the based homotopy category after exterior extension. Taking inverses there preserves naturality. The construction needs no preferred inverses as continuous maps on the original diagram.

The algebraic comparison in §9 is available even at lengths below four. The homogeneous extension sign cancels exterior deletions in the chain homotopy identity. Consequently the decompositions of the source, target, and inclusion are simultaneous and natural for changes of the exterior. The same chain identities hold after tensoring with an arbitrary abelian group.

### Independent exterior vertices

Lines 34–106 of `split.tex` use only terminal states without $A_0$. The first positive return takes ten steps, so this applies through length ten, including its terminal $J_7$ copies. For $4\le\ell\le10$ each relevant old sphere dimension $d$ is at least three. In the enlarged terminal, vanishing below $d$ gives the Hurewicz test for a lost sphere. The test is applied within its own summand. This avoids needing any conclusion about arbitrary maps into a wedge containing several sphere dimensions.

For an $A_k$ copy the old chain assigned to $\partial(fx)$ is $x-P(f\partial x)=0$. For $x=\alpha_i$ the required equality is $a_i-a_{i-1}=\alpha_i$. A cell $fgv_i$ gives the difference between the two prescribed fillings. Every such difference dies by the disjoint-pair relation except for the potential middle-row choice $g_0$ in residue zero. With the top row the difference is zero. With the bottom row the class is $\pm w_0=\pm[\beta_1-a_1]$, which does die by the same row pair since $k>0$ here. This treats the one assignment for which the prescribed filling itself uses the forbidden row.

Cellwise extensions in dimension $d+1$ exist by the cocycle identity and Hurewicz for a wedge of $d$-spheres. Composing the chosen map at a cell's smallest board with wedge projections is compatible on all its boundary faces. Any higher cell already has zero surviving wedge at its smallest board. Indeed $A_k$ needs a joining triple, and $B_k,G$ need at least a disjoint pair. For the other states, either the copy is unchanged while it survives or the required target is a point. This gives the claimed compatibility and left-inverse identities after transport to the grid.

For length two, the three trees of §10 project to the paths $P_\beta,P_0,P_\alpha$ in that order. The two adjacent row pairs kill respectively $P_\beta P_0^{-1}$ and $P_\alpha P_0^{-1}$. The outer pair kills both generators. Triple attachments along $S^2$ leave the fundamental group unchanged. Keeping $x$ as the common basepoint makes these actual generator-deletion maps on $\pi_1$. The target of the retraction is a based $K(\pi,1)$, so the induced homomorphism determines its based homotopy class.

For length three, a two-bit level with both outer rows has trivial fundamental group by the preceding pair computation. An adjacent two-bit level adds the vertical cone on $M_2$, killing the remaining fundamental group because the map from $M_2$ was surjective. The restricted chain model gives free homology only in dimension two. A one-bit level has the homotopy type of $M_2$, so its suspension is a wedge of two-spheres. The only delicate step is the pair extension in lines 143–150. Before that attachment, $H_2(M_3)$ still surjects onto the current $H_2$ because every single-edge cone base has zero $H_1$. Every attaching class therefore lifts to an old class killed at the pair board. Projection of the chosen old inverse kills it. Hurewicz in the surviving wedge proves nullity, and the CW attaching pair permits the extension. A triple has zero surviving wedge at once. The first-column base vertex is fixed throughout.

At length one and from length eleven onwards, the $A_0$ summand gives a genuine obstruction in lines 157–178. The two terms in the decomposition of $[\nu-\mu]$ die in opposite branches. The old coordinate survives in both, and all other coordinates remain separate under the natural direct sum. A retraction that mixes coordinates still contradicts projection to that one coordinate. The obstruction also works with any nonzero coefficient $z\in D$. In the positive range the space-level factorization already identifies the old image for every $D$, since discarded sphere maps are nullhomotopic. Thus the independent-vertex homology criterion could also be stated for each nonzero abelian coefficient group.

### Exterior edges and arbitrary coefficients

In the first construction of `obstructions.tex`, the alternating maximal face ends in the upper vertical, preventing a new edge $f$ from extending it. Its coefficient detects nonvanishing for any chosen nonzero $z\in D$. Replacing the last lower vertical by $f$ changes the cycle by a join with the boundary of a one-simplex. Sending both designated vertices to the prescribed fixed vertex defines a simplicial retraction in each branch and fixes the indicated suspension subcomplex. This gives the required injection on the central image without any assumption on $D$.

For the four-cycle, let $j$ and $p$ denote the inclusion of the selected terminal target and the projection of the actual image onto its corresponding old component. Given any ambient natural retraction $r$, the composite $prj$ is natural and acts as the identity on that component. The degree becomes size two after removing the shift $\ell-1$. In the relative filtration by joining-edge count, a singleton has a two-bit $A$-level concentrated in homology, if present, in size zero, and a remaining tail with homology in size one. Its shifted layer has zero homology in size three. The pairs using $e_1$ have contractible tail factors. The remaining pair contributes $A_k(1)[2]$, supported in size two. The triple contributes $A_k(0)[3]$. Deleting $e_1$ is the identity up to sign from the triple vertex group to the pair vertex group. This is the composite of the connecting map with projection from the preceding stage onto that pair layer, so the connecting map is injective. Exactness gives zero relative size-three homology, proving the needed injection. For the reflected diagram at $k=0$, use $A_0(4)=A_0(0)$. All statements apply over $D$ by the degreewise splitting noted above.

The boundary signs in lines 97–137 are consistent. In particular
$$
 x_{14}-x_{12}-x_{24}=\partial(e_1e_2e_4 v).
$$
For $k=0$, the apparent repeated-edge term vanishes and the missing boundary contribution is $t_2-gv=0$. The first branch sends $Y$ to $-U$, the other to $U-E$. On the selected component the old image maps are isomorphisms, since injectivity was proved and surjectivity follows from the fixed old source. Therefore $\rho(E)=2U$. For $k\ge1$, the $w_0$ coordinate of this relation would force $z=0$. For $k=0$, the two reflected diagrams share the same initial object and the same retraction there. The reflected equation is $\rho(E-U)=-2U$, forcing $3U=0$. No equivariance assumption enters this argument.

For sufficiency when $3D=0$, multiplication by $2$ is invertible on $D$. The mod-three cocycle acts on chains with coefficients in $D$ by scalar multiplication. Its normalized evaluation is a natural inverse on the old group. This remains valid for arbitrarily large abelian groups of exponent three.

## Independent finite calculation

Run the accompanying script with `python3 -B verify_diagrams.py` using Python 3.9 or newer, with assertions enabled. It enumerates actual matchings in a common edge order and uses integral elimination on the two relevant simplicial differentials. In the diagrams in the table below, every required pivot is a unit, including the pivots for the image submodules. This gives split chain coordinates and split image bases that remain valid for arbitrary $D$. It then solves the retraction equations
$$
 R_F P_F=I,\qquad R_{F'}T_{FF'}=Q_{FF'}R_F
$$
where $P_F$ includes the computed image, $T$ is the full homology map, and $Q$ is its restriction to the images. The unknown entries are arbitrary elements of the additive group $\operatorname{End}(D)$. Unit elimination leaves constant equations whose right sides are multiples of $\mathrm{id}_D$. Their gcd $g$ gives the exact condition $gD=0$ for these finite diagrams.

| Diagram | Number of objects per test | $g$ |
|---|---:|---:|
| Independent vertices, length 1, two exterior vertices | 64 | 1 |
| Independent vertices, lengths 2 and 3, three exterior vertices | 512 | 0 |
| Independent vertices, length 4, two exterior vertices | 64 | 0 |
| Changing the two tail edges, lengths 1 through 5 | 3 | 1 |
| Four-cycle, length 1, one fork | 4 | 0 |
| Four-cycle, length 1, both forks | 7 | 3 |
| Four-cycle, lengths 2 through 5, one fork | 4 | 1 |

A separate test treats the full board and the other 4,095 labelled boards on the four-cycle at length one. It keeps any relations left after all unit cancellations and explicitly checks their integral vectors. In 3,865 cases the old image is a primitive infinite cyclic summand. In the other 231 cases there is a single $\mathbb Z/3$ torsion summand and it is exactly the old image. Counts of the latter boards by number of joining edges $7,\ldots,12$ are $12,56,96,54,12,1$. On the full board the lower boundary gives a rank-61 cycle lattice. The upper boundary has 60 unit pivots and the remaining relations generate three times the last coordinate. Thus the full target has $H_1\cong\mathbb Z/3$ with the old cycle as generator, and the old image with coefficients in $D$ is $D/3D$. This illustrates the importance of restricting the injection argument to the specified forks. Direct enumeration of the 68 full-board triangles gives integral coboundary values $-3,0,3$ for the proposed cochain and pairing $2$ on the old cycle.

These tests concern homology diagrams. The claims about based maps and the unbounded ranges of lengths and boards rest on the mathematical arguments above.
