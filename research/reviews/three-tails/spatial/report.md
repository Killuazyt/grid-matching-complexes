# Internal AI report on the two three-vertex tails

## Assessment

The proposed integral groups, first torsion lengths, inclusion from the path to the triangle on torsion, individual homotopy types and fixed-tail minimum are correct with the qualifications below. The connecting-map obstruction for the triangle is valid. It applies to the path as well. For **either** fixed tail, on the poset of all 512 boards there is a natural space mapping into the target and realizing exactly the integral image if and only if $n\le 7$, even if one drops the demand for a retraction. Here and below, space assertions about naturality are in the based homotopy category. The results are different for projections solely in graded homology.

Several distinctions are necessary in stating the result.

* An individual board permits a splitting onto a wedge representing its integral image. Even diagrams that split at every object can fail to split naturally. A graded projection commuting with all coefficient homomorphisms need not commute with coefficient connecting maps.
* The short range of cell degrees in the triangle model is **per terminal copy**. There is no global two-degree bound. At $n=11$ the empty board needs cells in dimension 11 and each triple label needs two cells in dimension 13. At $n=18$ the full triangle board itself has homology in dimensions 18, 19 and 20. The no-return $A_{17}$ gives dimension 18 and one shortest return followed by a shortest route to $B_1$ gives the other two.
* The original minimum is for inclusion of boards on a fixed labelled tail. Adding automorphisms changes part of the answer. In particular the path acquires a divisibility-by-two condition already at length three. A labelled CW equivalence indexed by the board lattice does not in itself give a strict equivariant CW equivalence.
* A projection onto the old homology is different from a left inverse to the original old source. The latter requires injectivity. Also, projection to the triangle's subcomplex containing the old generators is not in general a projection onto the old homological image. That subcomplex may have top homology.
* For the two single-triple path branches with common centre join, the union of the two complexes equals the complex of the union board. Each added outer join on one side conflicts with both added outer joins on the other side. In general these two versions of a union can differ.

I use the labelled grid transitions, the extension on augmented chains and the grid level equivalences of the manuscript. The computations below are derived from the state tables and the indicated constructions.

## A common integral calculation with the labels kept

Write $X_F(H)=\mathcal M(G_n\sqcup H+F)$. Use the row bits $1,2,4$ in that order. Write $x,y$ for the leaves and $z$ for the centre of the path, $a=zx,\ b=zy,\ c=xy$, with $c$ added for the triangle. On a terminal $W$ use the unshifted size grading. A path with $j$ positive returns puts size $i$ in simplicial dimension $n+j-a(W)+i-1$. Orient each product in its displayed order, with the exterior edges first. Thus a one-edge factor has the suspension sign on an old boundary.

The filtration by the number of joining edges can be refined to individual labels, each a subset of the nine joining edges. At the empty label the homology is $V\otimes H(W)$ raised by one, with $V$ the augmentation kernel on the tail edges. At a singleton the only nonzero possibility is a path centre $g_r$ in row $r$, giving $H(W(7-r))$ raised by one. At a pair leaving row $i$ and at a triple the groups are $H(W(i))$ and $H(W(0))$ raised by two and three, respectively. A label which is not a matching has zero relative chains. These claims follow from the residual tail having a single edge or no edges after deleting a joining endpoint, and from the exterior-first boundary. Every layer has free integral homology. At a centre use $(g_r-b)u$ on a cycle $u$. At every singleton row mask in $B_k$ replace the $\alpha_i$ by cumulative sums $a_i$ where appropriate. Each remaining singleton-restriction filling then has a single vertex as boundary. The exceptional $\gamma_1$ at residue one has mask 5, so it supplies no singleton filling.

Here is a chain formula that includes the path's two connecting maps and describes also the partially filled columns. The states admitting pairs have $H_0(W)=0$. For every relevant vertex choose $t_v$ in the whole state with $\partial t_v=v$. For a joining edge $e$ compatible with $v$ make the following choices.

* For a triangle join or a path leaf join let $q_e$ be the unique disjoint tail edge. Set
  $$
  L_e=q_e e v-(q_e-b)t_v,\qquad \delta_e=0.
  $$
* For a centre join let $z_e(v)$ be the chosen representative of the degree-zero class of $v$ in the permitted two-bit restriction. Use representatives linear in the class, including zero for a boundary. Take $\partial T_e=v-z_e(v)$ in that restriction and set
  $$
  L_e=-(e-b)T_e,\qquad \delta_e=(e-b)z_e(v).
  $$

In both cases $ev=bv+\delta_e+\partial L_e$. For a pair $e<f$ put
$$
 P_{ef}=efv+L_e-L_f,\qquad \partial P_{ef}=\delta_f-\delta_e.
$$
In particular the old contribution cancels. In the triangle this is exactly $efv+q_e e v-q_f f v+(q_f-q_e)t_v$. For a filled face take a singleton filling $\partial t=v$, compatible with both joins. Then $\delta_e=\delta_f=0$ and
$$
 P_{ef}-\partial(ef t)=\lambda_e(t)-\lambda_f(t),\qquad
 \lambda_e(t)=L_e+(e-b)t .
$$
The classes of $\lambda_e(t)$ are $(q_e-b)[t-t_v]$ for a leaf or triangle join and $(e-b)[t-T_e]$ for a centre. In the first case the term removed is exactly $\partial(q_e e t)$. Every product used here exists. There is no requirement that a tail edge opposite one join also avoid the other join.

Retain only unfilled pair symbols with differential $\delta_f-\delta_e$. For every triple $f,g,h$ and zero-mask vertex $v$, form the signed sum of the three pair expressions in order $gh,fh,fg$ with signs $+,-,+$. Before replacement this equals $\partial(fghv)$ because the $L$'s cancel. Replace a filled face by its displayed difference of classes. This specifies the whole reduced differential. To map the reduced complex to the original one, send a triple to $fghv$ minus the signed $ef t$ terms for its filled faces and minus primitives of the differences between the signed $\lambda$ cycles and their selected representatives. Those primitives exist already at the relevant pair labels. The old generators and centre generators are represented by their cycles, and the unfilled pairs by $P_{ef}$. The comparison induces an isomorphism on each exact layer, hence on every sublevel by induction. The same holds after tensoring with any abelian group because the free exact layers split as homology and unit pairs. The nonempty labels here are precisely the smallest boards of their generators.

The reduction can also be made for the entire inclusion from path to triangle, using $c$ as a tenth Boolean label. In addition to the path model, take $(c-b)H(W)$ shifted by one at $\{c\}$ and a copy of $H(W(7-r))$ shifted by two at $\{c,g_r\}$. There are no other new exact labels. The latter generators have boundary
$$
 (g_r-b)[u]-(c-b)i_*[u]
$$
where $i$ is the inclusion into $W$. Indeed $\partial(cg_ru)=g_ru-cu$ on a cycle $u$. If $\partial t=u-\widehat{i_*[u]}$, subtract $(c-b)t$ from $cg_ru$ to get the selected boundary. This gives a single integral comparison compatible with the actual inclusion. With only the join labels retained on the triangle side these centre pairs can be cancelled. In particular the natural action on each centre cycle is to send it to $(c-b)i_*[u]$.

### Counting and splitting

In the triangle each triple with an unfilled face has a private such pair for that vertex. This holds on the entire Boolean lattice because a pair has a unique possible completion even before a board is chosen. Add its signed old column part to the first unfilled pair in a fixed row order. This integral basis change and its inverse are available at the pair label. The remaining old relations are the all-filled columns. The resulting complex splits into an old presentation and a complex of unfilled pairs with private unit pivots. In size two, take the projection to the cokernel of the old presentation. In size three take zero, also on the kernel of that presentation. The size-one cases $J_u,E$ have only old triangle homology. This constructs a graded retraction natural both in boards and in coefficient homomorphisms. Choosing the full-state representatives once and using tail differences linearly makes the procedure natural under permutation of the three tail vertices. No integral averaging is involved.

For clarity, write $t$ for the number of triples and $N_i$ for the number of pairs leaving row $i$ unused. The triangle's free extra size-two ranks from the pair block are
$$
\begin{array}{c|c}
 A_k &(p+1-l)(N_1+N_4-t)+(p+1)N_2\\
 D &N_1+N_2-t\\
 G &N_4-t\\
 C_k &\sum_{j=1}^k N_{\chi_j}\\
 B_k &{\bf1}_{3\mid k}(N_2-t).
\end{array}
$$
Here $p=\lfloor(2k+1)/3\rfloor$ and $l={\bf1}_{k\equiv1\bmod3}$. These entries count the vertices unfilled in singleton restrictions and remove one per triple at a zero-mask vertex with at least one unfilled face. In $A_k$, $v_0$ at residue one contributes only in the singleton mask 2. In $B_k$, only $v_0$ at residue zero can be unfilled, and only in mask 2. In $G$ the unfilled row is 4, and in $D$ it is 1 or 2. In $C_k$ there are no zero-mask vertices.

For the path the pair quotient modulo all zero- and one-join terms is identical to the triangle quotient. Its top homology is free on just the all-filled columns. Its size-two group is free on the unfilled pairs modulo the private relations. The lower connecting map on each pair is zero or a single signed centre coordinate. The coordinates hit in $C_k$ are precisely the runs avoiding a centre row that have an available complementary leaf join. In $A_k$ only $v_0$ in the middle centre summand at residue zero is possible, and an outer leaf join hits it. In $C_0$ the row-4 centre contributes a coordinate and it cannot be hit. The two-bit levels of $D,G,B_k$ have zero $H_0$. The extra size-one ranks in $J_u,E$ and size-two ranks in $G,B_k$ are exactly the two-bit restriction ranks at the present centres, before the upper pivots. Thus the lower connecting image is primitive. The free kernel of this map gives an objectwise free complement. One must not discard the centre terms of a partially filled column in a **labelled** path model just because its unfilled pair is a unit pivot at a given board. The omitted centre need not occur at the pair label.

## The integer presentations

Only $B_k$ has all-filled columns. Use $s=\lfloor(2k+2)/3\rfloor$ and number the consecutive old basis from $w_0$ to $w_s$, increasing the original indices by one at residue two. At an all-filled vertex let $t_1=a_i,\ t_2=\beta_i,\ t_4=\gamma_{i+1}$ in the original notation. Then
$$
 [t_2-t_1]=w_{i-1},\qquad [t_4-t_1]=w_i
$$
before renumbering, using the relation $\alpha_i-\beta_i+\gamma_i$ or the definition at $i=0$. In residue one $a_0=0$, and $w_0=[\gamma_1]$ is important already for $B_1$.

In row order the actual triple lift has the deletion formula
$$
 \partial(fghv-fg t_4+fh t_2-gh t_1)
 =f(t_4-t_2)+g(t_1-t_4)+h(t_2-t_1).
$$
The coefficient vectors in the corresponding two-bit groups map to $w_i-w_{i-1},-w_i,w_{i-1}$. Each leaf can be replaced by its disjoint tail edge on the cycle in question. Thus the triangle column is
$$
 (q_h-q_f)w_{i-1}+(q_f-q_g)w_i.
$$
For the path, keep the unique centre term as the sum of $b$ times its old cycle and the appropriate $(g_r-b)$ cycle. Its first orientation at each centre has a primitive independent family of $s$ pivots. At row 1 these are consecutive differences, at row 2 the negatives of the right endpoints, at row 4 the left endpoints. The row-2 family avoids exactly the exceptional undesired first coordinate in residue two. The differences between the two orientations at a fixed centre give, in rows 1, 2 and 4, respectively, the relations
$$
 w_{i-1}+w_i,\qquad 2w_{i-1}-w_i,\qquad 2w_i-w_{i-1}
$$
up to an overall sign in each row. Their first row is the sum of the other two.

Let $d$ count the centres with both orientations present and $c_0$ those with at least one present. Then $t=c_0+d$. For $s>0$ the path old group is free of rank $s+1$ at $d=0$, free cyclic at $d=1$, and cyclic of order three at $d\ge2$. A single relation family eliminates in one direction using units. Two give $w_i=-w_{i-1}$ and $3w_{i-1}=0$. The alternating solution modulo 3 shows exact order. Counting the $sc_0$ centre pivots and the old relations gives top rank $sd-(s+1)+\operatorname{rank}J_s(d)$. Every remaining centre coordinate contributes to the free complement. There are $s+1$ centre coordinates per outer row and $p+1$ in the middle before these eliminations. This verifies the path ranks including the unfilled pair contribution. For $s=0$ no such column exists and the old group is free cyclic.

For the triangle take one column permutation as identity when $t>0$. Put $A=q_h,\ B=q_f,\ C=q_g,\ X=A-B,\ Y=B-C$ for that placement, and use subscripts for multiplication by $w_j$. The identity equations give $Y_j=-X_{j-1}$ and define $X_{-1}=-Y_0$. The remaining even permutations both give $X_j+X_{j-2}=X_{j-1}$. The three transpositions give $X_j=2X_{j-1}$, $X_{j-2}=2X_{j-1}$, $X_j=X_{j-2}$, respectively. Each one alone leaves two free generators. Any two transpositions force $X_j=X_{j-2}=2X_{j-1}$. Three placements of one parity cover all nine cells, so at $t=3$ one may choose the minority parity as identity, and $t=4,6$ also give a nonidentity even equation. Thus $t=3,s=1$ leaves a free cyclic group, whereas $t=3,s\ge2$ or $t=4,6,s\ge1$ forces $3X_0=0$ and leaves just this generator. The assignment $X_j\mapsto(-1)^j$ modulo three proves exactness. For $s>0$ the ranks at $t=0,1,2$ are $2s+2,s+2,2$, and $s=0$ always gives rank two. The top rank is $st-2(s+1)+\operatorname{rank}L_s(t)$.

These are integral eliminations. All torsion is in the old image and the quotient of total homology by that image is free, objectwise. The universal coefficient sequence therefore embeds the tensor product of the integral image as the actual old image over any $D$, since the old source itself has free integral homology. Its objectwise complement can also include $D[3]$ one degree up. A unit coordinate in the first relation witnesses failure of old injectivity for every nonzero $D$, even if tensoring the integral torsion gives zero. A no-return $B_1$ exists at every length $n\ge8$ by exiting $A_{n-7}$ to $J_3$, and none with $s>0$ occurs earlier. Thus injectivity is equivalent to $n\le7$ or $t=0$ for the triangle, and to $n\le7$ or $d=0$ for the path.

For $d\ge2$ all six leaf joins are present and at least two centre joins are present, so $t=4$ or 6. The inclusion of the path in the triangle is an **isomorphism on integral torsion** on those four boards. In the triangle quotient the alternating assignment gives the same value to $Y_j$ as to $X_j$, including $j=0$. The old path difference $a-b$ is one of $\pm X,\pm Y,\pm(X+Y)$. Its class times any $w_j$ is nonzero. This verifies the actual map on every cyclic factor by the commutative square with the empty board, not just equality of orders. The identification is natural for inclusions between these boards and induces isomorphisms of the corresponding tensor and torsion-product terms. A missing leaf join on a board with eight cells gives $d=1,t=4$, so one cannot extend this assertion to all boards.

Writing $S(x)=(x+x^2)/((1-x)(1-x^3))$ and $U=R/Q$, the contributing terminal series after the last return is
$$
 \frac{2x^{7+e}S(x)}{(1-x-x^3)(1-x)}
$$
with $e=1$ in the triangle case $t=3$, and $e=0$ for $t=4,6$ or path $d\ge2$. The other cases contribute zero. Indeed the factors are $2x^2S(x)$, $x^3/(1-x-x^3)$, $x$ and $x^{1+e}/(1-x)$. Prefix $U^j$ and extract the coefficient of $x^n$ for dimension $n+j$. The first nonzero length is $8+10j+e$, of multiplicity $2^{j+1}$.

## Space models and sharp cell counts

The extension of each grid summand for $n\ge4$ has one open cell for each compatible old nonbasepoint cell and exterior matching. The exterior simplex with auxiliary cone vertex last is oriented first, giving exactly the chain sign above. All these spaces are simply connected since their nonbasepoint cells start in dimension at least two. The triangle comparison uses at most two adjacent dimensions per terminal. In the path case the potentially three-degree small complex has normalized sizes 1, 2, 3. Each size-three cell is a zero-mask vertex under a triple. Only $A_k,B_k,D,G$ can contribute such a cell. Their size-one homology at that label is zero. In $A_k$ the possible middle-centre class is hit by an outer leaf at the triple whenever it is present. The manuscript's realization lemma therefore applies copy by copy. For the model with $c$ also variable, the additional size-three labels $\{c,g_r\}$ arise only from $B_k,G$. The corresponding triangle sublevel has zero size-one homology as required.

At an individual board a triangle two-degree complex is a homotopy cofibre between sphere wedges. Row and column operations on the integer matrix are realized by self-equivalences in sphere dimension at least two. Smith form gives spheres and Moore spaces $S^m\cup_3 e^{m+1}$. In the path model $B_k$ also has only sizes two and three. The other copies have free homology in at most two adjacent degrees. To see the general point, for a simply connected space with homology in $m,m+1$, $m\ge2$, and free top homology, first represent a basis of the free part and cyclic generators of the bottom group by spheres, extending the torsion maps across the corresponding Moore cells by Hurewicz. Call the resulting wedge $A$. It has zero $H_{m+1}$. The mapping cylinder pair with $A$ is $m$-connected. Relative Hurewicz and injectivity on $\pi_m$ lift an upper homology basis to absolute sphere maps. The combined wedge gives an equivalence by homological Whitehead.

For $n=2,3$ the old matching complex of the grid is connected and its join with two or three tail points is simply connected. Single joins have contractible links except possibly for the path centre. For that centre the three two-column links are trees, and in three columns the link contains the connected two-column complex with every extra grid edge adjacent in the matching complex to some left-column vertical. The joining pair attaches along the suspension of a nonempty complex and the triple along a join with a circle. All are connected. Distinct new pieces meet inside earlier pieces, so van Kampen suffices. The terminal lists are $A_1[1]$ and $A_2[2]\oplus (J_3\oplus J_6)[3]$. The combined minimum model is in dimensions $n,n+1$ with only free homology in dimension $n$, including the mixed comparison with variable $c$. Use cellular chains relative to a fixed grid edge, discarding its empty-label unit pair with the empty matching. The realization lemma applies to the combined complex. At $n=1$ the graph has six vertices, each matching of size two has at most one completion of size three, and every triangle in the matching complex collapses across a private edge. These individual collapses prove the graph homotopy type. In the path case the only extra component is the isolated middle centre join when it is present and no outer leaf join is available.

### A direct proof of simultaneous minimality

Here is an independent way to obtain the sharp labelled cell counts. It avoids having to realize a chain differential for this particular purpose and works with a much larger family of labels.

Let all variable edges be separate Boolean labels. Let $B$ be the fixed graph, here the grid and whatever part of the tail is fixed. Write $X_F$ for the complex with just the variable edges in $F$ allowed. Put $L^-_F X=\bigcup_{E\subsetneq F}X_E$, replacing this by the basepoint at the empty label. The homology of $(X_F,L^-_F X)$ is invariant under labelled level equivalences and their zigzags. The intersections are sublevels at meets, and finite CW gluing along subcomplexes preserves the equivalence on the union. The relative chain group counts precisely cells of label $F$. Thus the rank of each relative homology group is a lower bound for that number of cells in that dimension.

For a nonempty matching label $F$ let $L_F=\mathcal M(B-V(F))$ and $r=|F|$. The new piece is
$$
 \Delta(F)*L_F\quad\text{attached along}\quad
 A_F=\partial\Delta(F)*L_F.
$$
The piece is a cone on $A_F$, using the barycentre of the simplex, with an isolated point if the attaching complex is empty. Consequently
$$
 H_q(X_F,L^-_F X)=\widetilde H_{q-r}(L_F),
$$
using augmented homology in degree $-1$. Nonmatching labels require no cells. At the empty label take the reduced homology of $X_\varnothing$.

When the base and attaching spaces are wedges of spheres, these lower bounds can be attained simultaneously in the cases at hand. Start with a smallest sphere model of the base and proceed in increasing label size. The already constructed comparison on the union of proper sublevels is an equivalence. Choose a sphere-wedge model of $A_F$, compose with its attaching map and lift up to homotopy through this union equivalence. Attach one disk over each sphere by that lift. A homotopy on a collar followed by coning the chosen comparison gives the comparison on these disks. To justify the wedge convention, the union of the radial segments over the common wedge point of the individual disks is a tree. Collapsing it, or collapsing the one radial segment in the cone on the wedge, yields the same reduced mapping cone. Both quotient maps are homotopy equivalences. The gluing lemma for a cone attachment therefore gives the desired level equivalence. A contractible attaching space contributes nothing, an empty one adds a vertex, and a single $S^0$ attaches one interval with the two ends lifted individually. The choices are made at the smallest label and used unchanged on all larger labels.

For fixed $K_3$ or $P_3$ the residual complex is the grid restriction joined with the residual tail complex. A single triangle or leaf join leaves a point factor. A centre join leaves the two-bit grid restriction, a pair the one-bit restriction and a triple the zero-bit restriction. Thus the exact numbers of cells of dimension $q$ at a label are as follows. Here $\beta_j$ denotes the rank of augmented homology, and $M_n(U)$ is the grid complex with last-column occupation contained in $U$.

| Label | Cell count |
|---|---|
| Empty | $(|E(H)|-1)\beta_{q-1}(M_n)$ |
| Path centre singleton in row $r$ | $\beta_{q-1}(M_n(7-r))$ |
| Pair leaving row $i$ | $\beta_{q-2}(M_n(i))$ |
| Triple | $\beta_{q-3}(M_n(0))$ |
| Other | $0$ |

For $n=1$, the empty label is the graph $K_{2,2}$ or $K_{2,3}$ as a matching complex, giving one or two old circles. Every pair adds an interval and every triple a disk. A single extra vertex is necessary precisely at the path middle centre label. This description retains the two-cells that pointwise collapses might remove illegitimately across smaller labels.

The same argument works if **every edge outside the grid** is made variable, on any fixed finite set of exterior vertices, with joining edges only at the last column. Here $L_F$ is just a grid restriction. For $n\ge4$ every such restriction is a wedge of spheres by the manuscript's grid level equivalences. Indeed on each terminal the restriction has free homology in at most two adjacent degrees, and is simply connected. For $n=3$ the zero-bit restriction is $M_2$, a singleton bit just adds a cone on a tree to $M_2$, and a two-bit restriction is a wedge of two-spheres or contractible. For the latter assertion the two outer horizontals kill both free loops of $M_2$ when both are present, while an adjacent pair of horizontals is followed by the vertical coning off the old $M_2$ which still surjects on fundamental groups. The homology follows from $A_2,J_3,J_6$. For $n=2$ the zero-bit and one-bit restrictions have contractible components, and the two-bit restrictions are trees. Such disconnected restrictions occur only after at least two variable edges are used and hence after at least one suspension in the attaching space. For $n=1$ the possibilities for $L_F$ are two points, one point and the empty complex, so $A_F$ is a single sphere, contractible or empty. The same proof also covers the mixed path-to-triangle label system, whose only additional nontrivial exact labels are $\{c\}$ and $\{c,g_r\}$.

The sharp ranges of nonbasepoint dimensions for the two fixed tails are
$$
 K_3:\quad [n,\ n+1+\lfloor(n-1)/10\rfloor],\qquad
 P_3:\quad [n-{\bf1}_{n\equiv1\bmod3},\ n+1+\lfloor(n-1)/10\rfloor].
$$
The empty board forces dimension $n$, and for $n\ge2$ a triple gives all dimensions $n+1$ through the stated endpoint by the support of $M_{n-1}$. The possible extra low cell is exactly the no-return $A_{n-1}$ with $3\mid(n-1)$, at the singleton middle centre join. A copy with $j$ returns contributes at most dimension $n+j+1$, and $n\ge10j$. When $n=10j$ the only possible endpoint with that many returns is $J_7$, contributing just $n+j$. The preceding explicit one-column count covers $n=1$.

## A criterion for the spatial image on selected boards

Let $\mathcal P$ be any subset of the boards, ordered by inclusion. A spatial image here means a functor $V$ with a natural map $s_F:V_F\to X_F$ inducing an integral reduced homology isomorphism onto the image from $X_\varnothing$. This definition makes sense whether or not the empty board is retained in $\mathcal P$. It does not prescribe particular models for $V_F$.

For each positive value $s$ occurring in a terminal $B_k$, form the following upper subset of $\mathcal P$.
$$
 \begin{array}{c|c}
 K_3 & t(F)\ge 4\text{ if }s=1,\quad t(F)\ge 3\text{ if }s\ge2\\
 P_3 & d(F)\ge2 .
 \end{array}
$$
Connect any two comparable boards in this subset by an undirected edge. The following is a necessary and sufficient condition for a spatial image of either tail.

> In every connected component, the intersection of its boards must itself meet the indicated threshold. The intersection need not be a member of the selected subset.

For $K_3$ the same condition is necessary and sufficient for a spatial image **with natural retraction**.

### Necessity

Fix one copy with $s>0$ in dimensions $m,m+1$. At every torsion board its bottom group $H_m$ has torsion precisely the cyclic old group $L_F$ of order three. Maps between such boards identify these cyclic groups via the quotient from the empty-board old lattice. There is no contribution of the old class to $H_{m+1}$ of this copy. Write $K_F$ for its integral top homology. The coefficient sequence for multiplication by three gives
$$
 0\longrightarrow K_F/3K_F
 \longrightarrow H_{m+1}(Y_F;\mathbb F_3)
 \xrightarrow{\ \partial\ } L_F[3]\longrightarrow0 .
$$
Here $Y_F$ denotes the selected enlarged terminal. In the path case its bottom group can also have a free complement. This does not affect the displayed sequence.

A natural projection on integral homology implemented by integral chain endomorphisms up to chain homotopy would force a natural section of this sequence. Include the selected copy, apply the endomorphisms and project back to this copy. On the left the result is zero because the entire old image one degree higher projects to zero in this copy. On the right it is identity. The middle map therefore factors through the right term and provides a section. No preservation of terminal summands by the purported endomorphisms is assumed.

Even $s$ alone would force that section. Lift a chosen $z\in L_F[3]$ to the unique integral class of $V_F$ mapping to the old class in this copy alone. This lift is killed by three. Lift once more along the coefficient connecting map of $V_F$, apply $s_F$ on mod-three homology and project to the copy. The answer is independent of the second lift because two choices differ by the reduction of an integral class, whose image has zero component here in upper degree. The resulting section is additive and natural. This reasoning also applies to maps in the based homotopy category.

In the minimal chain complex the top homology over $\mathbb F_3$ is literally a kernel on the triple symbols, with the board arrows given by coordinate inclusions. Incomplete triple-vertex columns have a private pair coordinate and cannot occur with nonzero coefficient in a top cycle. Thus one can equally use just the all-filled columns of the signed matrices above. A natural section on a connected component must give a single vector in the full top kernel for the chosen old torsion generator. Its support belongs to every board in the component, hence to their intersection. The vector is a cycle at the intersection because all the differentials restrict by inclusions. If the intersection is below threshold its bottom group is torsion free, making its coefficient connecting map zero. Naturality to the selected boards is a contradiction.

In particular the original triangle fork is correct. For $s=1$, two boards each missing a different cell in the same row have $t=4$, their intersection has $t=2$, and their upper board has $t=6$. The two mod-three lines intersect trivially. For the path instead delete one of two different **centre-column cells** in each branch. The respective $d$'s are $2,2,1,3$ on the two smaller boards, intersection and full board. The two integral top groups on the smaller boards vanish, and their mod-three lines have disjoint common kernel because the two columns at the intersection remain independent modulo three. This is a second proof of failure for the path, stronger than failure of a retraction alone.

### Sufficiency and sharp sizes

For $K_3$ first split off the unfilled-pair subcomplex naturally by the integral triangular change above. This can be realized as a labelled wedge since the attaching degrees use separate blocks. In a $B_k$ old block with free bottom group, the top rank formula gives zero. The whole block is a wedge of $m$-spheres up to homotopy. Keep it unchanged. On a torsion component choose a Moore space $M=M(\mathbb Z/3,m)$ in the intersection board realizing the old generator. Push its map forward to each board in the component. These maps induce isomorphisms onto the old group. A retraction can be obtained by projecting the full-board old block to its Moore summand and restricting that projection down to the component. The composite on the chosen $M$ is a homology equivalence and hence a homotopy equivalence. Compose with its inverse once for the entire component. Use identity transitions between the identical Moore models. An arrow from a free block to such a component induces the unique based homotopy class of maps with the indicated map on bottom homology, since its source is a wedge of $m$-spheres and the target is $(m-1)$-connected. This verifies both naturality identities and composition. No arrow leads from a torsion board back to a free one.

For the path the same construction gives a natural inclusion. At a free board keep spheres for just the old summand. The pointed maps into the enlarged block and across any arrow from such a free model are again determined by bottom homology. At torsion boards push a Moore representative forward from the intersection. Other terminals have constant injective old image or no old image. They use the actual old representatives. These constructions are terminal by terminal and pass to the original diagrams through the level equivalences.

For both tails every totally ordered family of boards admits a spatial image **and** a compatible retraction. For the path the only extra question concerns a retraction in the $B_k$ blocks. In their torsion segment of the chain, choose a Moore inclusion at the first torsion board and propagate it forward. Take a left inverse at the last board and pull it back, just as above. On the free initial segment the enlarged $B_k$ blocks have zero upper homology and are wedges of $m$-spheres. Proceed backwards. On the old summand the retraction is forced, and on each complementary generator lift the required next value along the surjection between old groups. Hurewicz gives the required identities in the homotopy category. For all other nonzero old copies a left inverse on the last board restricts down the chain, because the original old source remains injective and split there. In lengths below eight the full positive results below apply. Therefore three objects are strictly necessary for any of these failures on an inclusion poset.

For all $F\subseteq B$ the triangle admits a spatial image with retraction at $n=8$ exactly when $B$ omits at least one cell. For $n\ge9$ this happens exactly when $t(B)\le3$. Indeed $B_2$ then occurs, and any board with $t=4$ contains two distinct subboards with $t=3$ whose intersection has at most two triples. To obtain them remove a further cell in a different row and column from the already missing one, in two different ways. At $t=3$ every subboard retaining three placements retains the same three. Thus the smallest possible upper board of a triangle obstruction has nine joins at $n=8$ and eight joins at $n\ge9$. For the path the spatial image without a retraction exists on all $F\subseteq B$, $n\ge8$, precisely when $B$ is not the full board. With retraction its criterion is $d(B)=0$, as checked below.

## The path's graded obstruction and fixed-tail minimum

Through length seven the triangle old block contains no all-filled columns and gives a spatial left inverse to the old source at the full board. The one-column case can be seen explicitly as below. Mapping each path board into that triangle and folding the third old tail point onto either of the other two gives compatible left inverses for the path. Equivariance under interchange of leaves is a separate matter.

For $n\ge8$ use the no-return $B_1$ with bottom dimension $n$. At the middle centre join $g=(2,z)$ take
$$
 \eta=(g-b)(t_4-t_1).
$$
Add $f=(1,x),h=(4,y)$ in one branch, and exchange the two leaves in the other. The signed triple boundary computed above sends the class of $\eta$ to $(a-b)w_0$ and $(a-b)(w_1-w_0)$ respectively. Both branches have $d=0$, so their old maps are injective and split over every $D$. With a nonzero coefficient on $\eta$, projection to the old $w_1$ coordinate is forced to have different values. Other terminal copies cannot alter this conclusion, since one may include the chosen summand and project back to its image. This rules out a natural graded retraction.

The same proof works for any prescribed centre row by using the corresponding primitive centre vector of the signed presentation. The two prescribed values differ up to sign by $w_0+w_1,\ 2w_0-w_1,\ 2w_1-w_0$, respectively. Each difference has a unit coordinate. Consequently on all $F\subseteq B$ a path retraction fails precisely when $d(B)\ge1$ in this length range. If $d(B)=0$ use a left inverse from the largest board. Such a spatial left inverse exists pointwise. The free old classes in a $B_k$ block are primitive and this block then has only bottom spheres. The other nonzero old sources are represented in dimension $m$ in blocks of spheres of dimensions $m-1,m$ or just $m$. Projecting to $m$-spheres with the prescribed dual degrees gives a left inverse on the old $m$-spheres. A map from the old spheres to a wedge containing lower spheres need not itself be specified by homology, but its composite with this projection is.

More generally, on a downward closed family of path boards a retraction exists in lengths at least eight if and only if for each centre edge at most one of its two triple orientations occurs anywhere in the family. Necessity uses the two individual triples and their common centre board. For sufficiency every old map is injective. For all terminals other than $B_k$ a left inverse from the full board is available. For $B_k$ choose once for each centre a homomorphism from its two-bit homology to the old group that makes its one permitted family of all-filled columns project to zero. The primitive centre families above extend to integral bases, so these assignments exist. For an unfilled pair with a possible partially filled triple, assign the value cancelling the signed remaining column after applying these centre maps. This is unambiguous even if the centre itself is missing on the pair board, because its assigned map is already fixed. Each pair has only one possible completion. All other pair values can be zero. This defines a compatible homological left inverse. The $B_k$ target blocks here have free bottom homology and zero top homology, so Hurewicz gives compatibility of the associated sphere maps. Thus the same criterion holds for spatial left inverses on this family.

### Minimum over fixed tails

For every nonzero abelian group $D$ the minimum number of vertices, counting isolates, of a fixed simple tail obstructing retraction of the graded image is
$$
 m_D(n)=
 \begin{cases}
 2& n=1\text{ or }n\ge11,\\
 4&2\le n\le7,\\
 3&8\le n\le10 .
 \end{cases}
$$
Here the only arrows are board inclusions. With no tail vertex there is only an identity. With one vertex no joining pair occurs. In $J_u,E,G,B_k$ every element in the old degree comes from the old state since the appropriate two-bit groups one degree below vanish. In $A_k$ the one-join quotient has free size-one homology and zero size-two homology. The old injection splits on the largest board. Choose integral dual cocycles there and restrict them to each smaller board, obtaining a left inverse also with arbitrary coefficients. The remaining states have zero old homology. A tail with exactly one edge has contractible old source.

For independent vertices the manuscript's inclusion result in lengths two through ten gives compatible retractions. Integral lost generators remain lost over any $D$ by naturality for each $\mathbb Z\to D$, and the surviving ones have left inverses. At length one and from eleven on, a terminal $A_0$ occurs, initially or immediately after a return at $n-1$. At a middle join $g$ the old difference is $(\nu-gv)+(gv-\mu)$. A top or bottom join to a second new vertex kills one summand or the other, but the old difference remains primitive on both branches. For example $-\mu^*$ on the top branch and $\nu^*$ on the bottom branch detect it and vanish on new boundaries, by the masks 3 and 6. This supplies the two-vertex obstruction.

The only remaining three-vertex cases are precisely the path and triangle. For $2\le n\le7$ the four-cycle of the manuscript gives the upper bound. In $A_{n-1}$ its two branches force $w_0=2w_1$ on independent coordinates with any nonzero coefficient. Indeed the relative one-join and two-join layers have no size-three homology, and the triple maps isomorphically to the $e_2,e_4$ pair layer since $A_k(0)=A_k(1)$. The old injection there survives arbitrary coefficients. This completes the minimum argument without any flatness assumption on $D$.

## Relabelling the tail vertices

The preceding fixed-tail posets have no automorphisms. If arrows are enlarged to include the automorphisms of the tail, keeping the grid fixed, the following refinements hold.

For the **triangle**, the graded retraction is still available for every coefficient group. The chain comparison for the two- and three-join layers is equivariant, using row order rather than any ordering of the tail vertices. The triangle formula for $P_{ef}$ eliminates the auxiliary edge $b$. For a filled pair its correction can be taken to be $ef t+q_e e t-q_f f t$, followed by the linear correction of the old difference. This avoids choosing a preferred tail edge in the comparison.

At $n\ge8$, allowing permutations gives the spatial obstruction on **one single object**. Use the full board with a cyclic permutation of the three tail vertices. In $B_1$ the six top symbols are permuted in two orbits of three. The invariants modulo three are spanned by the two orbit sums. Each sum already belongs to the integral kernel because each row sees every tail edge once in the orbit. The connecting map is therefore zero on the invariant subspace. On the other hand $L_F[3]\cong\mathbb Z/3$ has trivial action of a group of order three. Its generator has no invariant lift. This argument uses only cyclic relabelling and excludes even the natural spatial inclusion.

For the **path**, natural graded retractions under the interchange of leaves and all board inclusions exist for nonzero $D$ precisely in the following cases.
$$
 n\le2,\qquad\text{or}\qquad 3\le n\le7\ \text{and multiplication by }2\text{ on }D\text{ is invertible}.
$$
For every $n\ge3$, a terminal $J_3$ occurs on a no-return path exiting $A_{n-2}$. At just the row-4 centre join $g$, let $v$ be its state vertex and put $u=(g-b)v,\ o=(a-b)v$. Leaf interchange $\tau$ satisfies $\tau u=u-o,\ \tau o=-o$. On the selected old component an equivariant retraction therefore gives a group homomorphism $R:D\to D$ with $2R=\mathrm{id}$. Since every group homomorphism commutes with multiplication by two, this is a two-sided inverse. Conversely if multiplication by two is invertible, average the usual retraction with its conjugate for $n\le7$.

At $n=2$ only $A_1$ occurs. On the full path board the quotient in degree two by the old group has just unfilled pair symbols modulo the triple relations. Eliminate a private pair in row order for every triple. All remaining pair labels occur in free orbits under leaf interchange, since no disjoint pair is fixed by swapping the two leaf columns. There is no centre restriction homology in this state. The quotient is therefore a free integral module over the group ring of this involution. Choose equivariant lifts of an orbit basis. The resulting integral retraction restricts naturally from the full board and also works after any coefficient change.

At $n=1$ the following strict retractions onto the old graph work even with tail automorphisms. In the triangle send a join vertex to its opposite tail edge $q_e$. In the path apply this rule at leaf joins, and send each outer centre join to the unique compatible grid edge. Send the middle centre join to either fixed grid edge. All one-join simplices extend by these vertex assignments with the old graph fixed. In the triangle send each joining pair along the two-edge path between its images through a single fixed grid vertex. In the path a pair involving a centre runs along the corresponding old edge. Send each pair of leaf joins by the two-edge path through the grid image of its unique hypothetical completing centre. The loop around every triple lies in a tree and extends there, with the extensions made consistently under tail permutations. Each triple orbit is free. These definitions work on every board by restriction.

For $2\le n\le7$ the triangle diagram has only $n$-sphere wedges up to equivalence, and the same holds for the path at $n=2$. Thus the asserted integral equivariant retractions in this range give spatial retractions in the based homotopy category by degrees. The path has no equivariant spatial retraction over integral homology starting at $n=3$. Its equivariant **inclusion alone** through length seven still comes from the actual old source. The fixed-tail minimum with relabellings has the additional value 3 in lengths three through seven when multiplication by two is not invertible. For the lower bounds here the independent-vertex homological retractions can be taken equivariantly. In lengths three through ten the old dual and filling prescriptions depend only on occupied rows, and the two-column old degree is generated by old classes. For $n=3$ this uses the same labelled chain calculations on $A_2,J_3,J_6$ without needing equivariant choices of nullhomotopies.

## Two changes of category

There are two further short consequences if the tail graph itself is allowed to change.

First, on the mixed path-to-triangle diagram a single arrow already obstructs a graded retraction for $n\ge3$. In the $J_3$ example at the row-4 centre join, the class $(g-b)v$ maps to the triangle old class $(c-b)v$ by the boundary of $cgv$. The path old component maps only to the span of $(a-b)v$. These are independent over every nonzero coefficient group. At $n=2$ the mixed model has no centre layer or $c$-centre layer and all triple boundaries involve only unfilled pairs. Its old parts split simultaneously. At $n=1$ one can keep the preceding path retraction on the path subcomplex and fix the whole triangle old graph. A new edge from $c$ to a centre join maps to the old edge from $c$ to the chosen grid image of that centre, and each new triangle with one such join maps into this edge. These are all the additional simplices.

Second, for **varying tail graphs on three fixed vertices, with the joins fixed**, there is a cospan obstruction in every length. Take the two one-edge tails $a=zx$ and $b=zy$ with common upper tail $P_3=\{a,b\}$. Use the top join $f$ to $y$ and bottom join $h$ to $x$. Let $v$ be the ordered product of vertical differences in the first $n-1$ columns, allowing the empty product. With $\mu,\nu$ the upper and lower verticals in the last column put
$$
 w=(\nu-\mu)v,\qquad Z=f\nu v-h\mu v-fhv .
$$
Direct deletion gives $\partial Z=w$. The two cycles $Z-aw,\ Z-bw$ come from the two one-edge tails, where the old groups are zero. Their difference in the common upper object is the nonzero old class $(b-a)w$. Indeed the term using $a$ and alternating verticals ending in $\mu$ is maximal. No two unused grid vertices are adjacent, $f$ meets $\mu$, and $h,b$ meet $a$. The dual cochain gives a unit. A natural retraction would kill both images and fix their difference. Two or fewer tail vertices cannot give such a failure with the board fixed, since the only nontrivial enlargement then ends at a contractible old source.

For **one single arrow** with the joining edges fixed, the sharp minimum for failure in degree $n$ is four external vertices at $n=1,2$, and three at $n\ge3$. The proof in the accompanying manuscript fragment single-arrow.tex makes both old images nonzero. Its upper bound uses only explicit grid chains and maximal matchings. In the four-vertex construction add an isolate $u$ and change the endpoint of $f$ above to $u$. Then $b$ avoids $Z$, so the cycle $Z-aw$ alone witnesses the obstruction after adding $b$. Retaining $xy$ throughout gives a nonzero lower old group. In the three-vertex construction a cycle in the final three columns avoids the bottom right corner and still has a maximal term. The lower bound at lengths one and two uses edge-coordinate extraction relative to a common tail edge.

## Independent finite checks

The two accompanying programs use Python 3.9 or later with assertions enabled. Both are self-contained within this directory. Neither imports any manuscript software or reads precomputed matrices.

~~~sh
python3 -B gate_check.py
python3 -B direct_check.py
~~~

The first groups the 512 boards into 50 sets of triple placements. For $1\le s\le8$ it builds the path and triangle integer matrices by the two different signed expressions above, checks that the centre substitution sends the former to the latter, computes their Smith diagonals by integer Euclidean operations, and checks ranks modulo three. It checks that the old coordinates generate the prescribed subgroups and that a primitive path torsion generator is nonzero in the triangle quotient. It also checks the cyclic relabelling and the smallest upper-board sizes for the two thresholds. The six possible permanents $0,1,2,3,4,6$ have counts $265,150,69,18,9,1$.

The second enumerates all matchings of the actual grid with the full variable tail and joining edges at lengths one through five. It compares two routes to the exact label counts and checks the absolute integral ranks at $5\cdot2\cdot512=5120$ fixed-tail boards against the small terminal formulas. Independently it appends columns using compatible matchings and cancels only equal-mask unit pairs, with no state matrices in the construction. At lengths six through eleven it checks the full and six single-deletion boards for each tail. The two full boards at length eight have free ranks $438,16$ for the triangle and $484,10$ for the path in dimensions 8, 9, with two copies of $\mathbb Z/3$ in dimension 8 in both cases. At eleven the two minimal labelled counts each require twelve 13-cells in total. The captured results are in gate-results.txt and direct-results.txt. The finite tests do not establish naturality or the unbounded assertions, which use the preceding arguments.
