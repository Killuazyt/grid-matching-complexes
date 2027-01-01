# Referee report on small fixed tails at the right boundary of a three-row grid

## Recommendation

The proposed minimum for a fixed labelled tail, the two three-vertex calculations and the intersection criterion for spatial images are correct. The intersection criterion concerns an inclusion realizing the integral image. It also characterizes existence with a retraction for the triangle. For the path an extra condition is essential. I give a test for this additional condition on **every selected subposet** in the accompanying manuscript fragment [selected-path.tex](selected-path.tex).

The exact minimum number of vertices, including isolated vertices, of a fixed finite simple tail preventing a retraction of the graded image is
$$
 m_D(n)=
 \begin{cases}
  2&n=1\text{ or }n\ge11,\\
  4&2\le n\le7,\\
  3&8\le n\le10 .
 \end{cases}
$$
Here $D$ is any nonzero abelian group. The only arrows are inclusions of joining boards. The obstructed degree can depend on the length. This minimum should be distinguished from a minimum for changing the tail edges, or for a single fixed homological degree.

The following formulations prevent potential overstatements.

* Take the actual image from the empty board throughout, even if the empty board is omitted from the selected family. A left inverse on the original source additionally requires injectivity.
* Use naturality in the based homotopy category for the spatial claims. The proof does not require a strict space diagram of retractions. A graded homological projection commuting with changes of the coefficient group need not commute with a coefficient connecting map.
* The adjacent-degree statements are per terminal copy. At length 11 the empty board forces cells in dimension 11 and a triple label forces two cells in dimension 13. Already at length 18 the full triangle has homology in three dimensions.
* Exact cell counts by label are for models on the full Boolean label lattice. If one retains only selected boards, one cannot assume every omitted proper sublevel is still detectable.
* In the small path fork the two subcomplexes have union equal to the complex of the union board. Every added outer join on one side conflicts with each added outer join on the other.

## Dependencies and conventions

Write $X_F(H)=\mathcal M(G_n\sqcup H+F)$, with $G_n=P_3\square P_n$, and use row bits $1,2,4$. The arguments use the manuscript's labelled decomposition of augmented grid chains, its extension by exterior matchings and, for $n\ge4$, the level equivalences and space extension. The chain decomposition must transport the **arrow** from the empty board for every $n$. A table of abstract target groups would not suffice. In particular, one may include a specific enlarged terminal copy, apply a proposed retraction and project to that copy's actual image. This works without assuming that the retraction preserves copies.

For a path with $j$ positive returns, normalized size $i$ contributes in simplicial dimension $n+j-a(W)+i-1$, with $a(W)=1$ on $A_k,B_k,D,G$ and zero elsewhere. Reflections act on row bits. State facts below are the inputs from the labelled transition and restriction calculations. The finite checks at the end use raw grid adjacency in place of those inputs.

## A short calculation of both images

Filter by the set of joining edges, ordering the exterior factors first. Write $a=zx,\ b=zy$ for the path with centre $z$, adding $c=xy$ for the triangle. At a fixed matching of joins the exact quotient is the tensor product of the residual tail chains and the permitted grid level, shifted by the number of joins. It has free homology. The nonzero possibilities on a terminal $W$ are

| Label | Homology before the grid translation |
|---|---|
| Empty | $V\otimes H(W)$ raised by one, with $V$ the kernel of the sum on the tail edges |
| Path centre $g_r=(r,z)$ | $H(W(7-r))$ raised by one |
| Pair leaving row $i$ unused | $H(W(i))$ raised by two |
| Triple | $H(W(0))$ raised by three |

A triangle singleton or path leaf singleton leaves a point factor. For a path centre, $u\mapsto(g_r-b)u$ gives a section with the suspension sign. Thus through the one-join stage the old group and the indicated centre groups form a direct sum.

At the singleton levels use the cumulative $a_i$ in $B_k$. The residue-one $\gamma_1$ has mask 5 and gives no singleton filling. The zero-mask vertices and available rows for filling them are exactly those in the high-degree table for independent exterior vertices. In $A_k$ none are filled, in $D$ only row 4 is available and in $G$ rows 1 and 2 are available. In $B_k$ all rows are available except at $v_0$ in residue zero where row 2 is absent. The extra $A_k$ vertex at mask 2 in residue one contributes only to pairs leaving row 2. The coloured states have no triple vertices.

Modulo the one-join stage a pair contributes one coordinate for each unfilled vertex in its singleton level. Each triple-vertex column maps by the alternating sum to the unfilled faces. A pair in the full three-by-three board has **one possible completion**, so each nonzero such column has a private unit entry. This proves freeness of the pair quotient, and identifies its upper homology with the all-filled columns. Those columns occur only in $B_k$.

For the triangle one can do this simultaneously with all old terms. For a pair $f,h$ over $v=\partial t$, write $q_e$ for the tail edge disjoint from $e$. The lift
$$
 Z(f,h,t)=fhv+q_f f v-q_h h v+(q_h-q_f)t
$$
is a cycle. The first three terms have boundary $(q_h-q_f)v$. For a singleton filling $t_i$ compatible with the pair, $Z(f,h,t_i)$ bounds $fh t_i+q_f f t_i-q_h h t_i$. The alternating sum of the three lifts with the same whole-state $t$ is $\partial(fghv)$. Replacing the filled faces leaves their old terms. On every column with an unfilled face add its signed old term to one such pair generator, chosen once in row order on the full board. The change and its inverse are available already at the pair label. This is the key naturality step. It uses no division.

The resulting triangle complex is the sum of the old presentation and an unfilled-pair block. Project to the cokernel of the old presentation in size two and take zero in size three, even when that presentation has nonzero kernel. For $J_u,E$ use the whole size-one group. These retractions commute with all board inclusions, all coefficient homomorphisms and permutations of the tail. One can lift the chosen representatives linearly in the tail differences. The comparison is a homology isomorphism on each exact layer, which consists of free homology and contractible unit pairs. Thus it remains a comparison after tensoring with $D$.

In the path the lower connecting map from pairs to the one-join stage sends $fhv$ to $hv-fv$. A leaf join on the cycle can be replaced by its opposite tail edge. A pair contains at most one centre join. Since $H_0(W)=0$ for states admitting pairs, the resulting coordinate is zero or a signed centre class. In $A_k$ only the middle-centre $v_0$ in residue zero can occur and it is hit exactly when there is an outer leaf join. In $C_k$ the hit coordinates are precisely the components of the subpath avoiding the centre row with a complementary leaf join at some vertex. In $C_0$ a row-4 centre contributes a coordinate but there are no pairs. In $G,B_k,D$ the two-bit levels have zero $H_0$. This verifies primitivity of the lower image and the free complementary ranks in the path calculation. A global deletion of every partially filled path column at its unfilled pair label would be invalid. The missing centre can occur in its boundary. The accompanying proof treats this case separately.

### The common upper matrix

At a fully filled vertex take $t_1=a_i,\ t_2=\beta_i,\ t_4=\gamma_{i+1}$. Set $s=\lfloor(2k+2)/3\rfloor$ and number the old generators consecutively from $w_0$ to $w_s$, increasing the indices by one in residue two. The successive classes are $w_{j-1}=[t_2-t_1]$ and $w_j=[t_4-t_1]$. The signed calculation is
$$
 \partial(fghv-fg t_4+fh t_2-gh t_1)
 = f(t_4-t_2)-g(t_4-t_1)+h(t_2-t_1).
$$
Each coefficient is a cycle in the appropriate two-bit level. In the triangle the resulting column is
$$
 (q_h-q_f) w_{j-1}+(q_f-q_g)w_j .
$$
For the path, substitute $b+(g_r-b)$ for the centre join. At the first orientation, its own summand gives $s$ primitive independent pivots, respectively consecutive differences, negative right endpoints or left endpoints for rows $1,2,4$. The exceptional initial generator of residue two is absent from the middle-row restriction and is never needed for these pivots. Differences of the two orientations at the same centre give
$$
 \lambda_{1j}=w_{j-1}+w_j,\qquad
 \lambda_{2j}=2w_{j-1}-w_j,\qquad
 \lambda_{4j}=2w_j-w_{j-1}.
$$
Here the old path factor $a-b$ is suppressed. The first vector is the sum of the other two.

Let $t$ count the triples and $d$ the centre rows with both orientations. The following old groups result when $s>0$.

| Tail | Board condition | Old group of this copy |
|---|---|---|
| Path | $d=0,1,\ge2$ | $\mathbb Z^{s+1},\ \mathbb Z,\ \mathbb Z/3$, respectively |
| Triangle | $t=0,1,2$ | $\mathbb Z^{2s+2},\ \mathbb Z^{s+2},\ \mathbb Z^2$, respectively |
| Triangle | $t=3,\ s=1$ | $\mathbb Z$ |
| Triangle | $t=3,\ s\ge2$ or $t=4,6$ | $\mathbb Z/3$ |

For $s=0$ the groups are $\mathbb Z,\mathbb Z^2$, respectively. The path top rank is $sd-(s+1)+\operatorname{rank}I$. The triangle top rank is $st-2(s+1)+\operatorname{rank}I$. Here $I$ denotes the old group in the corresponding row. These ranks vanish whenever the bottom group is torsion free.

For the path a single row of relations eliminates in one direction by unit pivots. Two imply $w_j=-w_{j-1}$ and $3w_{j-1}=0$, with the alternating assignment modulo three giving exact order. For the triangle choose a triple as the identity and set $X=q_h-q_f,\ Y=q_f-q_g$. Eliminate $Y_j=-X_{j-1}$, putting $X_{-1}=-Y_0$. The extra even permutations give $X_j+X_{j-2}=X_{j-1}$. The three transpositions respectively give
$$
 X_j=2X_{j-1},\qquad X_{j-2}=2X_{j-1},\qquad X_j=X_{j-2}.
$$
One equation family leaves two free generators. At three triples the unique minority parity can be chosen as identity since three permutations of the same parity cover the whole board. Any two transpositions imply $X_j=X_{j-2}=2X_{j-1}$. At the second index this imposes $3X_0=0$. At four or six triples an extra even equation imposes this already at the first index. The assignment $X_i\mapsto(-1)^i\bmod 3$ proves exactness.

The integral cokernel of the inclusion of the old image in total homology is free in both cases. By the universal coefficient sequence and freeness of the old source, the actual image with coefficients is $I\otimes D$. A cyclic factor of order three gives $D/3D$ in the old degree and contributes $D[3]$ one degree higher in total homology. The latter is outside this copy's old image. A unit relation detects failure of injectivity with every nonzero $D$, including when $D/3D=0$.

The first affected $B_1$ occurs at length eight and a no-return copy occurs thereafter by exiting $A_{n-7}$ to $J_3$. Likewise $B_2$ occurs from length nine onward. Thus the old map is injective precisely for $n\le7$ or $t=0$ in the triangle, and for $n\le7$ or $d=0$ in the path.

If $d\ge2$, all six leaf joins and at least two centre joins are present. There are four boards of this type. Completing the path to a triangle is an isomorphism on integral torsion on each of them. Indeed the map on an old generator is induced by the empty-board inclusion. In the triangle quotient $Y_j$ has the same alternating value as $X_j$. The difference $a-b$ is one of $\pm X,\pm Y,\pm(X+Y)$, all nonzero modulo three under this assignment. The check is per terminal copy and is natural. An eight-cell board missing a leaf join instead has $t=4,d=1$.

Write $S=(x+x^2)/((1-x)(1-x^3))$ and $U$ for the first-return series. Where torsion occurs, its multiplicity in dimension $n+j$ is
$$
 [x^n]U^j\,\frac{2x^{7+e}S}{(1-x-x^3)(1-x)} ,
$$
with $e=1$ for the triangle at $t=3$ and $e=0$ otherwise. The factors after the last return are $2x^2S,\ x^3/(1-x-x^3),\ x,\ x^{1+e}/(1-x)$. This also checks the first length $8+10j+e$ and multiplicity $2^{j+1}$.

## Spatial images on arbitrary selected boards

For either fixed tail and $\mathcal P$ any set of boards ordered by inclusion, a spatial image is a functor with a natural map to $X_F$ inducing an integral homology isomorphism onto the prescribed old image. For every positive $s$ occurring in $B_k$, take the boards in $\mathcal P$ with torsion in that copy. Their thresholds are
$$
 K_3:\quad t\ge4\ (s=1),\quad t\ge3\ (s\ge2),
 \qquad P_3:\quad d\ge2 .
$$
In each connected component of the undirected comparability graph of this upper subset, the intersection of all its boards must meet the same threshold. This condition is necessary and sufficient. The intersection need not itself be selected.

**Necessity.** Fix the affected block $Y_F$ in dimensions $m,m+1$. At a torsion board its lower torsion $L_F$ is the cyclic old group of order three. Put $K_F=H_{m+1}(Y_F;\mathbb Z)$. Inclusions between torsion boards identify the old cyclic groups via the common old lattice. The coefficient sequence gives
$$
 0\longrightarrow K_F/3K_F
 \longrightarrow H_{m+1}(Y_F;\mathbb F_3)
 \xrightarrow{\partial}L_F\longrightarrow0 .
$$
A natural inclusion realizing the image would give a section. Lift the chosen old torsion generator supported in this copy to the unique integral preimage in the putative image model. It is killed by three. Lift through the model's coefficient connecting map, apply the proposed inclusion modulo three and project to $Y_F$. The result is independent of the lift since any difference reduces an integral upper class, whose image has zero projection in this copy. The resulting section is additive and natural. Equally, an integral chain endomorphism inducing the prescribed projected image, natural even up to chain homotopy, would be zero at the left and identity at the right after inclusion and projection of the block. Its middle map would give the same kind of section.

In the reduced block the upper mod-three group is literally a kernel on triple symbols. This description can also be read from the exact sequence of the one-join stage, since the latter has zero upper homology. Each partial column is excluded by its private pair coordinate. Board arrows are coordinate inclusions. A section would therefore give one vector on the entire connected component, supported on triples common to every board. That vector is already a cycle on the intersection because the matrix on present columns restricts there. Below threshold the intersection has torsion-free bottom homology, so its coefficient connecting map vanishes. Naturality to any selected board contradicts the prescribed generator.

**Sufficiency.** For $n\ge8$ the enlarged $B_k$ blocks are simply connected, with homology in $m,m+1$ and free upper group. Pointwise they split as wedges of spheres and degree-three Moore spaces. Indeed Hurewicz represents the bottom generators, extends each order-three representative across its Moore cell, and relative Hurewicz in the mapping cylinder lifts a basis of the free top group to spheres. The combined map is a homological Whitehead equivalence.

At a free board the whole block is a wedge of $m$-spheres by the rank formulas. Use a wedge representing just its old group. At a torsion component choose one Moore representative in the intersection and push it to every member, using identity transitions on this Moore model. Across arrows from free objects all required maps out of bottom spheres are determined by their homology maps by Hurewicz. There is no arrow from a torsion object back to a free object. The other terminals have constant injective old sources or zero old groups and can use their actual old representatives.

For a retraction it suffices in addition to have a natural **integral graded** retraction on the selected family. The triangle has one from the pair change above. For the path use the integral choices in [selected-path.tex](selected-path.tex). In either case the chosen projections on torsion objects are restrictions of a projection at the full board. In the path this follows since all $\lambda_{rj}$ vanish there and the adjusted unused coordinates map to zero. Realize that projection to a Moore space by the individual wedge decomposition. Pull it back to the component and correct the common composite with the propagated Moore inclusion by its homotopy inverse. From free blocks the two identities follow by Hurewicz. This proof uses the terminal space extension and pointwise types only, with no requirement of functorial Smith bases. On the other nonzero terminals a left inverse at the full board suffices. Project to the spheres in the old dimension and prescribe the dual degrees. The composite from the old spheres is then determined by these degrees.

### Small witnesses and sharp sizes

For the **spatial inclusion alone**, every failure for either tail already occurs on three selected objects $F,G\subset H$. For the triangle at $s=1$ the torsion boards are the full board and its nine single-cell deletions. Two different deletions below the full board have intersection below threshold. The path has the identical argument with just the three centre-cell deletions. For the triangle when $s\ge2$ occurs, $s=1$ occurs as well. If the full board belongs to the family, first rule out two selected single-cell deletions by that first test. Any selected three-triple board then needs its three triples present at every selected torsion board, or else there is a bad pair below the full board. If the full board is absent, the four-triple boards are maximal. Along a comparability path, consecutive three-triple boards meeting under the same four-triple upper board must have identical triples or witness failure there. Thus the three triples persist throughout each such component. This proves the three-object assertion.

No one- or two-object obstruction is possible. In fact chains always pass the spatial and graded tests for both tails. On a chain the torsion segment has a first object. At a fixed centre, marked orientations cannot change along comparable boards without that centre becoming doubled, and once a different row is doubled it persists. This also verifies the graph test on a chain.

On the principal ideal of an upper board $H$ the triangle's spatial criterion is that $H$ be proper at $n=8$, or $t(H)\le3$ at $n\ge9$. For the latter failure, delete another cell in a different row and column from the one missing at a four-triple board, in two different ways. Each resulting board has three triples and their common triples number at most two. The smallest upper sizes are therefore nine and eight. For the path the spatial inclusion alone on the ideal requires a proper upper board when $n\ge8$. A retraction additionally requires $d(H)=0$. The smallest union supporting the graded obstruction has five joins.

A different phenomenon occurs for the path **graded retraction** on arbitrary selected boards. In row-major bit order with columns $x,y,z$, the five boards
$$
 161\ \longleftarrow\ 33\ \longrightarrow\ 35\
      \longleftarrow\ 34\ \longrightarrow\ 98
$$
all have $d=0$. At the middle centre the endpoints have opposite colours and the three interior boards have none. Deleting any object restores a retraction. Thus testing only three-object subdiagrams would miss this failure. A coefficient-sensitive fork is $252\subset253,254$, where the single doubled row is 1 throughout. The two colours at the row-2 centre conflict exactly when $3D\ne0$.

## Sharp cell counts and what restriction preserves

A model labelled on the full Boolean lattice has sublevels $X_F$, with each cell present precisely above its smallest label. Put $X_{<F}=\bigcup_{E\subsetneq F} X_E$, using the basepoint for $F=\varnothing$. Level equivalences preserve $H_q(X_F,X_{<F})$. Indeed intersections of sublevels are sublevels at meets, and induction by finite CW gluing gives the equivalence on the union. Since a cell of exact label $F$ contributes one relative chain generator, these relative ranks bound each cell count separately.

For a nonempty matching $F$ of size $r$, write $L_F$ for the matching complex of the fixed graph with all vertices covered by $F$ deleted. The new simplices give
$$
 H_q(X_F,X_{<F})=\widetilde H_{q-r}(L_F).
$$
This follows by removing $F$ from every surviving face and using the augmented differential. In particular the empty residual complex has augmented degree $-1$. For a nonmatching $F$ no cell is needed. If $\beta_i$ denotes augmented Betti number and $M_n(U)$ denotes the level of allowed last-column masks contained in $U$, the nonzero possibilities are

| Label | Number of nonbasepoint $q$-cells |
|---|---|
| Empty | $(|E(H)|-1)\beta_{q-1}(M_n)$ |
| Path centre singleton in row $r$ | $\beta_{q-1}(M_n(7-r))$ |
| Pair leaving row $i$ | $\beta_{q-2}(M_n(i))$ |
| Triple | $\beta_{q-3}(M_n(0))$ |

To attain the bounds use the cone description of the new piece $\Delta(F)*L_F$, attached along $\partial\Delta(F)*L_F$. The cone point can be the barycentre of $\Delta(F)$. Start with a smallest wedge for the empty board. Inductively the comparison on the union of proper sublevels is an equivalence. Choose a wedge of spheres equivalent to the attaching space, transport its map to that union through a homotopy inverse, and attach a disk over each sphere. Extend the comparison using the chosen homotopy on a collar and the cone map on the remaining disk. The model by individual disks has the homotopy type of the cone attachment because collapsing the radial tree over the common wedge point gives the same reduced cone. Empty attaching spaces add a vertex and $S^0$ adds an interval with its two endpoints treated separately. Make each choice at the exact label and use it unchanged on larger boards.

The needed grid restrictions for $n\ge4$ are wedges of spheres by the level equivalences and the free adjacent-degree restriction homology on each simply connected terminal. For $n=3$ the one-bit restriction adds a cone on a tree to $M_2$. A two-bit restriction is simply connected by the two-column loop calculation. The two outer horizontals kill both free loops, or an adjacent pair is followed by a vertical coning off $M_2$, which still surjects on fundamental groups. For $n=2$ the possibly disconnected zero- and one-bit restrictions have contractible components and occur after at least one suspension in the attaching space. At $n=1$ the two old graphs are $K_{2,2}$ and $K_{2,3}$, with an extra vertex only at the middle path centre label. All other attaching spaces in this case are empty, spheres or contractible.

Thus the sharp ranges of nonbasepoint dimensions on the full lattices are
$$
 K_3:\ [n,\ n+1+\lfloor(n-1)/10\rfloor],\qquad
 P_3:\ [n-\mathbf 1_{n\equiv1\pmod3},\ n+1+\lfloor(n-1)/10\rfloor].
$$
The extra path cell comes from the middle centre in the no-return $A_{n-1}$ when $3\mid n-1$. For $n\ge2$ a triple forces the top endpoint by the support of $M_{n-1}$. The return count bounds all other labels, since a path of length $10j$ making $j$ returns ends at $J_7$. The direct one-column count gives the same endpoints. These bounds need **not** be minimal after deleting labels. For example, on just the full triangle board at $n=1$ the six triple disks are unnecessary. A graph with fourteen loops suffices.

## The fixed-tail minimum and small lengths

At one column the six-vertex graphs for the path and triangle have matching complexes in which every triangular face has a private edge. Pointwise collapses give graphs. The path may have one extra isolated middle-centre vertex. A simultaneous retraction at this length is easy on the full triangle. Send a join to its opposite tail edge, send a disjoint pair of joins along the path between their images through one fixed grid point, and fill each triple in that tree. On the one-join pieces this vertex rule is simplicial and fixes the old graph. The path uses completion followed by folding the third old tail point.

At two and three columns the old grid is connected. Joining it with two or three tail points gives a simply connected space. A singleton cone has contractible base except possibly for a path centre. The latter bases at two columns are the three trees of the manuscript. At three columns each contains the connected two-column complex, and every additional grid edge is disjoint from a left-column vertical. A pair attaches along a suspension of a nonempty complex and a triple along a join with a circle. All these attaching spaces are connected, so van Kampen applies. The rank calculation gives only free homology in dimension $n$ in these two lengths.

Through length seven the full triangle has a left inverse on its whole old source. For $n\ge2$ in this range both spaces are wedges of $n$-spheres, so the integral splitting is realized by degrees. For the path use completion to that fixed full triangle followed by the old fold. This supplies compatible left inverses. Starting at length eight use a no-return $B_1$ and $g=(2,z)$. The class $(g-b)(t_4-t_1)$ maps to $(a-b)w_0$ and $(a-b)(w_1-w_0)$ when one adds outer joins to $x,y$ in opposite orders. Each branch has just one triple, so the path old source injects at both. A nonzero coefficient would give two different values of the same $w_1$ coordinate. The obstruction is in dimension $n$.

For the lower bounds, zero exterior vertices give an identity. With one vertex no disjoint pair is possible. In the old degree of $J_u,E,G,B_k$ all homology comes from the old group. In $A_k$ the relative one-join layer has zero size-two homology and free size-one homology. Split the integral injection at the largest board using dual cocycles and restrict to all smaller boards. This works with arbitrary coefficients. The other states have zero old homology. Any tail with exactly one edge has contractible old source.

For edgeless tails in lengths two through ten the manuscript's theorem on varying images gives simultaneous retractions. A discarded integral sphere stays zero over any $D$ by naturality for every coefficient homomorphism $1\mapsto z'$, and the retained ones have left inverses. For $n=1$ or $n\ge11$ use $A_0$, initially or after a return at $n-1$. A middle join $g$ gives $\nu-\mu=(\nu-gv)+(gv-\mu)$. An outer join to a second vertex kills one term on each branch, and the old difference has a unit detector on both. These are the two-vertex examples.

The only remaining three-vertex tails are the path and triangle. The four-cycle gives the upper bound for lengths two through seven. In $A_{n-1}$ the single and pair layers have no relative size-three homology and the triple projects isomorphically to the pair on rows $2,4$, since $A_k(0)=A_k(1)$. The old injection therefore holds after first taking coefficients in $D$. The two prescribed values on the branches force $w_0=2w_1$ on independent old coordinates with any nonzero coefficient. This completes the minimum argument.

## Other diagram categories

The one-edge enlargement argument with the joining edges fixed is valid as stated in degree $n$. In the four-vertex construction the two terms with joins and the join-pair correction have boundary $(\nu-\mu)v$. The two maximal matchings use a common alternating grid face ending in $\mu$. In the three-vertex construction both paths $P,Q$ have boundary $\beta-\alpha$, so the two residual terms involving $h_1,h_2$ cancel the boundary of $h_1h_2(\beta-\alpha)$. The triple $\mu\alpha\gamma$ leaves just $L_4,C_1,R_4$ unused in its three columns and extends alternately to the left. The two coordinate cochains on $aM,dM$ have equal signs on the common grid factor. Their sum vanishes on the lower old image and detects the enlarged old class. For the lower bound at lengths one and two, extraction of the factor $e$ is a chain map with suspension sign. The only permitted joins remaining after $e$ use the unique opposite vertex. The common reference edge makes the projections commute across the arrow. Thus this single-arrow minimum is four at lengths one and two, and three thereafter.

Adding tail automorphisms is a separate change. The triangle construction commutes with those permutations. For the path the one-centre $J_3$ test from length three gives $2R=\mathrm{id}_D$ under leaf exchange, equivalent to invertibility of multiplication by two. Averaging suffices when two is invertible through length seven. At length two the unfilled pair quotient has a basis of free orbits under leaf exchange after eliminating one pair per triple in row order. These provide equivariant lifts. At length one the old-graph rule for the path uses the opposite tail edge at a leaf join, the compatible vertical at an outer centre, and a fixed vertical at the middle centre. A leaf pair runs through the grid image of its hypothetical completing centre. Every triple boundary then lies in a tree. This confirms the exceptional short lengths without extending the fixed-tail minimum to a different category.

## Independent checks

Run the following commands with assertions enabled in this directory.

~~~sh
python3 -B direct_grid.py 12 9
python3 -B selected_boards.py
python3 -B arrows.py
~~~

The first program starts with all rows blocked at a fictitious initial boundary, appends actual horizontal and vertical grid matchings and cancels integral unit pairs only at equal occupied masks. It then appends the exterior matchings and cancels only at equal joining labels. It checks the differential and labels, absolute and relative integer groups, the injectivity criterion and the torsion series. It covers both tails on all 512 boards for lengths one through nine and 51 boards each at lengths ten through twelve. This is 9,522 fixed-tail instances. The per-board homology computations use unit elimination and Euclidean integer diagonalization. The resulting full-board data are below, with the two free ranks in dimensions $n,n+1$ and the number of order-three factors in dimension $n$.

| $n$ | Triangle | Path | Order-three factors for each |
|---|---|---|---|
| 7 | 278, 0 | 294, 0 | 0 |
| 8 | 438, 16 | 484, 10 | 2 |
| 9 | 662, 84 | 761, 54 | 8 |
| 10 | 1010, 264 | 1206, 174 | 18 |
| 11 | 1526, 752 | 1892, 510 | 36 |
| 12 | 2270, 1980 | 2907, 1386 | 68 |

At length eight the old path source has rank 94. The two forcing branches have image rank 94, their union rank 92 and the full board rank 90. The latter also has the two old torsion factors.

The second program enumerates the 724,260 forks with one lower object and two incomparable upper boards. It compresses them by the local data for each centre row and solves the corresponding independent linear systems over $\mathbb F_2,\mathbb F_3,\mathbb F_5$ for $1\le s\le4$. It also checks selected multi-object families. The systems take their coefficients from the three terms of the signed triple boundary. The row counts for $d=0,1,2,3$ are $469,39,3,1$, and the counts for $t=0,1,2,3,4,6$ are $265,150,69,18,9,1$. The saved runs are [direct_run.txt](direct_run.txt) and [selected_run.txt](selected_run.txt). The tests concern finite algebraic calculations. The naturality, realization and all-length assertions use the arguments above.


The third program checks maps on the raw labelled grid chains. It retains the edge $xy$ as an extra label and computes Bockstein images by lifting dependencies modulo three to boundaries modulo nine and dividing by three. The integer calculations exclude order-nine factors. The ranks on source, image and target agree on the four double-centre boards and equal $2,8,18,36$ at lengths eight through eleven. In length eight the two three-object spatial obstructions each give ranks $2,2,0$ for the images of the two upper-cycle spaces and of their common support after applying the Bockstein into the largest board. In length nine the same check on the triangle boards $494,478\subset510$ gives $2,2,0$. At length eleven each of the six exact triple labels has rank two in dimension 13 for each tail.

For an independent check of the selected path examples, the third program computes the colimit of the actual degree-eight homology diagram over each of the three fields above. In these examples the old maps identify a common quotient on each connected component. Its map to the colimit must be injective for a natural retraction, and over a field this suffices by extending linear functionals. The three-object fork with common board 32 and the five-object example both lose two ranks from 94. Every one-object deletion of the five-object example restores injectivity on each component. On $252\subset253,254$ the retained ranks are $90,92,90$ out of 92 over the fields of orders $2,3,5$, respectively. The captured output is [arrows_run.txt](arrows_run.txt).
