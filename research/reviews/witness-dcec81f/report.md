# Independent review of the ten-column witness

[Internal AI review](README.md) · [Snapshot dcec81f](https://github.com/Killuazyt/grid-matching-complexes/tree/dcec81f7bc0b07bf42d1cace95d4e40346ce59a7) · 31 December 2026 UTC

**Verdict.** I find no blocking or major error in the three reviewed files. The explicit spheres give an integral split injection of rank two in degree ten and a simultaneous homotopy splitting. The finite upper calculation then gives

$$
 \mathcal M(P_3\square P_{10})\simeq
 \left(\bigvee^{273} S^9\right)\vee S^{10}\vee S^{10}.
$$

The first failure of concentration in sphere dimension $n-1$ is at $n=10$. The word construction gives obstructions for every $n\ge10$ and the stated lower bounds for attachments. I recommend three minor clarifications below.

## Scope and reproducibility

Line numbers refer to these snapshots.

| Key | File | SHA-256 |
|---|---|---|
| W | `research/proofs/ten-column-witness.md` | `dae9a1d8fc18eff4766f82d74eb9e4c26a532d71d8dcbc34a6073eedbe3836b7` |
| L | `formalization/lean/StripWitness.lean` | `06fddd1cfb7d542096196b9aee221ead199961bba03bb7df081efc7ea462c039` |
| P | `experiments/verification/check_threshold.py` | `44cc65edd1d3eefa5c38abbd16effe287a4c1bbb6dff8d788703d7cdee09f2a8` |

I used these three sources, Lean 4.37.1 with Std, Python 3.9.6, and independent checks. I ran P with `--lean --emit Checked.lean`. I did not consult other referee reports, the general classification, its transition rules, or external references. The review establishes the obstruction to a wedge concentrated in dimension $n-1$. It does not adjudicate bibliographic priority, the exact wording of the cited conjecture, or the all-length classification and larger multiplicities referenced in W 13–17, 108–110, 154–155 and 180–183.

## Geometry and integral detection

**W 9–12, 19–44.** I use a simple open Cartesian grid and simplicial complexes containing the empty face. Each indexed triple on the eight-cycle has cyclic gaps $2,3,3$. Each cap triple lies in a single parity class, hence also gives a matching. The four side triangles with even starting index have form $E_jE_{j+1}O_j$, and the four with odd starting index have form $O_jO_{j+1}E_{j+1}$. The cyclic orders of the rims are $0,2,4,6$ and $5,7,1,3$. Each is filled by the two specified triangles on diagonal $04$ or $15$. Independently, the 12 triangles have 18 sides, each incident twice, and the link of every vertex is a single cycle. The connected closed surface has Euler characteristic two. Extra tetrahedra of the ambient matching complex do not affect this chosen subcomplex.

**W 46–81, L 186–198.** I reconstructed all consecutive and closing edges from the printed vertex lists. The three sets of eight vertices and two sets of three partition the 30 vertices. All edges have Manhattan length one. The printed cyclic orders and their row reflections agree exactly with L. The join has dimension $3(2+1)+2(0+1)-1=10$. In the numbering of W 216–220, the marked tuples are

- $(9,1,2,24,18,27,42,45,39,16,31)$,
- $(9,2,1,24,15,26,41,46,39,17,32)$.

The first leaves vertices $1,6,8,14,15,19,23,24$ uncovered. No pair has distance one. Reflection preserves this property, the unique free middle vertex at the left, and complete coverage at the right. Testing all 47 edges includes chords and unused edges between pieces. Edge 18 is absent from the second product and edge 15 from the first. This blocks both cross evaluations.

**W 83–90, L 68–101, 367–422, 480–496.** I reconstructed the signed local triangles, checked the path boundary in the augmented convention, and explicitly expanded each join in the order of the factors. Each has 6,912 distinct underlying 11-edge matchings, all legal. In each expansion the 76,032 signed deletions produce 38,016 distinct ordered 10-tuples, each with total coefficient zero. The chosen tuple has coefficient one. Weighting permutations by the relative inversion parity gives the matrix $I_2$. Maximality prohibits each marked face from appearing in the boundary of a larger matching. Evaluation thus provides a left inverse on integral homology. The same equations hold after any change to field coefficients.

**W 91–104.** Removing the two relative interiors retains their boundaries. In each witness sphere, puncture at the barycentre of its marked simplex. Projection along rays within that simplex, fixed on the boundary and extended by the identity outside, retracts the punctured sphere onto the desired complement. This complement is contractible as a retract of a contractible space. The other removed interior is disjoint from it. Both attaching maps are null in the common remainder. A matching of size four already exists on three columns, using the three horizontal edges between columns one and two and one vertical edge in column three. Two incident edges meet at most three members of such a matching, giving a common neighbour in the matching complex. Disjoint edges are adjacent there. The remainder keeps this connected one-skeleton. The subcomplex inclusions are cofibrations, so both spheres split simultaneously.

## All widths and arbitrary attachments

**W 111–129.** In the line graph, two distinct pairs in an induced matching cannot use the same original grid vertex, since that would yield an adjacency between the pairs. This verifies the bound for the indicated cross-polytopes. For a word with $j$ signed blocks the join dimensions plus one add to $11j+(n-10j)=n+j$. Internal unmatched vertices are independent. At a seam the earlier large block leaves nothing free, a later large block starts with at most its middle vertex free, and consecutive singleton columns leave opposite outer rows free. These cases exhaust all additional grid edges.

**W 131–155.** Equal total width prevents a proper prefix. At the first difference the starting columns coincide. A plus block marks a vertical edge absent from a minus block. Either large block marks first-to-second horizontal edges that no later word beginning there with a singleton can contain. Every earlier deleted facet is therefore absent from each later sphere. Each step has a null attaching map in its own remainder. All dimensions are at least two for $n\ge3$, so the same path connectivity argument applies at every stage. Reversing the finite sequence gives simultaneous wedges, including across different dimensions. The number of words is the number of ways to choose $j$ of $n-9j$ positions and give each a sign. The case $j=1$ alone supplies a sphere in dimension $n$ at each $n\ge10$.

I tried to invalidate the ordering by checking the reverse direction too. In fact the exclusions are symmetric. Suppose one word begins the first differing piece with a singleton run and the other with a large block. Four or more consecutive singletons need opposite vertical choices in local columns 3 and 4, where the large block allows only the lower vertical edges for a plus block and only the upper ones for a minus block. With only $r=1,2,3$ singletons there must be another large block after them. Its marked horizontal edge at local seam $10-r$, respectively 9, 8 or 7, crosses the original large block's right boundary. No such edge occurs in that product. Opposite signs already have mutual exclusions. This strengthening is optional. The one-sided argument in W suffices. Exhaustive checks for widths 3 through 38 covered 10,186 words and 6,046,065 same-width pairs. In both directions a marked edge was absent even from the other word's entire edge set.

**W 157–183.** The count fixes the last letter as large, leaving $j-1$ large positions among $\ell-9j-1$, with $2^j$ choices of signs. Each marked grid matching is maximal within the strip and saturates the only column allowed to meet the disjoint graph $H$. Its link is precisely $T=\mathcal M(H)$. Earlier deletions preserve $V_w*T$ because an earlier marked face uses only grid edges and is excluded from $V_w$. Thus the link and whole closed star survive. On reattachment, the intersection of the star with the remainder is precisely $\partial\Delta(F_w)*T$. Both the star and the intermediate punctured-sphere join are contractible. Homotopy pushout along the subcomplex inclusions gives a wedge with the suspension of the intersection. For $k=\ell+j$, the simplex boundary is $S^{k-2}$, giving $\Sigma^k |T|$ when $|T|\ne\varnothing$. This uses unreduced suspensions and allows disconnected $|T|$. The ambient one-skeleton stays connected. For edgeless $H$, including zero vertices, the simplicial join with $\{\varnothing\}$ is the identity. The resulting sphere is $S^{k-1}$.

As a finite stress test, for both marked tuples at width ten I checked all 266,377 labelled choices of a graph on zero through four additional vertices and any subset of allowed joining edges. In every case the edges disjoint from the marked tuple were exactly the internal edges of $H$. This included empty links in realization, two incident edges giving disconnected realization, complete bipartite joining, and no joining. The general proof uses only saturation, disjointness and exclusion.

## The finite upper bound

**W 185–212.** The three rules are sound for subgraphs, including disconnected links and deletions. With a nonempty deletion, the matching complex is obtained by adjoining the cone on the link. For a nonempty realized link one may replace both spaces by finite CW models and transfer the map by homotopy equivalences. Cellular approximation sends the distinguished zero-cell of the link to a zero-cell of the deletion. The mapping cone retains the deletion, adds an apex and one shifted cell for every link cell. Collapsing the single edge from that image zero-cell to the apex, including both endpoints, is a homotopy equivalence by the cofibration property. It identifies no two deletion vertices. This removes the apex and exactly one shifted zero-cell contribution, even for an unbased map or a disconnected model. The distinguished vertex of the deletion survives. If the realized link is empty, the operation instead adds an isolated vertex. The constant polynomial 1 represents that formal input. A cone has a one-point model.

**W 214–251, P 16–137.** I independently reconstructed all unordered distance-one edges and used live sets of actual endpoint pairs. The edge order, four exceptions, minimum-degree pivot and decreasing initial neighbour degrees match the text. Python's stable reverse sort preserves increasing indices on ties. Each link uses the current deletion state. The pivot stays live throughout and is isolated at the end of the group. I checked all 1,073 generated declarations as separate set operations and coefficient additions, including all 656 splits and 417 cones. A fresh grouped recursion reproduced all ten polynomials, activated all four exceptions at width ten and visited 147 distinct grouped inputs there, including the empty one. An independent vertex recursion, branching on the first vertex being free or matched to each available neighbour, counted 47,177,097 matchings including the empty matching at width ten. The reduced Euler characteristics for widths one through ten were

$$
1,-2,5,-9,16,-31,55,-94,163,-271.
$$

These agree with the cell counts. The Euler check alone would not determine the wedge.

**W 253–260.** For width one the extra zero-cell gives two points. For widths two through nine the cells attach to the sole zero-cell, yielding the asserted wedges. At width ten the 9-skeleton is a wedge of 273 nine-spheres. The differential from $\mathbb Z^2$ to $\mathbb Z^{273}$ has kernel of rank at least two by the integral pairing, so its image is zero by torsion-freeness. Each column records the Hurewicz image of its attaching map. The 9-skeleton is 8-connected, so the Hurewicz map in degree nine is an isomorphism. Both maps are null. This argument requires the degree-ten lower bound as well as the upper calculation.

## Formal scope and adversarial checks

**L 16–60, 521–533, W 267–268.** In `geometricGrid` the ordering $i<j$ makes column subtraction exact. The two truncated row differences sum to the absolute difference. `grid_spec` checks permutation equality and cardinality. Prefix filtering gives the shorter open grids. `closed` tests all four ways to share an endpoint. On masks supported in the 47 valid bits, the two exclusive-or expressions remove the chosen edge and the live closed neighbourhood, respectively. Both preserve valid support. `attach` implements addition and shift, including the empty coefficient list.

**L 102–184, 200–364, W 269–276.** `boundary` applies the coboundary with alternating signs, including the augmentation for the path. `append_boundary` cancels the tail boundary by its closedness hypothesis, and `join_closed` then uses the first factor. These identities test arbitrary functions on ordered lists. `Valid` and `valid_words` check size, legal endpoints, disjoint pieces and uniqueness of the marked ordering within a product. `exclusive`, the two support lemmas and `two_obstructions` justify evaluating a putative primitive only on those products. `Maximal` checks legality, size, nonextendibility and final-column saturation. The extra saturation condition strengthens the local predicate.

**L 365–519.** Inversion parity changes under a swap of distinct adjacent entries. Repeated indices cannot occur on legal lists. The dual uses the relative sign of two orderings, with value one on its marked ordering. Any nonzero coboundary term for this dual on a legal list would extend a maximal matching. The two alternating cocycles, the four pairings and the integral independence statement have the advertised quantifiers. A primitive need not be alternating. The independence theorem forces both integral coefficients to vanish whenever the combination agrees with a coboundary on every legal 11-edge list. The interpretation in ordinary simplicial cohomology is mathematical.

**P 140–178, W 262–288.** Lean checked all generated roots with warnings as errors. The reported dependencies were subsets of `propext`, `Classical.choice`, and `Quot.sound`. In a disposable negative control I changed a cone pivot from 44 to 43 on a singleton mask and changed the last coefficient of the length-ten target from 2 to 1. Lean rejected both mutations. The generated roots prove specific `Cells` derivations. Geometric realizations, the topological interpretation of those derivations, the all-width and attachment arguments, and the Hurewicz step remain mathematical arguments, as W indicates.

## Minor clarifications

1. **Low severity, W 175–181.** At line 180 refer explicitly to the edgeless convention of lines 176–178, or state that $\Sigma$ means simplicial suspension here. This avoids depending on a convention for suspending the empty topological space.
2. **Low severity, W 206–209.** Describe the collapsed arc as joining the image of the chosen link vertex in the deletion to the cone apex. The present wording reverses the verbal description of the endpoints.
3. **Low severity, L 51–59 and W 277–283.** If presenting a general soundness statement for `Cells`, restrict it to masks supported on valid grid indices. The predicate alone admits stray high bits, for example a cone on bit zero with bit 47 also set. Every checked root and descendant has valid support, so this has no effect on the result.

No mathematical correction to the witness or to the finite wedge table is required by these checks.
