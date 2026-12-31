# Referee report on the topological classification of three-row grid matching complexes

## Assessment and scope

**Recommendation on the topology.** I found no error affecting the counterexample, its threshold, the passage from the labelled chain equivalences to the homotopy classification, or the wedge summand for arbitrary attachments. The minor clarifications below would make the proof easier to audit. None changes the statements.

My assessment of the general classification and the general attachment theorem takes the **integral labelled chain homotopy equivalences** of Proposition 4.1 as an algebraic input. I checked the state models, the degrees and ordinary homology used in the realization step, the direction of the chain maps required, and the generating functions used for the topological conclusions. This report does not certify every basis transformation in the proof of Proposition 4.1. The direct counterexample and the separate finite verification of the entire homotopy type through ten columns are independent of that input.

Line numbers below count physical lines of the TeX sources. The finite tests are new calculations using only the definitions and the displayed data. They do not certify any particular implementation, external certificate, repository revision or formal proof.

## 1. The question and the signed obstruction

**`introduction.tex` 3–31, 33–74, 111–118. Pass.** The underlying graph, adjacency, face convention and dimension agree with the definitions of Chauhan, Sharma and Shukla, including the use of vertices to measure path length. Their Conjecture 4.1 concerns all positive lengths and requires a wedge exclusively in degree $n-1$. Their Theorems 1.2 and 1.3 and Corollary 1.4 have the ranges quoted here. Their Table 1 reports integral calculations ending at nine. For $n\ge3$, simple connectivity and concentration of free reduced homology in a single positive degree suffice by Hurewicz and homological Whitehead. The higher sphere at ten contradicts the conjecture while respecting the earlier connectivity and top-homology bounds. In particular the top simplicial dimension at ten is 14. The high class in dimension 10 is below it. See [CSS, pp. 1–3 and 22](https://arxiv.org/pdf/2609.27366v1).

**`signed.tex` 4–32. Pass.** The empty matching contributes $-1$ to reduced Euler characteristic. Charging a negative sign at the start of every horizontal edge counts it exactly once. Two candidate vertical edges use the middle vertex, which accounts for the subtraction of each allowed singleton choice and the absence of a product term. The initial and terminal masks are both empty. These facts give the stated normalized sign, including the formal constant at length zero.

**`signed.tex` 34–64, 73–75 and `introduction.tex` 76–90. Pass.** Summing the columns of the eight-mask operator over each old orbit for a fixed new representative reproduces the six rows printed. No multiplicity belongs on the new representative. As an elimination check, write $f,u,v,w,z,r$ for the components of $(I-xB)^{-1}e$. Then

$$
 w=-x(f+u),\qquad z=-x(f+v),\qquad r=xf,
$$

and

$$
 (1-x+x^2)u-xv=-x^2f,\qquad
 -2xu+(1+x^2)v=(x-x^2)f.
$$

The determinant of this last system is $L=(1-x)(1-x^3)$. Substitution in the first row gives the displayed denominator and numerator. Independent recursion at a graph vertex gives $a_{10}=271$, $a_{16}=1369$, $a_{17}=-320$, and positive values at every smaller length. This sign proof cannot establish the threshold ten.

## 2. The embedded spheres and the first failure

**`witness.tex` 3–30. Pass.** Two incident edges in a simple graph use three vertices. In an induced matching in the line graph these triples are mutually disjoint, giving the claimed limit for the cross-polytope construction. For the new construction every listed triangle avoids consecutive indices modulo eight. The $E_j$ run through $0,2,4,6$ and the $O_j$ through $5,7,1,3$. For the odd starting index $i=2j+5$, the third index $i+5$ is $2j+2$, as required. The even cap has diagonal $04$ and the odd cap has diagonal $15$. The resulting antiprism boundary with triangulated caps is a sphere. It is permissible to omit the tetrahedra in the ambient matching complex. The cited precedent concerns maximal-simplex detection, tiled cycles and an ordering criterion for induced matchings. The current proof supplies its own generalization to these different subcomplexes. See [Adamaszek, Lemma 2.2 and Propositions 3.1 and 4.3](https://arxiv.org/pdf/1109.4914v2).

**`witness.tex` 32–88. Pass.** Reading the solid paths directly from the drawing instructions gives three cycles and two three-vertex paths. Their vertex sets partition the thirty vertices. With edge zero joining the first two entries, the marked edges and complementary vertices are as follows.

| Piece | Marked edges | Uncovered grid vertices |
|---|---|---|
| First cycle | $b_2b_3,a_1a_2,c_1c_2$ | $b_1,c_3$ |
| Second cycle | $b_5b_6,b_4c_4,c_6c_7$ | $c_5,b_7$ |
| Third cycle | $c_9c_{10},b_{10}a_{10},b_8b_9$ | $a_9,c_8$ |
| Top paths | $a_4a_5,a_7a_8$ | $a_3,a_6$ |

All eleven edges and the eight open circles agree with the figure. The uncovered set is independent even across the boundaries of these five pieces. This last check matters because the union of the pieces need not be an induced subgraph. The join sits simplicially inside the matching complex and has dimension $3\cdot3+2\cdot1-1=10$. The reflected marker has the same maximality. The private edges $b_4c_4$ and $b_4a_4$ exclude the opposite sphere. Hence the two facet evaluations are integral cocycles and pair diagonally with unit diagonal entries. This gives a split copy of $\mathbb Z^2$ in degree ten without any rank formula.

**`witness.tex` 90–104. Pass.** In either sign the available vertices on the left boundary consist solely of its middle vertex, and there are none on the right. A single column has one free outer vertex. Alternating its row in every run handles the one seam where a collision could occur. Any two distinct words of the same total width first differ at an aligned piece boundary. Neither can be a strict prefix. Against a single column the large piece has a marked horizontal crossing its first cut, which the other sphere cannot use. Against the opposite sign the private edge suffices. This proves the exclusion in the direction needed for deletion, even across different face dimensions.

**`witness.tex` 106–117. Pass.** Earlier deletions remove no faces of the currently needed sphere. Within that sphere the complement of an interior point retracts onto the complement of the open facet by a radial deformation fixing its boundary. This proves contractibility of the punctured subcomplex. Each attaching map is null in the deletion, so restoring the facet splits off its sphere by homotopy invariance of attachment along a CW pair. The one-skeleton stays connected since incident grid edges cover only three vertices and at least one of four pairwise disjoint edges misses them. All deleted dimensions are at least two. Restoring in reverse order therefore yields a single wedge decomposition. Choosing $j$ large letters among $n-9j$ letters with two choices of sign gives $2^j\binom{n-9j}{j}$. This proves failure for every $n\ge10$, independently of the algebraic classification. The relevant attachment fact is [Hatcher, Proposition 0.18](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=25).

**Failure tests.** Marking the left edge of the first top path would free $a_5$ immediately next to the free $a_6$ of the second path, so the face would no longer be maximal. Leaving the same outer vertex free on adjacent single columns would also violate maximality. Both errors are absent. A nonsingular evaluation matrix alone would establish homological independence. The punctured-sphere and ordered-restoration argument supplies the extra homotopy information.

## 3. The finite CW certificate through ten

**`verification.tex` 82–106. Pass, with a minor clarification on disconnected models.** A live set with an edge disjoint from every other edge has a cone vertex. In every remaining nonempty case deletion leaves a nonempty complex. The original union is a homotopy pushout since the link inclusions are simplicial cofibrations. Transport the attaching map to the chosen models and use cellular approximation. For a nonempty link the image of the chosen link vertex is some vertex of the deletion. Its cone arc is a contractible subcomplex meeting the deletion only in that image. After collapse one retains the deletion and one raised cell per other link cell. No assumption of connectedness is needed. An empty link adds an isolated vertex, in agreement with the formal convention $zU(\varnothing)=z$. One could emphasize that the selected vertex may map to a component different from the component of the distinguished deletion vertex. No pointed representative of this attaching map is required.

I obtained an independent finite witness by ordering grid edges column by column, considering the first four and last four remaining edges as possible pivots, and using the signed count to prune a search for a two-degree model. A separate traversal verifies every chosen deletion and link from actual pairs of grid vertices and computes $U$ without the pruning rule or any target coefficients. At length ten the resulting derivation uses 402 distinct internal nodes. The outputs for $1\le n\le9$ are $a_nz^n$ with coefficients $1,2,5,9,16,31,55,94,163$. At ten the output is

$$
 273z^{10}+2z^{11}.
$$

The preceding marker argument gives a rank-two subgroup of homology in dimension ten. The model has precisely two ten-cells and no higher cells, so its cellular boundary from degree ten must be zero over $\mathbb Z$. The nine-skeleton is a wedge of nine-spheres. Hurewicz identifies its ninth homotopy group with its ninth homology group, making both attaching maps null. Consequently the full homotopy type at ten and the least failure follow without Proposition 4.1. This verifies the mathematical assertion by a new derivation, without comparing deletion choices with those of the cited implementation.

## 4. The labelled realization lemma

**`geometry.tex` 3–39. Pass.** The category consists of spaces with a single base zero-cell and no one-cells. The condition on attaching maps is stronger than requiring the cellular differential to preserve the filtration. It makes each principal sublevel an actual CW subcomplex. The resulting maps of sublevels must be restrictions of a single based map. The paper uses the cellular-diagram literature for context only. With the opposite indexing poset if necessary, a cell born at one label contributes one generator at every larger level, consistent with [Filakovský and Vokřínek, §§3.5 and 3.9](https://arxiv.org/pdf/2104.10152v2).

**`geometry.tex` 41–51. Pass.** The bottom cells give based spheres. Degree vectors in the permitted wedge exist by the Hurewicz isomorphism in dimension $d$, also at $d=2$. For the label $s$ of a top cell, the sublevel of the $(d+1)$-skeleton is $(d-1)$-connected by its cells. Its $H_d$ is already the final $H_d(C(s))$, since the missing cells start in dimension $d+2$. Its vanishing makes the skeleton $d$-connected. A prescribed top boundary is a cycle by the chain condition and is represented by a based sphere by Hurewicz in dimension $d+1$. Top homology injects into cellular chains of the skeleton, so the realized boundary equals the prescribed chain with its actual coefficients.

**`geometry.tex` 53–65. Pass.** The target can have cells below $d$ and above $d+2$. The hypothesis on homology at *each* level implies vanishing in dimensions $1,\dots,d-1$ there. The $d$-skeleton already computes these groups. Simple connectivity and repeated absolute Hurewicz therefore give the needed $(d-1)$-connectivity, and a bottom cycle can be represented with exactly the prescribed cellular chain. At the two further extension stages the lower target skeleton needs connectivity $i-2$. For $i=d+1$ this has just been proved. For $i=d+2$ one uses the additional vanishing in degree $d$ at the label of the cell being extended. This vanishing passes to the $(d+1)$-skeleton. No argument assumes that vanishing for all labels.

**`geometry.tex` 65–89. Pass.** The relative pair obtained by adding only $i$-cells is $(i-1)$-connected by cellular approximation. The lower skeleton is simply connected, so the quotient by its fundamental group action in relative Hurewicz changes nothing. Both vertical arrows are isomorphisms, including $i=3$, where the right group is $\pi_2$. With boundary orientation on the disk the square commutes by naturality of the connecting map applied to the relative fundamental class. The cellular boundary is the lower connecting homomorphism followed by inclusion of top cycles into the lower cellular group. Thus the relative class corresponding to $f(e)$ has boundary homologous to the composite with the current attaching map, since $df(e)=f(de)$. Injectivity of the right Hurewicz map gives a based boundary homotopy. Putting this homotopy in a disk collar changes no class relative to the lower skeleton and permits exact gluing. This realizes the given chain map cell by cell. See [Hatcher, Theorem 4.32](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375) and [Theorem 4.37](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=380).

**`geometry.tex` 90–94. Pass.** The lower-dimensional choices are already fixed on the entire source skeleton. Each extension is made once inside the sublevel of its own label, which enforces compatibility even when several larger labels are incomparable. On every level both spaces are connected and simply connected CW complexes. The reduced homology isomorphism supplies an ordinary one as well. Thus [Hatcher, Corollary 4.33](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=376) applies. No simultaneous labelled inverse is implied or needed.

**Failure tests.** Replacing the local hypothesis by vanishing only in the total space would fail. At a smaller label take $\mathbb{CP}^2$ and $S^2\vee S^4$, and at a larger label add a three-cell along the identity of the bottom sphere in both. The four-cell still attaches in the smaller label. The two labelled cellular complexes coincide and total $H_2$ vanishes, but the smaller levels have incompatible cup squares. Dropping the simple-connectivity requirement would likewise permit the torus and $S^1\vee S^1\vee S^2$ to have identical cellular differential and different fundamental groups. The proof avoids both pitfalls.

## 5. Column comparison and the width hypothesis

**`chains.tex` 3–30, 32–72, 74–91 and `geometry.tex` 96–117. Pass.** In the column drawing the old edges occupy rows 1 and 2 of the old last column and the horizontal uses row 3. The new vertical uses rows 1 and 2, giving the indicated masks $3,4,3$. At an arbitrary active set $B$, compatibility means membership in $Y(B\setminus e)$, with the basepoint always included. If a level $U$ omits even one endpoint it gains no cell. Otherwise its attachment is the reduced mapping cone of $Y(U\setminus e)\to Y(U)$. The formula on cone coordinates is compatible on the base, the collapsed line and every sublevel. The cofiber sequence gives a homology equivalence of cones for a level equivalence. They have no nonbasepoint cells in dimensions below two, so homological Whitehead applies. Forgetting a set of bits $J$ takes the old sublevel $U\cup J$, and adding fresh bits takes the restriction of $U$ to the old active set. All these operations preserve a finite based wedge, including the case when the compatible subcomplex in one summand is just its basepoint.

**`geometry.tex` 119–127. Pass, with a minor sign convention worth stating.** Give the cone interval the direction from apex to base, placed first in the product orientation. This yields $d(ez)=z-e\,dz$. Inserting $4,2,1$ puts the selected coordinates in increasing order. Before reorientation the cone deletion has sign $(-1)^{j-1}$ at position $j$, and the old boundary has sign $(-1)^{|H|}$. Multiplying the degree-$q$ copy by $(-1)^{q|H|}$ gives signs $(-1)^{q+j-1}$ and $+1$, respectively. Keeping the vertical first gives the displayed vertical formula. An old shift $r$ contributes $(-1)^{r|H|}$ to this comparison. A row reflection uses the orientation of the permutation of the selected horizontal coordinates. The equations are correct. Saying explicitly that the interval runs towards the base would remove a convention-dependent intermediate sign.

**`geometry.tex` 129–146. Pass.** In the unreduced simplicial suspension the two poles supply zero-cells. A nonempty $k$-element face supplies a cell of dimension $k$, given by its open simplex times the open suspension interval. The opposite pole is the cell for the empty face. The two outer reduced suspensions turn this into one nonbasepoint cell of dimension $k+2$ for every face, including $k=0$. If $K=\{\varnothing\}$, the join consists of the two poles and the result is $S^2$. A simplicial subcomplex containing the empty face carries the same two poles. This convention works even when the compatible matching complex has no vertices.

**`geometry.tex` 148–169. Pass.** Simplicial join distributes over the indicated union. At a level allowing the edge, the base of the cone is precisely the suspension of the compatible part of the old level. The cone on the chosen pole is an arc in the finer simplicial triangulation, with one end the chosen basepoint. Its collapse gives the reduced cone and is a based homotopy equivalence. A level disallowing the edge meets this arc only at the pole, so the restriction there is unchanged. Although the arc is only half a cell of the coarser decomposition, a face $\{e\}\cup\sigma$ with $|\sigma|=k$ is sent into the cone on the suspended closed face of $\sigma$. This cone is contained in the target $(k+1)$-skeleton. For $k=0$ the suspended empty face consists of the poles and this is a one-cell calculation. Thus the quotient is cellular and respects the labels. Smashing with $S^2$ commutes with this based pushout and the reduced cone. The collapse and the use of pointed inverses follow from [Hatcher, Propositions 0.16, 0.17 and 0.19](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=24).

**`geometry.tex` 171–176. Pass.** Initially every prospective horizontal sees only the basepoint on the compatible side. Its reduced cone adds nothing. Forgetting the fictitious bits therefore recovers the genuine empty-matching two-sphere of label zero. The two verticals produce the first column. Iterating the comparison along the zigzag is legitimate because the operations preserve level equivalences in either direction.

**`geometry.tex` 178–211 and `states.tex` 11–29, 47–93, 158–209, 308–326, 360–374. Pass.** In the unshifted models the only families with degree-two cells are $A_k$ for $k\ge1$, $B_k$, $D$ and $G$. All such cells have label seven. The degree-one boundaries fill all degree-zero generators in these states. For $A_k$ the $a_i$ fill $v_i$, and for $B_k$ the partial sums of the $\alpha_i$ fill the actual vertices, starting at $l$. The special zero $v_0$ when $l=1$ introduces no missing class. In $D,G$ an edge fills the sole point. The path in $C_k$ and its extra generator fill all vertices with no kernel. At $k=0$ the $C_0$ pair is an isomorphism after forgetting labels. It cannot be removed as a labelled summand.

Independently recomputing the entire reduced right-hand side of each transition gives the following table before the common shift. A rank of zero means no homology in that row.

| Input | Cell degrees | Full reduced chain homology by degree and rank | Top labels when width is two |
|---|---|---|---|
| $J_7$ | $0,1$ | $1$ of rank 1 | — |
| $A_k$ | $1,2,3$ | $2$ of rank $b_{k+1}+2s_k$ | $7$ |
| $J_3$ | $0,1,2$ | $1$ of rank 1 | $7$ |
| $D$ | $2,3$ | $2$ of rank 1 | — |
| $E$ | $0,1,2$ | $1$ of rank 2 | $7$ |
| $G$ | $1,2,3$ | $2$ of rank 1 | $7$ |
| $B_k$ | $1,2,3$ | $2$ of rank $b_{k+1}$ | $7$ |
| $C_k$ | $1,2$ | $2$ of rank $c_k$ | — |

In particular $s_0=c_0=c_1=0$ introduces no exceptional width. Each output of width two has zero homology in its lowest degree. All its highest cells see the full sublevel. Reflection fixes the full label.

**`geometry.tex` 213–227. Pass.** For each input summand add its own cumulative shift, initially two and never decreasing. Choose the small output wedge as source and the raw column space as target. The inverse direction available from a labelled chain homotopy equivalence restricts to a homology isomorphism on every principal sublevel. This is stronger than an ordinary quasi-isomorphism. Lemma 6.1 now applies with $d$ equal to the first entry of the degree range plus this shift. The raw target need satisfy no width restriction. Taking the wedge of the resulting maps and applying the next operation to an entire zigzag avoids any need to realize a wide source all at once.

**`geometry.tex` 229–240. Pass.** A simply connected state realization with zero reduced integral homology is contractible by homological Whitehead. If homology is free in one degree, Hurewicz in the first nonzero degree supplies sphere representatives and their wedge is an equivalence. Discarding the labels before this step would in general destroy information required by the next column. Here the step is terminal. Collapsing the interval over a chosen vertex of a nonempty realization changes the unreduced suspension to the reduced one by a pointed equivalence even for a disconnected complex. Size $q$ means original homology degree $q-1$ and realized degree $q+2$, exactly three apart.

## 6. Ranks, connectivity and the final desuspension

**`series.tex` 3–43, 45–78, 80–84 and `introduction.tex` 33–74. Pass given Proposition 4.1.** The old size $q$ in the $n$-th column contributes $t^{q-n}$, so the coefficient labelled $j$ has original dimension $n+j-1$. First differences of $s_k$ are periodic with repeating positive-index pattern $1,1,0$, and $c_k=s_{k-1}$ for $k\ge1$. Thus the three series have the stated denominators. A step with shift $u$ contributes $xt^{u-1}$. In particular the step from $D$ to $E$ contributes $xt$, and the step from $G$ to $C_0$ also contributes $xt$. Substitution gives

$$
 F=1+xb+2x^2sU,\qquad
 (1-x-x^3)U=1+x^2+x^3+x^4b+x^4(1+2xs)C.
$$

With $C=xtcF$, the numerator and coefficient of $tF$ after clearing $L^3$ agree with $P,R$. All iterations are coefficientwise finite in $x$. Extracting $t^0$ only after obtaining the rational expression avoids an unjustified evaluation of a Laurent series. The positive coefficients of $1+xb$ and the nonnegative remaining terms at $t=0$ imply positivity of $P/Q$ in every degree. Multiplication by $(R/Q)^j$ gives exactly the claimed support and leading coefficient $2^j$ at $n=10j$. The inequality $b_{m+10,j+1}\ge2b_{m,j}$ shifts the dimension from $m+j-1$ to $m+j+10$, accounting for eleven suspensions, including $m=1$. Direct division verifies the numerical table. Substitution of $t=-1$ gives the normalized Euler series of §1 above.

**`geometry.tex` 242–260. Pass.** The graph case of [Haxell, Narins and Szabó, Theorem 1.2](https://arxiv.org/pdf/1401.0169v3#page=4) gives an integer lower bound $\lceil q/2\rceil-2=\lfloor(q-1)/2\rfloor-1$ for the independence complex of the line graph. The independent proof here works for finite graphs. For $q=1,2$ it asks only for nonemptiness. For larger $q$ each added endpoint pair removes at most two specified matching edges, and $c(q-2)=c(q)-1$. If $c(q)=0$ the link need only be nonempty. If $c(q)\ge1$ it is path connected, so van Kampen preserves simple connectivity. The cofiber sequence gives reduced homology vanishing through degree $c(q)$, and repeated Hurewicz finishes. The snake path supplies the lower bound for the grid matching number, which is also the vertex-count upper bound.

**`geometry.tex` 262–280. Pass.** In the stated reading order the numbers of old disjoint edges are $2,4,3,5,4,5,7,8$. Direct enumeration reproduces every list with the printed entries in order. Each disjointness graph on the list is connected. The initial four edges constitute a matching, so the starting space is a simplex and each cone attachment preserves simple connectivity. The separate argument is necessary for this route because $c(4)=0$.

**`geometry.tex` 282–299. Pass.** For $n\ge3$, simple connectivity and homology vanishing through $n-2$ imply $(n-2)$-connectivity. The bound $\lfloor3n/2\rfloor-1\le2n-3$ is an equality at $n=3,4$. For a $b$-connected CW complex the suspension map is onto in degrees through $2b+1$, with injectivity unnecessary at the endpoint. The stated version follows from [Hatcher, Corollary 4.24](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369), using the natural collapse of the basepoint interval to pass to reduced suspension. At the $k$-th stage $i+k\le2(n-2+k)+1$ for $k=0,1,2$. Each map from an $(i+3)$-sphere in the suspended decomposition therefore has a threefold desuspension. Naturality of the reduced homology suspension carries the basis back integrally, including signs. The wedge of the lifts is an equivalence by homological Whitehead. No general cancellation law for suspension is being used.

**`geometry.tex` 300–307. Pass.** One column gives $S^0$. At two columns there are seven vertices, eleven edges and three triangles of the matching complex. Each triangle admits an edge lying in no other triangle. The three collapses leave a connected graph with seven vertices and eight edges, of first Betti number two.

## 7. Arbitrary attachment at the last column

**`continuations.tex` 3–50. Pass.** A direct first-return enumeration checks that the replacement by $y$ counts the intended paths. Suppressing reflected state names after they have been counted, the successive factors from $J_7$ back to itself are

$$
 (2x^2s)\frac{1}{1-x-x^3}\frac{x^3}{t}
 \bigl(xt(1+2xs)\bigr)(xtc)=t\frac{R}{Q}.
$$

They describe the exit through the $A$-family, the possible loops at $J_3$ or its reflection, the steps through $D,E$ to $G$, entry to $C_0$ directly or through the $B$-family, and return through $C_k$. The $C$-family has no other exits. The shortest path has shifts $0,1,2,0,2,0,2,1,1,2$, summing to 11 in ten steps. Its two signs correspond to the two exits from $A_1$. Concatenation at positive-time visits to $J_7$ is unique, and the power $t^j$ means total shift $\ell+j$. This justifies $d_{\ell,j}$ without treating an ordinary terminal homology class as a return.

**`continuations.tex` 52–67. Pass.** Each return produces a sphere of dimension $\ell+j+2$ with cell label seven. Every allowed joining edge has an occupied grid endpoint there. On that summand its compatible subspace is just the basepoint, which contributes no new cell. Reduced cones respect the entire wedge while the joining edges are installed. The grid bits are forgotten only afterwards. With empty label the sphere is the $(\ell+j)$-fold suspension of the empty-matching model. Installing the internal edges of $H$ therefore produces $\Sigma^{\ell+j}\mathcal S\mathcal M(H)$. For a nonempty matching complex this is pointed equivalent to $\Sigma^3\Sigma^{\ell+j}\mathcal M(H)$. For an edgeless graph it is $S^{\ell+j+2}=\Sigma^3 S^{\ell+j-1}$. Thus a suspended section and retraction exist after forgetting the labels. The zigzag argument requires no inverse respecting all sublevels.

**Disconnected and degenerate tests.** For $H=P_3$ the matching complex is $S^0$, and the two factors at ten give two eleven-spheres. If $H$ has a single edge, its matching complex is a point, so the specified summands are contractible. For arbitrary isolated vertices and no internal edges the two factors at ten are ten-spheres, even if joining edges are present. Confusing the matching complex with only the empty face $\{\varnothing\}$ with a based one-point space would give an erroneous answer in the last test.

**`continuations.tex` 69–90. Pass.** Disjoint internal matchings realize $m+r$. With $s\le3$ joining edges there are at most $s+\lfloor(3\ell-s)/2\rfloor+r\le h+r$ edges in total. For $r\ge1$ the graph connectivity bound on $\mathcal M(H)$ and at least $\ell+1$ suspensions give $a=\ell+\lfloor(r-1)/2\rfloor$. A nonempty disconnected complex initially has connectivity at least $-1$, and suspension still raises this bound. The edgeless convention gives connectivity $\ell-1=a$ at $r=0$. The dimension estimate for $A$ uses $r-1$ for the unsuspended matching dimension and is valid for the sphere convention as well.

The two Freudenthal inequalities follow from

$$
 2c+1\ge m+r-3\ge\ell+r+\lfloor\ell/10\rfloor-1,\qquad
 2a+1\ge2\ell+r-1\ge h+r-1.
$$

For compression, write $r=2u$ or $2u+1$. Then $a+c+2-\ell-r$ is respectively $\lfloor(m-1)/2\rfloor$ or $\lfloor m/2\rfloor$. The smaller bound suffices since

$$
 \ell+\lfloor(m-1)/2\rfloor-m-2
 =\ell-\lfloor m/2\rfloor-3=\lceil\ell/4\rceil-3\ge0.
$$

Hence $\dim X\le h+r-1<a+c+2$. There is no missing unit in the strict inequality. At $\ell=11,r=0$ the upper bound on $\dim X$ is 17 and the first possible relative obstruction is in dimension 18. This upper bound is attained by matching three isolated tail vertices to the final column and taking a perfect matching of the first ten columns.

**`continuations.tex` 92–105. Pass.** Work with basepoints that are zero-cells, as in all applications here. Freudenthal and suspension-loop adjunction make the unit $Z\to\Omega\Sigma Z$ $(2b+1)$-connected. Its reduced mapping cylinder $B$ retracts onto the loop space with the unit as the composite on $Z$. Thus the relative groups $\pi_i(B,Z)$ vanish through $2b+1$, including the low-dimensional connectivity conditions, at every basepoint of the connected subspace. The compression lemma requires a CW pair only on the source side, so no CW structure on this particular loop space is necessary. Apply it to $(D,*)$ and retract the homotopy onto the loop space to obtain a lift under suspension. See [Hatcher, Lemma 4.6](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=355). Each further simultaneous suspension increases the allowed dimension by two and the source dimension by at most one. The two bounds apply separately to the section with domain $A$ and the retraction with domain $X$. Naturality gives $p_*s_*=\mathrm{id}$. Since $A$ is simply connected, $ps$ has a based homotopy inverse. Postcomposing $p$ by that inverse gives $ps\simeq\mathrm{id}$ without any claim of injectivity at the Freudenthal endpoint.

**`continuations.tex` 106–122. Pass.** Based cellular approximation of $s$ gives a finite CW mapping cone. Van Kampen gives simple connectivity since the attaching domain is connected and $X$ is simply connected. Exactness and injectivity of $s_*$ in adjacent degrees identify reduced homology of the cone with the quotient by $\operatorname{im}s_*$. It therefore vanishes through $c$. Repeated absolute Hurewicz gives $c$-connectivity. For the product relative to the wedge, the first possible tensor contribution is in degree $(a+1)+(c+1)$, and the first possible Tor contribution is one degree higher. This remains true in the presence of integral torsion. The reduced formula is stated explicitly in [Hatcher, §3.B, p. 276](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=285).

Both spaces in the pair are simply connected, so the pair is 1-connected. Relative Hurewicz first applies in degree two and then inductively up to $a+c+1$. Compression of $(p,q)$ relative to the basepoint is now justified by the strict dimension bound. For the resulting map to the wedge the reduced homology map is $(p_*,q_*)$. Its kernel vanishes since $q_*x=0$ implies $x=s_*y$, where $y=p_*x$. Given $(u,v)$, choose $q_*x=v$ and replace $x$ by $x+s_*(u-p_*x)$. This proves integral surjectivity. Homological Whitehead gives the wedge equivalence.

**Sharp failure test for the last step.** Take $X=S^3\times S^2$ and $A=S^3$ with its section and projection. Here $c=1$, $a=2$, $\dim A=2c+1$, and $\dim X=2a+1$. Both Freudenthal inequalities hold and a suspended splitting exists. Yet $\dim X=a+c+2=5$, and the nonzero product of the degree-two and degree-three cohomology generators precludes an $S^3$ wedge summand. This tests the need for the strict compression inequality separately from both lifting inequalities. The manuscript establishes that strict inequality. See [Hatcher, Proposition 4I.1](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=476).

**`continuations.tex` 124–137. Pass.** Maximality within the grid excludes all further grid edges. Coverage of the last column excludes all joining edges, so the link is exactly the matching complex $T$ of $H$. No face contains both markers, since each marker is already maximal inside the grid and the two are distinct. The intersection at each restoration is consequently precisely $\partial\Delta(F)*T$. The proposed nullhomotopy survives both deletions by the private-edge argument. Its ambient complex is contractible even when $T$ is disconnected. Restoring a contractible piece along this null inclusion produces the suspension of the intersection as a wedge summand. Here $\partial\Delta(F)\cong S^9$, hence joining with it gives ten unreduced suspensions and restoration gives one more. For edgeless $H$ the simplicial join convention leaves $S^9$ before the final suspension.

**`continuations.tex` 139–148 and `verification.tex` 57–68. Pass.** In [Jonsson, Theorem 4.2 and its proof, pp. 13–14](https://arxiv.org/pdf/1203.5641v1#page=13), the parameter two gives $3r+1=7$, $r-1=1$, and an integral cyclic group of order three. The generator there agrees with the oriented join displayed in the manuscript. This parameter counts something different from the matching number of $K_7$, which is three. There is no conflict between these uses. Eleven suspensions give degree twelve and two copies give the advertised direct summand. A separate calculation in a spanning-tree basis for the graph of the matching complex recovers 85 chord coordinates. Eliminating 84 unit relations leaves one coordinate with relation gcd three, and the indicated cycle maps to 1 in that coordinate.

**`continuations.tex` 119–121 and `verification.tex` 108–120. Pass, with a minor clarification of scope.** The edge operations act on single labelled maps, so the suspended decompositions survive each fixed continuation. Choice of boundary homotopies in realization, pointed inverses after forgetting labels, lifts under suspension and product compression do not provide a coherent system indexed by all continuations. The explicit disclaimer is warranted. The last sentence of the discussion would be clearest if it referred specifically to the direct ten-column construction. The proof does not identify the resulting explicit maps with particular choices of the lifted return-state maps.

## 8. Reproduction and limitations

Three independent Python 3.9+ scripts accompany this report. They require only the standard library.

| Command | Verification |
|---|---|
| `python3 markers.py` | Reconstructs the antiprism, checks vertex links, propagates orientations, expands both 6,912-term join chains and checks that their signed boundaries vanish. The resulting pairing is the identity for the chosen orientations. It also checks 1,642 words through width 30 and all eight small-grid links. |
| `python3 deletion.py` | Searches for a deletion derivation and independently evaluates its chosen pivots as sets of actual grid edges. The returned cell counts through width ten are given in §3 of this report. |
| `python3 arithmetic.py` | Compares the signed count by vertex recursion with the rank series through 20, checks the printed rank table, examines the dimension margins, and computes the degree-one group and generator for the complete graph on seven vertices. |

The three dimension margins in the arithmetic check subtract the respective upper bounds on $\dim A,\dim X,\dim X+1$ from $2c+1,2a+1,a+c+2$. Their minima on $10\le\ell<30,\ 0\le r<2$ are $2,4,0$. Increasing $r$ by two preserves all margins. Increasing $\ell$ by twenty increases them by $8,10,5$, respectively, directly from the floors. The proof in §7 covers the infinite ranges algebraically.

The finite checks give independent evidence for the indicated examples. The claims about external experiments and software in `verification.tex` 3–56, 70–80 and 102–106, the historical priority claims, and the project records are outside this review. The principal remaining dependency for the infinite family is the algebraic statement of Proposition 4.1 as specified at the beginning. I found no additional geometric hypothesis needed for the classification or for the attachment theorem.
