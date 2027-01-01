# Internal AI report on fixed three-vertex tails

## Verdict and needed changes

I checked the three notes against the labelled transitions, chain and space extension constructions, realization lemma and image calculations in the supplied manuscript. The integral group tables, injection thresholds, torsion formulas, objectwise homotopy types and minimum over fixed tails withstand the checks below. The minimum for every nonzero abelian coefficient group is 2 at $n=1$ and $n\ge11$, 4 at $2\le n\le7$, and 3 at $8\le n\le10$.

Two formulations need attention.

1. **triangle.md, line 27.** Say “a labelled wedge of models, each supported in at most two adjacent dimensions, one model per terminal copy.” A global two-degree assertion is false. Already at $n=11$ the empty board needs an 11-cell and a three-rook board needs a 13-cell relative to its proper subboards. At $n=18$ the full board itself has nonzero homology in dimensions 18, 19 and 20. The proof at lines 212–222 uses the correct per-copy interpretation. I give sharp bounds on the dimensions and the number of cells below.
2. **Minimum-size report, line 62.** For the two branches in this example the union of the subcomplexes is exactly the complex of the union board. The general rule selecting a union of subcomplexes is sound. Saying that it excludes mixed cells may give the impression that there are mixed cells here. The branch check below identifies the actual boards.

An additional distinction is important. In lengths at least eight the triangle's natural homological retraction cannot be realized by a natural family of integral chain endomorphisms, even though the labelled diagram itself has a small CW model. The coefficient connecting maps detect the obstruction proved below.

The naturality category for the path and for the minimum is the inclusion poset of boards on a fixed tail. Use “for every nonzero coefficient group” throughout the path's existence criterion. Zero coefficients always admit the zero retraction. The triangle construction additionally respects permutations of tail vertices.

## The triangle model

### Relative layers and signs

Fix a terminal copy $W$ before translation. The exterior functor preserves the whole arrow from the empty board, including for the first three lengths. On a fixed matching of joining edges the associated quotient is the appropriate restriction of $W$ tensored with the augmented chains of the remaining tail and shifted by the number of joins. The old factor on the triangle is the rank-two group $V$ of differences of the three tail edges in size one. One join leaves a contractible unit pair. Two leave the restriction $W(i)$ for the unused row. Three leave $W(0)$.

The singleton table in **triangle.md**, lines 99–110, follows by using the cumulative fillings $a_i$ at mask 1 of $B_k$. The exceptional $\gamma_1$ in residue one has mask 5 and no boundary. It survives in $W(5)$, never in a singleton. The extra $v_0$ in residue one of $A_k$ is available at the singleton 2 alone. In $B_k$ the only zero-mask vertex with incomplete fillings is $v_0$ in residue zero, where row 2 is missing. All associated-quotient homology groups are free.

For $f<h$ in row order and $\partial t=v$, set
$$
 P=fhv+q_f f v-q_h h v,\qquad B=fh t+q_f f t-q_h h t.
$$
Then $\partial P=(q_h-q_f)v$ and, when the indicated products with $t$ exist, $\partial B=P+(q_h-q_f)t$. The expression $P+(q_h-q_f)t$ is defined and closed for any whole-state filling $t$, even when $B$ is undefined, since its term with $t$ uses no join. This verifies the signs of the lifts in lines 120–141. The three pair corrections cancel in the alternating sum at a triple, provided the same whole-state filling $t_v$ is used for all three faces. A filled face leaves precisely $(q_h-q_f)(t_v-t_i)$ in the old complex. To replace $t_v-t_i$ by a fixed representative of its class, fill their difference in $W$ and multiply the filling by $-(q_h-q_f)$. This gives the required correction $L$ with its stated sign, equivariantly in the tail labels.

The resulting comparison is a homology isomorphism on each layer. All layer calculations split over $\mathbb Z$, so the comparison remains an isomorphism on homology after tensoring with any abelian group. This is important because arbitrary tensor products need not preserve arbitrary homological images.

### Splitting and naturality

Make the change of pair generators at the **full** board and then restrict it to each subboard. For each triple-vertex column with at least one unfilled face, write its boundary as
$$
 \sum_{P\ {\rm unfilled}}\epsilon_P p_{P,v}+c,\qquad c\in O.
$$
Replace the first such $p_{P,v}$, in a fixed order of row pairs, by $p_{P,v}+\epsilon_P c$. Each pair has just one possible completion in the complete $3$-by-$3$ board. Thus this choice is unambiguous even on the pair board where the third join is absent. Both the change and its inverse preserve every sublevel. This proves simultaneous splitting, including permutation equivariance, without averaging.

The all-filled columns impose relations entirely in the old group. All remaining columns have private unit coordinates in the other summand. In size two, projection to the quotient of the old group by the all-filled columns retracts onto the actual image. In size three the old group is zero, and the retraction is zero even on a nonzero kernel of the all-filled matrix. The degree-one cases $J_a,E$ have only old homology. These projections commute with every coefficient homomorphism. Diagonalizing a matrix at a particular board is unnecessary for this naturality statement.

Counting unfilled pair vertices and subtracting a unit column per triple at each vertex with incomplete fillings gives the displayed $u$'s. In particular the subtraction in $A_k$ is $t(p+1-l)$, and the exceptional $B_k$ contribution is $\mathbf1_{k\equiv0\bmod3}(N_2-t)$. Every other top contribution comes from the all-filled matrix.

### Integer presentation and counting

Write $t_1=a_i,\ t_2=\beta_i,\ t_4=\gamma_{i+1}$ at a fully filled vertex of $B_k$. The alternating column is
$$
 (q_h-q_f)[t_2-t_1]+(q_f-q_g)[t_4-t_1].
$$
The first class is $w_{i-1}$, using the relation $\alpha_i-\beta_i+\gamma_i$ or the definition at $i=0$. The second is $w_i$. In residue one this includes $w_0=[\gamma_1]$. Translate the consecutive indices to $0,\ldots,s$.

The identity permutation gives $X_{j-1}+Y_j=0$, with $X=A-B,\ Y=B-C$, and $X_{-1}=-Y_0$. After these unit eliminations an additional even permutation yields $X_j+X_{j-2}=X_{j-1}$. The three transpositions give, respectively,
$$
 X_j=2X_{j-1},\qquad X_{j-2}=2X_{j-1},\qquad X_j=X_{j-2}.
$$
The middle equation can be used backwards with unit leading coefficient. A single additional permutation always leaves two free generators. Three permutations of one parity cover the full board. Consequently at $t=3$ the minority parity can be made the identity, and the other two give distinct transpositions. At $t=4,6$ there are also at least two transpositions and a nonidentity even permutation.

Any two transposition equations force $X_j=X_{j-2}=2X_{j-1}$. At $j=1$ this eliminates both $X_{-1},X_1$ in favor of $X_0$. At $j=2$ it gives $X_0=4X_0$. The even equation at $j=1$, when present, has the same consequence. All remaining generators are multiples of $X_0$. The assignment $X_j\mapsto(-1)^j\bmod3$, including $j=-1$, solves every equation, so the group is exactly cyclic of order three in these cases. With $s=1,t=3$ it is free cyclic. This determines the nonunit Smith factors and the top rank $st-2(s+1)+\operatorname{rank}L_s(t)$. For $s=0$ there are no columns.

For an independent count, sum $\binom{t(F)}r$ over all boards. Each $r$-set of permutations with union of size $u$ contributes $2^{9-u}$. Opposite parities share one cell, while distinct same-parity permutations are disjoint. The resulting moments for $r=0,\ldots,6$ are
$$
 512,\ 384,\ 192,\ 74,\ 24,\ 6,\ 1 .
$$
For example, the 18 mixed-parity triples use seven cells, and the nine four-sets with two permutations of each parity use eight. Binomial inversion gives the stated board counts.

The first $B_1$ is reached in eight steps. For every later length one can exit $A_{n-7}$ to $J_3$ with positive multiplicity. A single all-filled relation then kills a nonzero old class with any nonzero coefficient, since it has a unit coordinate. For torsion, multiply the post-return factors $2x^2s(x),x^3/(1-x-x^3),x$, and $x^{1+\mathbf1_{t=3}}/(1-x)$ when $t\ge3$. Prefix $j$ first returns. This gives precisely the series and the leading term in lines 65–82.

## The path

The centre section $u\mapsto(g_r-b)u$ is a chain map with the suspension sign. The relative summands for leaf joins are contractible. Thus the stage with at most one join has the stated old and centre groups. The pair and triple quotient has free homology because distinct triples have disjoint pairs and each unfilled column has a unit.

The lower connecting map hits either zero or one signed coordinate per unfilled pair. In the $A$ family only the centre in row 2 and residue zero can contribute. Its $v_0$ class is hit exactly when an outer leaf join is present. In $C_k$ the coordinates are connected components of the permitted subpath, giving the run count. Thus the image is primitive. There is no additional lower relation.

For the upper map, deleting factors of the signed relative cycle yields
$$
 h(t_2-t_1)+f(t_4-t_2)-g(t_4-t_1).
$$
A leaf join can be replaced on a cycle by the opposite tail edge. This follows by taking the boundary of their disjoint product with that cycle. Each centre row has a separate summand. Its first orientation uses the primitive family $w_i-w_{i-1}$, $-w_i$, or $w_{i-1}$, respectively. The row-2 family lies in $H_1(W(5))$ even in residue two because its smallest index there is 0. The first family extends to an integral basis by one endpoint. The other two are subsets of integral bases. These eliminations keep the old generators fixed.

The difference of two orientations gives the old relation
$$
 w_{i-1}+w_i,\qquad 2w_{i-1}-w_i,\qquad 2w_i-w_{i-1}
$$
in the three respective rows, up to sign. The first is the sum of the other two. Any single row leaves a free cyclic group if $s>0$. Any two force the alternating recurrence and $3w_0=0$, with the alternating assignment modulo three proving exact order. Subtracting the rank of the $sc$ centre pivots and of these old relations from $st$ gives $sd-b+\operatorname{rank}J_s(d)$. The independent pair coordinates and the untouched centre coordinates give the stated free complement in size two.

Both paths and triangles have free integral old homology and a free cokernel of the map into integral target homology at every board. For the path this follows from the primitive lower map, the centre pivots and the splitting over the free lower kernel. The universal coefficient sequence therefore identifies the actual old image over $D$ with $I_{\mathbb Z}\otimes D$. Indeed the old source tensors without a torsion term, and $I_{\mathbb Z}\otimes D$ embeds into the tensor term of the target because the integral cokernel is free. The split universal coefficient sequence gives an objectwise summand. A factor $\mathbb Z/3$ gives $D/3D$ in its own degree and $D[3]$ in the next. No boardwise choice of an upper-degree splitting enters the natural triangle retraction.

### The map on torsion when the missing tail edge is inserted

For every board with $d\ge2$ and every $n$, the inclusion
$$
 X_F(P_3)\ \longrightarrow\ X_F(K_3)
$$
induces an isomorphism of the integral torsion subgroups in every degree. These isomorphisms are natural on the subposet of such boards.

To see this, two doubly completed centre rows force all six leaf joins. The two complementary pairs of rows cover the three rows. Conversely, with all six leaf joins, every present centre join has two completions. Thus $d\ge2$ describes four boards and $t=4$ or $6$. The same labelled decomposition of the grid applies on both sides and to the map. Only $B_k$ with $s>0$ contributes torsion. Each such copy has an old cyclic group of order three in size two on both sides. The path generator $(a-b)w_j$ goes to the same expression in the triangle. This follows from the original empty-board inclusion and its commutative square with the board inclusions, independently of any splittings.

In the triangle quotient the isomorphism to $\mathbb Z/3$ above takes $X_j$ to $(-1)^j$. It takes $Y_j=-X_{j-1}$ to the same element, including $Y_0=-X_{-1}$. The difference $a-b$ of distinct tail edges is one of $\pm X,\pm Y,\pm(X+Y)$. Consequently its product with $w_j$ maps to $\pm(-1)^j$ or $\pm2(-1)^j$, always nonzero. The map is an isomorphism on the cyclic group of each copy. Direct sums and translations prove the assertion. Naturality follows from that of the inclusion squares. It also gives isomorphisms on the corresponding $D/3D$ terms and on the universal coefficient torsion terms for every $D$.

One cannot drop the condition without qualification. With all joins except a single leaf join, $t=4$ and $d=1$. The triangle already has torsion at $n=8$, while the path has none.

## Realization, small lengths and a sharp labelled version

In the extension of a realized terminal copy, the collapsed set consists of the basepoint product and the part with zero cone-vertex coordinate. Open nonbasepoint cells are products of old open cells with interiors of the simplices $v*\sigma$. They have dimension equal to the old dimension plus $|\sigma|$. Orient the exterior simplex first, putting the cone vertex $v$ last. The face opposite $v$ is collapsed and the remaining faces use the level inclusions. The cellular differential is exactly the exterior-first differential. The label is the set of joining edges in $\sigma$. Restricting to a subboard gives the corresponding CW subcomplex, including after the cone collapse.

For $n\ge4$ all nonbasepoint cells in each enlarged terminal copy have dimension at least two. For the triangle the comparison from the two-degree chain model of that copy is label-nonincreasing and induces isomorphisms on all sublevels. The realization lemma applies with no cells two above the bottom. At one board the attaching matrix is the degree matrix of a map between wedges of equal-dimensional spheres. Unimodular operations on either side are represented by homotopy equivalences. The cofibre thus has exactly the stated spheres and degree-three Moore spaces up to homotopy.

For the path the mapping-cylinder argument at lines 100–102 is valid. The wedge $A$ of lower spheres and Moore spaces maps to $Y$ by an isomorphism on $H_m$ and hence on $\pi_m$ by Hurewicz. In particular the Moore attaching maps extend, since the selected classes have order three also in $\pi_mY$. With the map replaced by its mapping cylinder, the pair is $m$-connected. Relative Hurewicz and $H_{m+1}A=0$ identify the first relative homotopy group with $H_{m+1}Y$. Injectivity on $\pi_m$ lifts these classes to absolute sphere maps. The upper group is free. The resulting map from a wedge is a homological Whitehead equivalence.

At $n=2,3$ the old join is simply connected. A single join has a contractible attaching base unless it is the centre of a path. In that case the bases at $n=2$ are the three trees of the manuscript. At $n=3$ each contains the connected two-column complex, and every new grid edge has a disjoint left-column vertical. The attaching space for a joining pair is the suspension of a nonempty complex, and that for a triple is a join with a circle. They are connected. Distinct pieces in one layer intersect in earlier layers. Van Kampen applies at each step. Projecting augmented chains to chains relative to a fixed grid vertex discards an empty-label unit pair. For either tail the remaining small model at these lengths lies in dimensions $n,n+1$ and has free homology only in degree $n$.

At $n=1$ the graph has six vertices. Each two-edge matching belongs to at most one three-edge matching, so every triangular face can be collapsed across a free edge. For $P_3$ the middle-row centre join, when present with no outer leaf join, is isolated. The reduced component count $e-e'$ proves that the rest is connected. For $K_3$ it is always connected.

### Optional strengthening by counting cells at each label

First fix $n\ge2$. A labelled CW model means one with sublevels indexed by the Boolean lattice of boards and compared by labelled level equivalences, possibly through a zigzag. Write $L_F X=\bigcup_{E\subsetneq F}X_E$ and use the basepoint for $L_\varnothing X$. The groups $H_q(X_F,L_F X)$ are invariant under these equivalences. Indeed intersections are given by meets, and finite gluing along CW subcomplexes preserves the equivalences on the unions. Apply the exact sequence of the pair.

A cell of label exactly $F$ gives one generator in the relative cellular complex at $F$. Thus its rank in homology is a lower bound on the number of such cells in that dimension. On the original complexes, only matchings containing **all** of $F$ survive in the relative chains. If $F$ is a nonempty matching the remaining graph is the disjoint union of the residual grid and residual tail obtained by deleting the incident vertices. The relative differential deletes only edges of this residual graph, with the uniform shift sign. The ranks that follow are exact lower bounds.

| Label $F$ | Required number of nonbasepoint $q$-cells |
|---|---|
| Empty | $(\lvert E(H)\rvert-1)\operatorname{rank}\widetilde H_{q-1}(M_n)$ |
| Not a matching | $0$ |
| One join, triangle or path leaf | $0$ |
| One join to the path centre in row $r$ | $\operatorname{rank}\widetilde H_{q-1}(\mathcal M(G_n-v_r))$ |
| Two disjoint joins leaving row $i$ | $\operatorname{rank}\widetilde H_{q-2}(\mathcal M(G_{n-1}\text{ with one new leaf at row }i))$ |
| Three disjoint joins | $\operatorname{rank}\widetilde H_{q-3}(M_{n-1})$ |

Here $v_r$ is the last-column grid vertex in row $r$. All ranks are integral. A single triangle or leaf join leaves one tail edge and hence a contractible matching-complex factor.

The triangle model attains every bound at once. Its only differentials go from a triple label to proper labels. Hence the relative differential vanishes identically. This also proves the earlier counterexample at $n=11$, since a triple label then requires two cells in degree 13 by $\widetilde H_{10}(M_{10})=\mathbb Z^2$.

The same simultaneous minimum is attainable for the path. Here are details because an objectwise decomposition alone would not prove it.

* In the chain extension of each terminal copy take the block of the differential preserving each exact label $F$. Its homology is free. At the empty label use the old group, at a centre singleton use the shifted two-bit restriction, and at a pair or triple use the shifted singleton or zero-mask restriction. A leaf singleton has a contractible factor. These are the relative layer computations above.
* Choose a basis for each such block consisting of representatives and unit pairs $\ell,d_0\ell$, where $d_0$ preserves labels. Replace $d_0\ell$ by $d\ell$. This is a triangular change with respect to strict subboards. The pairs $\ell,d\ell$ form a labelled contractible subcomplex $K$. In the graded splitting into $K$ and its quotient $N$, write the off-diagonal differential as $f:N\to K$. A labelled chain section is $z\mapsto(-h_Kfz,z)$ for the unit contraction $h_K$. The quotient differential strictly lowers labels. Thus the model has the required counts and a chain comparison into the extension.
* Its normalized sizes are among 1, 2 and 3. For $n\ge4$ the translated bottom dimension is at least two. Every size-three generator has a three-rook label $T$ and comes from a zero-mask vertex. Only $A_k,B_k,D,G$ have such vertices. Their size-one homology at $T$ vanishes. For $A_k$, if the centre join is in row 2 then both outer leaf joins occur and $e'=e$. Otherwise $e=0$. The other three states have no size-one homology at any board. This is exactly the additional vanishing required by the three-degree realization lemma. Apply it to each copy and take the wedge. For $n=2,3$ use the combined two-degree comparison to actual relative cellular chains as above.

The initial case $n=1$ also admits a minimal labelled model. Start with the old graph $K_{2,3}$ or $K_{2,2}$. Except for the path's middle-row centre join, every single-join cone has base a point or an interval. Retract each such cone simplicially by sending its apex to a chosen vertex of its base. Keep the exceptional apex, which is a separate point at this stage. Collapse a fixed spanning tree of the old graph. The resulting map on the one-join stage is a homotopy equivalence on every board. The remaining relative pieces are one edge for each disjoint pair of joins, and a triangle for each triple. Attach the new edges to the images of their endpoints and the triangles along the corresponding three edges. Extend the comparison by the same characteristic intervals and disks. Gluing along their boundaries gives a level equivalence. The cells attain the relative ranks, with one nonbasepoint zero-cell for the exceptional path singleton, one 1-cell per pair and one 2-cell per triple besides the old circles. For the triangle the old circles form a separate wedge summand.

In particular for $n\ge1$ the smallest possible interval of nonbasepoint cell dimensions is
$$
 \begin{array}{ll}
 K_3& [\,n,\ n+1+\lfloor(n-1)/10\rfloor\,],\\[2pt]
 P_3& [\,n-\mathbf1_{n\equiv1\pmod3},\ n+1+\lfloor(n-1)/10\rfloor\,].
 \end{array}
$$
For $n=1$ this follows from the explicit graph construction. Otherwise the empty board forces dimension $n$. A triple label forces every dimension from $n+1$ through the displayed upper endpoint by the grid support theorem. For the path the extra lower dimension occurs exactly for a no-return $A_{n-1}$ in residue zero at the middle-row centre singleton. Its two-bit restriction $A_{n-1}(5)$ has the surviving $v_0$. No other label or state produces a lower dimension. For the upper bound, a copy with $j$ returns has cells at most in dimension $n+j+1$, and $j$ returns use at least $10j$ steps. If $n=10j$ and all $j$ returns occur, the terminal state is $J_7$ and has only dimension $n+j$. This proves sharpness. For the example $n=18$ in the verdict, a shortest return followed by a shortest path to $B_1$ gives dimensions 19 and 20 in full-triangle homology, and $A_{17}$ contributes in dimension 18.

### A natural integral projection need not lift to spaces

Here is a consequence concerning the type of naturality. For the triangle, a natural family of self-maps of the target diagram, in the based homotopy category, inducing projections onto the integral old images exists exactly through length seven. In those lengths there are no all-filled columns. The triangle construction separates the old wedge simultaneously on all boards. Transporting projection and inclusion across the level equivalences gives a natural left inverse to the old source at the level of spaces. The preceding explicit construction handles length one. Completing the path to the full triangle and retracting the third old tail point gives the same positive result for the path through length seven.

For the negative assertion on the triangle suppose $n\ge8$. Use one no-return $B_1$ copy in dimensions $m=n$ and $m+1$. Its sole vertex has all three singleton fillings. The entire reduced model of this copy is
$$
 \mathbb Z^{t(F)}\xrightarrow{D_F}\mathbb Z^4
$$
with one column per triple, carried by coordinate inclusions. Write $K_F=\ker_{\mathbb Z}D_F$, $L_F=\operatorname{coker}_{\mathbb Z}D_F$. The entire $L_F$ is old and none of $K_F$ is old. The coefficient sequence for multiplication by three gives a natural short exact sequence
$$
 0\longrightarrow K_F\otimes\mathbb F_3
 \longrightarrow \ker(D_F\bmod3)
 \xrightarrow{\ \partial\ } L_F[3]\longrightarrow0.
$$

Take the full board and two subboards, each missing a single cell in row 1, in different columns. Each subboard has four triples, their intersection has two, and the full board has six. At either subboard the groups are $K_F=0,\ L_F=\mathbb Z/3$. At the full board they are $\mathbb Z^2,\mathbb Z/3$, respectively. The maps on $L_F$ to the full board are quotient maps, hence isomorphisms. The two lines $\ker(D_F\bmod3)$ in the full kernel have zero intersection. Any vector common to them would be supported on the two shared triples, whose matrix is injective modulo three by the $t=2$ calculation. The short exact sequence therefore has **no natural section** even on these three objects.

Now suppose natural integral chain endomorphisms, even up to chain homotopy, induced projections onto the old images. Include the selected copy, apply the endomorphisms and project back to the copy. These operations on homology commute with the coefficient sequence because the labelled comparisons are integral chain maps inducing isomorphisms also modulo three. The resulting maps on the left and right terms of the displayed sequence would be zero and identity, respectively. The middle map would factor through the right term and provide a natural section, a contradiction. A natural family of space endomorphisms would induce the same forbidden maps. In particular a natural spatial retraction with a natural inclusion representing the integral old image is impossible. The projections of **triangle.md** commute with homomorphisms between coefficient groups in each degree. Such commutation imposes no requirement to commute with the connecting map between different degrees.

Even a natural map of spaces $s_F:V_F\to X_F$ inducing an integral homology isomorphism onto the prescribed image, without a retraction, would force a section. For $z\in L_F[3]$, include $z$ in the full old image via the chosen terminal copy and take its unique preimage in $\widetilde H_m(V_F;\mathbb Z)$. This preimage is killed by three. Lift it by the coefficient connecting map to $\widetilde H_{m+1}(V_F;\mathbb F_3)$, apply $s_F$, and project to the chosen copy. Two lifts differ by the reduction of an integral class. Its image projects to zero because the integral old image in degree $m+1$ has zero component in this copy. The result is therefore independent of the lift, additive and natural. Its connecting image is $z$, contradicting the same nonsplitting.

## Naturality obstruction and minimum

The source-to-target diagram splits as a direct sum of terminal arrows in homology, also after changing coefficients. If a full retraction exists, including one terminal target and projecting its output to that terminal image gives a retraction for the terminal arrow. This argument does not require the given retraction to preserve the decomposition.

Through length seven the complete triangle board has a left inverse on its whole old source. Every path board maps to that same triangle object. On the old source a simplicial map sending the third tail point to either old point gives a left inverse to completion. Their composite is natural for path-board inclusions.

Beginning at length eight use a no-return $B_1$ and the centre join $g=(2,z)$. Its cycle $\eta=(g-b)(t_4-t_1)$ maps in the two enlargements to $(a-b)w_0$ and $(a-b)(w_1-w_0)$. The upper-boundary computation above gives the two signs. Each branch has just one triple. Completing its tail to a triangle gives one relation with coefficient $-1$ on $(xy-b)w_1$, a new coordinate. Thus the old path coordinates remain a primitive independent family in either branch, also over arbitrary $D$. A nonzero coefficient on $\eta$ forces the same $w_1$ coordinate to be zero and that coefficient, respectively. This is a degree-$n$ obstruction.

I checked the branch selection in the supplied **verify.py**, lines 310–336, 385–392, 429–440 and 860. With row-major bits and tail endpoints $x,y,z$ the branches have masks $161,98$, using edge indices $(0,5,7)$ and $(1,5,6)$. Their union has mask 227. Each of $1x,4y$ conflicts with both $1y,4x$, by row or tail vertex. All 14 legal sets of joins on the union therefore occur on a branch. At length eight the two individual image ranks are 94, the union rank is 92 and the full-board rank is 90. These numerical losses are consistent with equality of the two unions.

For the minimum, no exterior vertex leaves the identity arrow. With one exterior vertex no disjoint pair exists. In $J_a,E$ the homology in the old degree comes from the old state. This also holds for $G,B_k$ since the two-bit restrictions have zero $H_0$. For $A_k$ the relative single-join copies have zero $H_2$ and free $H_1$. At the largest board one may therefore split the integral injection, realize duals by cocycles, and restrict them to every board. Evaluation with coefficients works for every $D$. A tail with just one internal edge has a point as its matching complex and contractible old source.

For edgeless tails in lengths two through ten the manuscript's simultaneous sphere retractions apply. Every discarded integral source sphere remains zero after changing coefficients, by applying the maps $1\mapsto z$ for $z\in D$, and the surviving ones retain left inverses. At length one or from eleven onwards use an $A_0$, after a return at $n-1$ in the latter case. A middle join $g$ splits $\nu-\mu$ as $(\nu-gv)+(gv-\mu)$. A top or bottom join to a second exterior vertex kills the first or second term, respectively. The detectors $-\mu^*$ on the top branch and $\nu^*$ on the bottom branch give value one on the old difference. They vanish on new boundaries because their masks contain both allowed rows on the respective branch. This proves the two-vertex obstruction over every nonzero $D$.

The remaining three-vertex possibilities are precisely $P_3,K_3$. For lengths two through seven the fixed four-cycle obstruction uses $A_{n-1}$ with $p\ge1$. In each branch the relative triple projects by deleting the row-1 join isomorphically onto the row-$2,4$ pair layer, since $A_{n-1}(0)=A_{n-1}(1)$. Earlier layers have zero relative size-three homology. Thus the old injection used there persists over every $D$. The two values of the common class are $-U$ and $U-E$, forcing $E=2U$ on the independent old coordinates $w_0,w_1$. Any nonzero coefficient on $w_0$ contradicts this. This exhausts the cases needed for the minimum.

## Independent finite checks

Use Python 3.9 or newer with assertions enabled. The short run through length ten already covers the first three torsion lengths. The longer runs used here are

~~~sh
python3 -B grid_check.py 13
python3 -B torsion_map.py 12
~~~

The first program builds each column directly by listing edge matchings, with no terminal identities in the construction. It cancels integral unit pairs at equal occupied masks, then adds the exterior graph with exact board labels. It compares the resulting homology and image ranks with a separate path enumeration using the proposed tables. After unit cancellation, a Euclidean Smith calculation gives any remaining elementary divisors. For the image ranks it uses the exact sequence relative to the old subcomplex. It checks that all relative groups are free, so all absolute torsion is in the old image. All $13\cdot2\cdot512=13{,}312$ instances passed. In size $q$ the associated simplicial degree is $q-1$. At $n=8$ the full triangle has free ranks $438,16$ in dimensions $8,9$, respectively, with two order-three factors in dimension 8. The full path has $484,10$ there with the same two factors.

The second program marks only the extra edge $xy$ during cancellation, preserving the map from the path to the triangle. A dependence $Dc=0\bmod3$ among integral boundary columns gives the Bockstein representative $Dc/3\bmod3$ using lifts modulo 9. These representatives span the reduction of the classes killed by 3. Since the integral checks find no factors divisible by 9, the rank of these vectors modulo the target boundaries detects the induced map on the order-three subgroups. On the four boards of masks $255,479,507,511$, source, image and target ranks agree and equal $2,8,18,36,68$ at lengths eight through twelve. Control masks $239,383$ have zero source torsion and can have nonzero triangle torsion. The finite computations concern homology. The arguments for all lengths, compatibility and homotopy type are separate.

I used the supplied verification code only to identify the two branches and how their union was selected. The independent argument does not use the earlier cochains mentioned in line 37 of the minimum-size note. The checks here use no imported project code and do not certify the earlier runtime or test-count claims.
