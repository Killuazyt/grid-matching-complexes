# Exact images for edgeless tails and the minimum number of added vertices

## Statement and scope

Let $U=\mathcal M(G_\ell)$. Let $H$ be an edgeless finite graph, possibly empty, and let $F$ be any set of edges from the last column to $H$. Write
$$
 i_F:U\longrightarrow X_F=\mathcal M(G_\ell\cup F\cup H),
 \qquad S=\{r\in\{1,2,4\}\mid F\text{ meets row }r\},
 \qquad m_F=\nu(F).
$$
Here $1,2,4$ are row **bits**, and $m_F$ is the matching number of the bipartite graph of joining edges alone. Let $J$ denote the wedge of return spheres of the manuscript, called $A$ in the proposal.

The following conclusions hold.

1. For every $\ell\ge1$, the image and the kernel on reduced integral homology are free direct summands, computed by the table below. The same coordinates work with every fixed coefficient group.
2. For $\ell\ge4$, using the direct four-column start in the companion report, a single based sphere decomposition of $U$ works for every $F$. For each $F$ the inclusion has the following form up to based homotopy equivalences.
   $$
    R_F\vee K_F\longrightarrow R_F\vee C_F,\qquad
    (1_{R_F},0).
   $$
   Here $R_F$ and $K_F$ are complementary coordinate subwedges in the one fixed decomposition of $U$. The first maps by the wedge inclusion and the second maps trivially. One can take $C_F$ to be the homotopy cofiber of $R_F\to X_F$. The notation $K_F$ describes the summand of the domain mapped trivially. It does not assert an identification with the homotopy fiber.
3. For $\ell\ge10$ the image is exactly the return summand if and only if
   $$
    1,4\in S,\qquad m_F\ge2,\qquad
    \bigl(\ell\in\{10,11\}\ \text{or}\ 2\in S\bigr).
   $$
   Two additional isolated vertices suffice for every tail, and this number is best possible as a uniform guarantee. For an edgeless tail, the least number of joining edges for equality is two at lengths ten and eleven and three at every larger length.
4. The common return summand has a natural retraction. In contrast, a retraction onto the **entire varying image** for edgeless tails exists naturally on integral homology for $2\le\ell\le10$ and fails for $\ell=1$ and every $\ell\ge11$. Thus eleven is the first obstruction in the proposed range.

The proof for homology uses only the labelled chain equivalences of the manuscript. The unsuspended topological version uses the level equivalences in the companion report. An alternative at $\ell\ge10$ using only the original threefold suspension appears below.

## The table

Follow a path of the labelled transitions, counting multiplicity. If it has $j$ positive-time visits to $J_7$, the ordinary spheres at its terminal state have dimension $\ell+j-1$. Let $b_k=\lfloor(2k+2)/3\rfloor+1$ and $\epsilon_k=\mathbf 1_{k\equiv2\bmod3}$. The following table gives the rank of the old homology surviving per terminal copy. A reflected state uses the reflected row set. The terminal $G$ in the table denotes the state, rather than a graph.

| State | Rank of the image |
|---|---|
| $J_7$ | $1$ |
| $J_3$ | $\mathbf1_{4\notin S}$ |
| $J_6$ | $\mathbf1_{1\notin S}$ |
| $E$ | $\mathbf1_{S\subseteq\{4\}}$ |
| $\overline E$ | $\mathbf1_{S\subseteq\{1\}}$ |
| $G,\overline G$ | $\mathbf1_{S\subseteq\{2\}}$ |
| $D,C_k$ and reflections | $0$ |
| $B_k,\overline B_k$ | $b_k$ if $S=\varnothing$, $\epsilon_k$ if $S=\{2\}$, and $0$ otherwise |
| $A_k$, $m_F\le1$ | $b_k$ |
| $A_k$, $m_F\ge2,\ S=\{1,4\}$ | $\epsilon_k$ |
| $A_k$, $m_F\ge2,\ S=\{1,2\}$ or $\{2,4\}$ | $1$ |
| $A_k$, $m_F\ge2,\ S=\{1,2,4\}$ | $0$ |

Subtract each entry from the ordinary rank of its state to obtain the kernel rank. The table depends only on the rows touched and on whether two disjoint joining edges exist. It does not depend on the number of other incidences.

## Why it suffices to work state by state

In the labelled model let $W$ be a terminal summand and $W^F$ its result after installing $F$. Before forgetting labels, the comparison with a column construction commutes with the inclusion of the old space. It also commutes with installing further edges. Thus the inclusion is a wedge of the maps $W\to W^F$ in the topological model and a direct sum of the corresponding chain maps in the algebraic model.

For a simultaneous description, an old nonbasepoint cell $z$ acquires a cell $Lz$ for each matching $L\subseteq F$ avoiding its label. Its dimension increases by $|L|$. Deleting a joining edge uses the inclusion of the corresponding old levels, and the remaining differential is the signed old differential. In particular, with a joining edge $f$ first,
$$
 d(fz)=z-f\,dz.
$$
Two disjoint joining edges give the usual alternating difference over an old cycle. These formulas are just the successive cone operation. For the genuine unsuspended complex, collapsing the cone on all attachment-only faces with apex at the fixed first-column grid edge gives this model naturally. The common basepoint convention is valid for $\ell\ge4$ in the direct proof. For chains in smaller lengths one uses the augmented grading of the manuscript.

Write $d$ for the dimension corresponding to old state degree zero after shifts. In the direct model $d=\ell+j-a(W)-1$, which is at least two for $\ell\ge4$. All degree-one-homology states have $H_d(W)=0$. No new cells of dimension $d$ are created, so $W^F$ is $d$-connected in those cases. A map from a sphere of dimension $d+1$ to $W^F$ is null exactly when its homology class is zero, by Hurewicz. For states with homology in degree zero the identical assertion holds in dimension $d$. This is the justification for passing from the chain calculations below to nullhomotopies of the specified sphere maps.

## Two elementary operations

If a cycle $z$ lies in a level avoiding the row of $f\in F$, then $z=d(fz)$ in the enlarged model. More generally suppose $dx=dy=v$, $dv=0$, and $x,y$ avoid the rows of $f,g$, respectively. Then
$$
 d(fx-gy)=x-y-(fv-gv).
$$
If there is a path from $f$ to $g$ in the matching complex of the joining edges avoiding the label of $v$, the difference $fv-gv$ bounds by summing the signed two-edge cells over $v$. This proves that $x-y$ bounds. A single disjoint pair is a path of length one.

For the converse, an old cochain given by a single generator in degree one detects a splitting if the generator has coefficient zero in every old degree-two boundary and its mask contains all of $S$. Its extension by zero is a cocycle, since no crossing cell can have that old generator in its boundary. When its pairing with an old cycle is $1$ or $-1$, this detects a primitive infinite cyclic summand. In the topological model send the old degree-$d$ skeleton to a point and map the distinguished $(d+1)$-cell with degree $1$ or $-1$ to $S^{d+1}$, sending the other cells of that dimension to the point. Extend over old $(d+2)$-cells using the vanishing boundary coefficient. All these top cells have full label, so the map is constant on every old level avoiding a joining edge. It extends constantly over all new cones. This constructs the desired retraction at the level of spaces.

## Calculation of the simple states

The state $J_7$ cannot acquire a crossing cell. A $J_3$ is killed precisely by touching row $4$, and the reflected assertion holds for $J_6$. The two representatives $x_5,x_6$ in $E$ are homologous. Either a row-$2$ edge or a row-$1$ edge kills the generator. With neither present, both cells and their relation are unchanged. Reflection gives the other case.

In $G$ the cycle $e_1-e_2$ represents the same class as $e_6-e_2$. These representatives lie in masks $3,6$. Either outer row kills the class. If only row $2$ is touched, the dual of $e_2$ detects it. In $B_k$ each of the levels $3,6$ maps onto ordinary homology. At mask $5$ the image is the span of $w_0,\ldots,w_p$. Only the extra $w_{-1}$, present precisely for $k\equiv2\bmod3$, can survive a row-$2$ edge alone. Its coefficient on $\beta_0$ is one. In this state $\beta_0$ has mask $2$ and occurs in no degree-two boundary, giving the detector. The acyclic states contribute no old image.

## The $A_k$ calculation

Use the notation of the manuscript. In particular $\lambda=k\bmod3$, $p=\lfloor(2k+1)/3\rfloor$, and $I=\{1,\ldots,p\}$ unless $\lambda=2$, when $0$ is also included. Recall
$$
 da_i=dg_i=v_i,\qquad d\beta_i=v_i\quad(i\in I),\qquad
 w_i=[g_i-a_i],\qquad [\beta_i-a_i]=w_{i-1}\quad(i\in I).
$$
The latter includes $w_{-1}$ when it exists. The masks of $a_i,g_i,\beta_i$ are $3,6,5$, respectively. Each $v_i$ has mask zero except $v_0$ when $\lambda=1$, which has mask $2$.

### At most one disjoint joining edge

If $m_F\le1$, there are no two-edge cells and the new cones are attached independently. All three proper two-bit restrictions of $A_k$ have zero degree-one homology. The long exact sequence of the pair shows that none of the old degree-one homology is killed. More precisely, the kernel is the sum of the images from the individual attached levels, hence zero. The masks $3,6$ are acyclic and the only possible homology at mask $5$ is free in degree zero. Thus the larger group contains the old one primitively.

In the topological model each of these attaching levels is contractible or a wedge of $d$-spheres, and its map into the $d$-connected $W$ is null. Extending the identity over the independent cones yields a retraction. Equivalently, each attachment splits as a wedge with the suspension of its attaching level.

### Both outer rows and no middle row

Take disjoint edges $f_1,f_4$ in the outer rows. The pairs $g_i,a_i$ use them respectively. The one-edge path between the two joining edges is allowed over every $v_i$, **including $v_0$ of mask $2$**. Therefore all $w_i$ for $0\le i\le p$ die. There is no unused middle-row edge with which to cone $\beta_0$ when $\lambda=2$. This generator has mask $5$, blocks both outer rows and occurs in no old degree-two boundary. Its dual detects $w_{-1}$ and vanishes on all other $w_i$. The exact residual rank is $\epsilon_k$, with a split sphere when it is one. This case is the source of the exceptional lengths in the criterion.

### Two rows including the middle

If $S=\{2,4\}$ and $m_F\ge2$, choose disjoint joining edges of these two rows. Apply the path calculation to $\beta_i-a_i$ over $v_i$ for all $i\in I$. Every such $v_i$ has mask zero. This kills all basis vectors except $w_p$. The old generator $\nu$ of mask $6$ occurs in no degree-two boundary, and its dual evaluates to one on $w_p$ and zero on the others.

If $S=\{1,2\}$, use $g_i-\beta_i$ for $i\in I$. The relations killed are the consecutive differences $w_i-w_{i-1}$. Their quotient is infinite cyclic. The negative dual of $\mu$ of mask $3$ evaluates to one on every $w_i$, including $w_{-1}$ if present. It detects the remaining copy. These arguments also cover $k=0$, where the list of differences is empty.

### All rows and at least two disjoint joining edges

Choose one joining edge in each row, retaining a disjoint pair. The three chosen edges do not all have the same external endpoint. Their matching complex is connected. Its one-skeleton is either a triangle or a path on three vertices. Thus every $w_i$ based at a mask-zero vertex dies by the path calculation, and so does $w_{-1}$ if it exists.

The one exception to the mask-zero assertion is $v_0$ when $\lambda=1$. Here $p\ge1$ and the relation $w_0=[\beta_1-a_1]$ gives a representative based at $v_1$, whose mask is zero. Apply the same path calculation there. In particular the criterion does **not** require distinct neighbors of the two outer rows when a middle-row edge connects the two choices.

## A simultaneous basis and the homotopy form of the inclusion

For each $A_k$, use
$$
 u_0=w_0,\qquad u_i=w_i-w_0\quad(i\ne0),
$$
including $i=-1$ when present. This is an integral basis. The three possible rank-one detectors in the previous calculation are the sum of all coordinates, the $p$-th coordinate, and the $(-1)$-st coordinate in the $w$-basis. In the new basis these select $u_0,u_p,u_{-1}$, respectively. When $p=0$, the first two detectors coincide on old homology and both select $u_0$. Use the indicated $w$-basis for $B_k$, and the ordinary bases in the other states. The kernel for **every** $F$ is a coordinate subgroup in this one basis. Under $F\subseteq F'$ its indexing set increases. The inclusions on the images are the corresponding coordinate projections.

Choose the sphere representatives in the old realization once. Hurewicz and the calculation above make the discarded sphere maps null in every corresponding enlarged state. The surviving maps have retractions, either by the independent cone calculation, by the explicit sphere detectors, or by an unchanged state. To see the wedge conclusion directly for a detector, let $z$ be its distinguished cell. Remove that open cell in the old $(d+1)$-skeleton. The old $(d+2)$-cells can be attached avoiding $z$. Indeed in the examples the remaining $(d+1)$-cells still fill all degree-$d$ generators. For $A_k$ one of the two filling bases $a_i,g_i$ remains, for $B_k$ the $a_i$ remain, and for $G$ the cell $e_1$ remains. This smaller skeleton is $d$-connected, and every required boundary cycle is realized there by Hurewicz. The realization lemma permits this choice. Since no new cone uses $z$, the full enlarged state is obtained by attaching just $z$ to its complement. Its attaching map is null since the smaller skeleton is $d$-connected. The prescribed old surviving sphere projects to this sphere with degree a unit. Replacing the sphere injection in the wedge by the prescribed one is a homology equivalence and hence a homotopy equivalence. If different detectors require different point-set choices, the realization lemma supplies level equivalences inducing the identity chain maps. The old sphere coordinates are preserved by Hurewicz.

One can avoid these choices entirely. For a rank-one detector let $s:S^{d+1}\to W^F$ denote the surviving sphere with its retraction and use the cofiber $C_s$. The state $W^F$ is $d$-connected and has dimension at most $d+3$. In $A_k$ every old degree-one cell uses two bits, and in $B_k,G$ every such cell uses at least one. The degree-two cells block all rows. The map $S^{d+1}\vee C_s\to S^{d+1}\times C_s$ is $(2d+1)$-connected. Since $d\ge2$, both $\dim W^F\le d+3\le2d+1$ and $\dim S^{d+1}+1\le2d+1$. Relative compression on the mapping cylinder gives the desired wedge splitting with the specified incoming sphere, exactly as in the proposal. This proves the homotopy form for all $\ell\ge4$ with the direct start.

For readers retaining only the frozen three-suspension construction, the same arguments first give the suspended block form. For $\ell\ge10$ it descends as follows. The source dimensions are at most $\ell+\lfloor\ell/10\rfloor-1$, which is at most $\lfloor3\ell/2\rfloor-4$. The latter is at most twice the matching-number connectivity bound for $X_F$. Thus a suspended null sphere into $X_F$ was already null. The surviving retraction descends by Freudenthal since $R_F$ is at least $(\ell-2)$-connected and $\dim X_F\le h-1\le2\ell-5$. The identity on the selected source spheres descends by injectivity. For the wedge conclusion use the uniform connectivity estimate of the companion report with $r=0$, which gives $\operatorname{conn}X_F\ge\ell-2$. The product-wedge compression now has strict slack. All source coordinates can be fixed before choosing $F$.

## Exact rank series

Let $\alpha_F(x),\beta_F(x)$ be the generating series in $k$ of the $A_k,B_k$ image ranks in the table. They are among $0$, $1/(1-x)$, $x^2/(1-x^3)$, and $b(x)=s(x)+1/(1-x)$, where $s(x)=(x+x^2)/((1-x)(1-x^3))$. Let $j_3,j_6,e,\bar e,g$ be the image ranks of $J_3,J_6,E,\overline E,G$. Put
$$
 D_F(x)=1+x\alpha_F(x)
 +x^2s(x)\frac{j_3+j_6+x^2(e+\bar e)+2x^3(g+x\beta_F(x))}{1-x-x^3}.
$$
Then in degree $\ell+j-1$, for $\ell\ge1$ and $j\ge0$, the image and kernel ranks are respectively
$$
 [x^\ell]D_F(x)\left(\frac{R(x)}{Q(x)}\right)^j,\qquad
 [x^\ell]\left(\frac{P(x)}{Q(x)}-D_F(x)\right)
                \left(\frac{R(x)}{Q(x)}\right)^j .
$$
To check the formula, decompose a path into $j$ first returns and a suffix with no return. The empty suffix contributes one, and a stop in the $A$ family contributes $x\alpha_F$. Reaching each of $J_3,J_6$ contributes $x^2s$. Starting from these two states, the two suffix series $L_3,L_6$ obey
$$
 \begin{aligned}
 L_3&=j_3+xL_6+x^2e+x^3(L_3+g+x\beta_F),\\
 L_6&=j_6+xL_3+x^2\bar e+x^3(L_6+g+x\beta_F).
 \end{aligned}
$$
All no-return stops in $C_k,D$ have zero image. Summing gives the displayed $D_F$. For $F=\varnothing$ this reduces to $P/Q$. For full row coverage with $m_F\ge2$ it is $1$.

## Optimality and the missing middle row

If either outer row is missed, a $J_3$ or $J_6$ survives in degree $\ell-1$, since $A_{\ell-2}$ reaches both with positive multiplicity for $\ell\ge3$. If $m_F\le1$, the no-return $A_{\ell-1}$ survives in that degree. Neither case can attain the minimum.

When both outer rows are touched, the middle row is missed, and $m_F\ge2$, the table gives exactly
$$
 D_F(x)=1+\frac{x^3}{1-x^3}=\frac1{1-x^3}.
$$
Hence the extra image above the return contribution has rank
$$
 \sum_{b\ge1}[x^{\ell-3b}]\left(\frac RQ\right)^j
$$
in degree $\ell+j-1$. At $\ell=10,11$ these terms all vanish. At $\ell=12$ there is one extra sphere of degree eleven, from $A_{11}$. For every $\ell\ge13$, taking $b=1$ and $j=1$ gives a positive term, since every coefficient of $R/Q$ in degree at least ten is positive. Equivalently, a first return at $\ell-3$ followed by three steps to $A_2$ gives the extra summand. This proves necessity as well as sufficiency of the criterion in the statement.

For an arbitrary tail $H$, adjoin two new isolated vertices $x,y$, join row $1$ to $x$, row $4$ to $y$, and row $2$ to $x$. At lengths ten and eleven the last edge may be omitted. The graph with these new vertices and the grid is disjoint from the old tail. Its inclusion is the edgeless-tail inclusion joined with $\mathcal M(H)$. Using the natural join quotient, this is the smash of the calculated arrow with $\mathcal M(H)^\diamond$. Its old image is exactly the return summand, with arbitrary coefficients. Adding further joining edges preserves equality because the inclusion factors through this one and the common summand still retracts. With one added isolated vertex and an initially empty tail, $m_F\le1$ for every $F$. The full $A_{\ell-1}$ survives. This proves uniform optimality.

## The first obstruction to naturality of the whole image

All maps in this paragraph are induced on reduced integral homology. A natural retraction onto the varying image would consist of retractions $H_*(X_F)\to\operatorname{im}(i_F)_*$ commuting with inclusions, where the maps on the right are restrictions of the maps on the left.

Consider a single terminal $A_0$. Write its old generators as $v,\mu,\nu$, with $d\mu=d\nu=v$ and masks $0,3,6$. Let $F_0$ consist of $f_2$ to one added vertex. Let $F_1,F_4$ each extend $F_0$ by one edge in the indicated outer row to a different vertex from the endpoint of $f_2$. In $W^{F_0}$ the old generator is
$$
 w=[\nu-\mu]=[\nu-f_2v]+[f_2v-\mu].
$$
The first term dies in $W^{F_1}$, the second in $W^{F_4}$, by the disjoint-pair calculation. The old generator survives in **both**, by the two-row computation. Any natural retraction must send the first term to an old image class whose $A_0$ coordinate is zero, because the old $A_0$ coordinate maps injectively into the first enlargement. The other term must also have zero retracted $A_0$ coordinate by the second enlargement. Their sum is already the old generator, a contradiction.

This argument survives the presence of other states. The simultaneous labelled splitting is a direct sum for the whole three-object diagram, and the $A_0$ coordinate cannot be canceled by the other summands. It also works over every nonzero coefficient field. A terminal $A_0$ occurs exactly one step after a terminal $J_7$. The initial $J_7$ gives length one. The positive-time $J_7$ terms occur for all lengths at least ten and no earlier. Thus the obstruction occurs at length one and at every length at least eleven. The length-one example is the ordinary three-vertex path with one edge attached at its middle followed by either of the two outer attachments described above.

For completeness, there is a natural retraction of the entire homology image when no $A_0$ occurs. For $A_k$ with $p\ge1$, the duals of $u_0,u_p,u_{-1}$ when present can be represented by $-\mu^*,\nu^*,\beta_0^*$. They extend by zero whenever their distinguished mask contains all touched rows. Other coordinates survive only for $m_F\le1$. For each old coordinate cochain and each crossing row, its restriction to the corresponding proper level is a coboundary because that level has zero degree-one homology and free degree-zero homology. Choose a primitive once for each such restriction, using the zero primitive whenever the restriction is identically zero. For independent cones these primitives define extensions on their cone cells by the formula $d(fz)=z-fdz$. There are no two-edge cells to impose compatibility. If a coordinate persists to $m_F\ge2$, every edge then lies on a row blocked by its distinguished cell, so these prescriptions agree with extension by zero. For $B_k,G$ the surviving one-dimensional detectors already extend by zero, and for $J_S,E$ surviving states are unchanged. Combining the coordinate functionals gives the required natural retraction onto the image diagram. The same proof applies to the original suspended model and hence to integral homology at lengths two and three.

This distinction leaves the common $J_7$ retraction and its complementary functor intact for every length in the proposal.
