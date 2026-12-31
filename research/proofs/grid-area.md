# A flow from matching homology and its area obstruction

**[PROVED, internal review]** Let $G$ be a finite simple graph on $V$ with
$|V|=3k+2$, $k\ge1$. Work over $F=\mathbb F_3$. Write $M(G)$ for the matching
complex, $Z_1(G)$ for the ordinary graph cycle space over $F$, and $\det(V)$ for
the one-dimensional space $\bigwedge^{|V|} F^V$. We use the vertex names for the
standard basis vectors. Ordering $V$ identifies $\det(V)$ with $F$, and changing
that order acts by its sign.

**Theorem.** There is a natural map
$$
 \eta_G:\widetilde H_k(M(G);F)\longrightarrow \det(V)\otimes Z_1(G).
$$
For a rectangular grid $G=P_m\square P_n$ with $m,n\ge4$ and $mn\equiv2\pmod3$, its
image, after fixing the orientation of $V$, consists exactly of the sums of
oriented unit-square boundaries whose coefficients sum to zero. In particular its
rank is
$$
 (m-1)(n-1)-1.
$$
For $G=P_2\square P_{3q+1}$, $q\ge1$, the image consists of flows whose square
coefficients are constant on each successive group of three squares, and its rank
is $q$. For a path the image is zero.

## The sign coordinate

For a set $W$ of size $3r+1$, write $K_W$ for the complete graph. There is a
natural map
$$
 \delta_W:\widetilde H_{r-1}(M(K_W);F)\longrightarrow\det(W)
$$
sending
$$
 \gamma(a_1,b_1,c_1,\ldots,a_r,b_r,c_r)
  =\mathop{*}_{i=1}^r (a_i b_i-b_i c_i)
 \quad\text{to}\quad
 a_1\wedge b_1\wedge c_1\wedge\cdots\wedge
 a_r\wedge b_r\wedge c_r\wedge d ,
$$
where $d$ is the unused vertex, juxtaposition denotes an unoriented graph edge and
$*$ concatenates oriented matching chains.

For $r\ge2$ this is an isomorphism. The integral group is $\mathbb Z/3$ by [Bouc's
theorem, in Jonsson's formulation, Theorem
4.2](https://arxiv.org/pdf/1203.5641#page=13). The connectivity theorem and generating orbit in
[Shareshian and Wachs, Theorem 1.1](https://arxiv.org/pdf/math/0409054#page=3) and [Lemma
2.5](https://arxiv.org/pdf/math/0409054#page=16) give vanishing one degree lower
and generation by the indicated products. The universal coefficient theorem gives
the same one-dimensional space over $F$. The transposition of $a_1,c_1$ negates a
nonzero generator. Since transpositions are conjugate, the action is the sign
representation, so the displayed normalization is consistent. We also use
generation by the $r$-triple products for the bottom homology of $M(K_{3r})$ over
$F$, from the same two results.

For $r=1$, the three connected components of $M(K_4)$ correspond to the three
perfect matchings. Its reduced $H_0$ is the augmentation kernel in $F^3$. Quotient
by the line spanned by $(1,1,1)$ inside that kernel. The quotient is the sign line
of the three components. A transposition of two graph vertices interchanges two
components, so this is also the sign line of the four vertices. The difference of
two components survives, and the same normalization works. For $r=0$ send the
augmented empty matching to the unique vertex of $W$.

## First and second projections

On oriented matching chains let $\rho_e$ put the edge $e$ first with the sign of
the permutation and then delete it, sending a matching without $e$ to zero. The
graph edge itself is unoriented. We have $\rho_e\partial=-\partial\rho_e$, and
$\rho_f\rho_e=-\rho_e\rho_f$ for disjoint edges. Extend graphs to complete graphs
on the indicated sets whenever required.

For a class $z$ and a directed edge $e=(u,v)$ put
$$
 \eta(e)=u\wedge\delta_{V\setminus\{u\}}
             \big((j_v)_*\rho_e z\big),
$$
where $j_v$ adds $v$ to the vertex set of $K_{V\setminus\{u,v\}}$ by inclusion into
the larger complete graph. This is antisymmetric in $u,v$. Indeed it suffices to
check on a product of $k$ triples on $V\setminus\{u,v\}$. Its coordinate is the
determinant of the ordered list consisting of $u$, the triples and $v$. Exchanging
the endpoints changes its sign.

The outgoing sum at a vertex $u$ vanishes. On a cycle representative write
$z=z_0+\sum_v uv*z_v$, where $z_0$ uses no edge incident to $u$. The terms in its
boundary avoiding $u$ give $\partial z_0+\sum_v z_v=0$. After inclusion into the
complete graph on $V\setminus\{u\}$ and application of the sign coordinate, this
gives the required relation. Hence $\eta$ takes values in the stated cycle space.
Relabelling is natural with the determinant factor. Adding edges on the same vertex
set extends the resulting flow by zero on the added edges.

For two disjoint directed edges $e=(u,v)$ and $f=(a,b)$ put
$$
 \lambda(e,f)= -u\wedge v\wedge a\wedge b\wedge
       \delta_{V\setminus\{u,v,a,b\}}\big(\rho_f\rho_e z\big).
$$
The value is zero on intersecting edges. Reversing one orientation negates the
value. Interchanging $e,f$ also negates it, since the two projections anticommute
and the two blocks of two vertices commute in the determinant.

**Divergence identity.** For every $w\notin\{u,v\}$,
$$
 \sum_{x:\,wx\in E(G)}\lambda(e,(w,x))=\eta(e). \tag{1}
$$

To verify this, extend to the complete graph, where the new coefficients are zero
on the original class. Both sides depend linearly on the homology class of $\rho_e z$ on the remaining $3k$ vertices. Test on a product of $k$ triples and put the
triple containing $w$ first, writing the product as $(ab-bc)*\gamma'$ with
$\gamma'$ supported on the ordered list $R$ of length $3(k-1)$. The determinant for
$\eta(e)$ is ordered as $(u,a,b,c,R,v)$. For the projection on $ab$ the list is
$(u,v,a,b,R,c)$. Moving $v$ and $c$ uses $3k+3(k-1)$ transpositions, an odd number,
which is cancelled by the minus sign in $\lambda$. The projection on $bc$ has the
opposite coefficient because cyclically permuting $a,b,c$ is even. Thus the flows
on $(a,b)$ and $(b,c)$ are $+1,-1$ times the original determinant. Their outgoing
sums at $a,b,c$ are $1,-2,1$, all equal in $F$. This proves (1), including $k=1,2$
by the small sign coordinates above.

An immediate obstruction is that $\eta(e)\ne0$ requires **every component of
$G-\{u,v\}$ to have order divisible by three**. Sum (1) over that component. The
incident terms cancel in pairs.

## Why signed area vanishes

Represent the grid in the plane with edges of unit length. Let
$$
 \mathcal F=\{(x,y)\in\mathbb R^2\times\mathbb R^2:x\ne y\}.
$$
Choose one orientation on each graph edge. After fixing an order of $V$, use scalar
coefficients and take the following cubical $2$-chain of ordered pairs in $\mathcal F$,
$$
 \Lambda=\sum_{(e,f)}\lambda(e,f)\, e\times f.
$$
The sum includes both orders of every pair of disjoint edges. Each product lies in
$\mathcal F$ by planarity of the drawing. For an edge $e$ let $W_e$ be the
$0$-chain consisting of all vertices except its endpoints, with coefficient one.
Equation (1) says $\partial\sum_f\lambda(e,f) f=-\eta(e)W_e$. Using antisymmetry
and the product boundary sign gives
$$
 \partial\Lambda=\sum_e\eta(e)\bigl(e\times W_e+W_e\times e\bigr)
                 =:\mathcal R(\eta). \tag{2}
$$

For any integral graph cycle $\xi$, the same expression $\mathcal R(\xi)$ is an
integral $1$-cycle. To see this, expand $W_e=\sum_{w\in V}w-u-v$ for $e=(u,v)$ in
the ambient product. The terms with $\sum_w w$ vanish by $\partial\xi=0$, and the
remaining boundary terms are sums of $2(u\times u-v\times v)$ weighted by $\xi(e)$,
again zero. This calculation only uses the ambient product to perform a formal
cancellation of vertices. The actual $1$-chain is in $\mathcal F$.

Map $\mathcal F$ to $S^1$ by $(x,y)\mapsto(x-y)/\|x-y\|$. For a counterclockwise
unit-square boundary $Q$, the integral cycle $\mathcal R(Q)$ has winding number
**two**. Each vertex outside the square contributes zero, since the entire
square misses it and its interior excludes it. At the
lower left corner the right and top edges take the direction from right to up. The
two incident edges are omitted. Thus the angular change is a positive quarter turn,
and rotation gives the other three cases. Interchanging the factors adds a constant
half turn to the direction and therefore gives the same change. The four corners
give two full turns in total.

Every grid cycle has a unique expansion $\eta=\sum_Q h_Q Q$ over $F$ in these
oriented boundaries. The boundaries are independent, for example by removing the
topmost occupied row of faces, and their number is the dimension of the graph cycle
space. By (2), the image of $\mathcal R(\eta)$ in $H_1(S^1;F)$ vanishes. Reducing
the integral winding calculation modulo three gives $2\sum_Q h_Q=0$, proving the
claimed upper bound.

## Sharpness in all rectangles

A $C_{3b+2}$ together with a partition of its complementary vertices into $P_3$
paths yields a flow supported on that cycle, with nonzero constant coefficient in
its cyclic orientation. Take the join class in [the detection proof](detection.md).
Projection on a cycle edge gives a generator on $M(P_{3b})$ times the remaining
triples, so its sign coordinate is nonzero. Projection on a path edge leaves the
third vertex of that triple unused, together with the vertex added back when
forming $\eta$. The edge between these two vertices cones off the projected chain
in the target complete graph. This proves the assertion by the zero-divergence
identity.

For $m,n\ge4$, transpose the grid if necessary so that $m\equiv1$ and $n\equiv2$
modulo three. We give a small explicit certificate using only $C_8$ boundaries. In
a block label a vertex $ij$ by row and column, starting with $11$ in the upper
left. Label a unit square by its upper-left vertex. A face triple in the table
means the boundary of the union of those squares, directed consistently with the
chosen orientation of square boundaries. Each displayed path uses three vertices in
order.

| Block | Squares | Complementary paths |
|---|---|---|
| $4\times5$ | $11,12,21$ | $41\,42\,43\quad24\,34\,33\quad14\,15\,25\quad35\,45\,44$ |
| $4\times5$ | $11,12,22$ | $31\,41\,42\quad34\,44\,43\quad25\,35\,45\quad15\,14\,24$ |
| $4\times5$ | $11,21,22$ | $41\,42\,43\quad13\,14\,15\quad25\,24\,34\quad35\,45\,44$ |
| $4\times5$ | $11,12,13$ | $15\,25\,35\quad34\,44\,45\quad32\,31\,41\quad33\,43\,42$ |
| $7\times5$ | $21,31,41$ | $11\,12\,13\quad15\,14\,24\quad23\,33\,34\quad25\,35\,45\quad44\,43\,53\quad55\,54\,64\quad65\,75\,74\quad62\,61\,71\quad63\,73\,72$ |

Let a linear functional on the square coordinates annihilate the image, with
weights $h_{ij}$. On the $4\times5$ block the first three entries give
$h_{12}=h_{21}=h_{22}$ by subtraction, and then $h_{11}=-2h_{12}=h_{12}$. The two
reflections give the same conclusion at every corner. The upper and lower corner
blocks overlap on the middle row of squares, so the left half is constant and the
right half is constant. The fourth entry forces these two constants to be equal.

On a $7\times5$ block use the first four and last four rows as separate $4\times5$
blocks. Each cover extends by vertical triples in the three unused rows. The fifth
entry meets two upper and one lower squares, forcing equality of the two constants.

Embed these blocks at offsets divisible by three. The rows above and below the
chosen block can be tiled vertically and the remaining side strips horizontally.
Thus the local flows just used extend to the whole grid. For $m=4$ the $4\times5$
blocks at horizontal step three cover all faces with overlap. For $m\ge7$ use
$7\times5$ blocks at step three in both directions. Again they cover all faces with
overlaps. Consequently every annihilating functional has constant weight, proving
that the image is the entire area-zero hyperplane.

For two rows, deleting the endpoints of a rung in column $j$ leaves parts with
$2(j-1)$ and $2(n-j)$ vertices. The component obstruction after (1) permits nonzero
rung coefficients only at $j\equiv1\pmod3$. Thus the face coefficients are constant
on each consecutive triple of squares. Each such triple is bounded by the cycle of
a $2\times4$ block whose complement has a horizontal path-triple partition. These
$q$ independent cycles realize every allowed flow. The one-row case is immediate
from the graph cycle space.

An [optional script](../../experiments/verification/check_grid_area.py) reads the
five covers directly from this page and checks their paths, the two ranks, and
small sign conventions.

**Scope.** These are ranks of the indicated map and hence lower bounds on mod-three
Betti numbers. A kernel may remain. The result does not identify the matching
homology group with the flow space.
