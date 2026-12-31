# A complete splitting for the five-cycle port gadget

**[PROVED, internal review]** This strengthens the [transfer theorem](universality.md).
The proof uses ordinary homotopy equivalences throughout. All
graphs below are finite and simple. Write $I(D)$ for the independence
complex of $D$, $M(D)=I(L(D))$, and take joins in the augmented
simplicial convention. In particular $I(\varnothing)=\{\varnothing\}$
is the join identity. A suspension with positive exponent is the join
with a sphere of dimension one less than that exponent.

## 1. Graphs and statement

Let $H$ have $n\ge1$ vertices, $m$ edges, and maximum degree at
most three. At each vertex inject its incident edges into ports $5,6,7$.
The injections need not agree at opposite ends. Inside each vertex put
the graph $F$ on $0,\ldots,7$ with ten edges

$$
\begin{array}{c|cccccccccc}
 &a&b&c&d&e&f&g&h&i&j\\ \hline
 &01&12&23&34&40&05&16&26&37&47 .
\end{array}
$$

For each edge of $H$, connect the corresponding ports by a path of
three edges with two fresh interior vertices. Call the result $G$.
It has $8n+2m$ vertices, $10n+3m$ edges, and maximum degree at most
three. If $H$ is planar, the drawing of the five-cycle with its leaf
and two triangular ears allows all ports on the outer face. Rotations and
reflections realize every cyclic order at a vertex, so $G$ is planar.

For each labelling $\alpha:V(H)\to\{E,S,L\}$, define a new graph
$D_\alpha$. Retain one centre $v$ at each original vertex. At an
$E$ label use the centre alone. At either other label add a vertex
$z_v$ and the following leaves, all adjacent to $z_v$.

* For $S$ use leaves $y_{v6},y_{v7}$.
* For $L$ use leaves $y_{v5},y_{v6},y_{v7}$ and also add the edge
  $y_{v6}y_{v7}$.

There are no further local edges. At port $s$, let $A_{vs}$
consist of $v$ and, when present, $y_{vs}$. For each edge of
$H$ at ports $(v,s),(w,t)$, add every edge between $A_{vs}$
and $A_{wt}$.

**Splitting theorem.** With $e(\alpha)=|\alpha^{-1}(E)|$,
$$
 M(G)\ \simeq\
 \bigvee_{\alpha:V(H)\to\{E,S,L\}}
       \Sigma^{m+n+e(\alpha)} I(D_\alpha).                 \tag{1}
$$
In particular $\Sigma^{m+2n}I(H)$ occurs as the all-$E$ wedge
summand. No extra suspension of $M(G)$ is needed. Formula (1) also
specifies every other summand by local changes to the input graph.
It makes no claim that those other independence complexes are spheres.

If $H$ has an isolated vertex, the corresponding $F$ is a separate
component of $G$ with contractible matching complex as shown below.
Every $D_\alpha$ also has an isolated centre. Thus both sides are
contractible. In the proof take $n\ge2$.

## 2. The local diagram

For a set $U$ of ports removed by selected external edges put
$X_U=M(F-U)$, $X=X_\varnothing$. Write $E=X_{\{5,6,7\}}$
also for the matching complex of the five-cycle, the circle with cyclic
order $a,c,e,b,d,a$. Decreasing $U$ gives inclusions. Use $a$
as common basepoint.

Deleting $a,e$ from $X$ leaves a cone on $f$. The links
of $a,e$ in $X$ are trees with respective edge sets
$$
 \{cj,dh,hi,hj\},\qquad \{bi,cg,gi,hi\}.
$$
The two vertices never belong to a common simplex. Reattaching their
stars therefore leaves $X$ contractible. Both trees have a vertex
of degree three.

Put $B=\bigcup_{U\ne\varnothing} X_U$. In alphabetical orientation,
the cochain
$$
 -[be]^*-[bi]^*-[fi]^*
$$
on $B$ is a cocycle. Among triangles containing any of these edges
only $bei,bfi$ belong to $B$, and the two contributions in each
cancel. The other two candidates $fgi,fhi$ use all ports. Evaluation
on the oriented circle above gives $+1$. Representing integral first
cohomology by maps to the circle gives $B\to E$ of degree one on
$E$. The homotopy extension property of $E\subset B$ makes this
map literally the identity on $E$. Thus there is a simultaneous
based retraction for every nonempty $U$.

Replace the entry at $U=\varnothing$ by the one-point based space
and use the unique incoming maps. This is an objectwise equivalence
of diagrams from the original diagram to the modified one. For each
$U\ne\varnothing$, write $Y_U=X_U/E$, with $Y_\varnothing=*$.
The modified diagram has subdiagram $E$ at every nonempty $U$
and $*$ at the empty index, with the simultaneous retraction just
constructed. The quotient diagram is $Y$.

For a nonempty deleted set $U$, write $R=\{5,6,7\}\setminus U$.
Let $P_R$ be the induced subgraph on the letters with port in $R$
of the following disjoint union of two trees
$$
 \underbrace{h-i}_{S}
 \qquad\sqcup\qquad
 \underbrace{g-f-j}_{L}.
$$
Here the ports of $f,g,h,i,j$ are $5,6,6,7,7$, respectively. Regard
a graph as a one-dimensional CW complex. Adjoining a disjoint
basepoint is denoted by a subscript $+$. There is a natural
objectwise based equivalence
$$
 S^1\wedge (P_R)_+ \longrightarrow Y_U.                     \tag{2}
$$
For $R$ empty the left hand side is a point. At the missing index
$U=\varnothing$ give the source the value $*$ as well.

Here is a cell-level check of (2). For a letter $u$ on the remaining
ports, deleting its attached five-cycle vertex leaves a three-edge
path in the five-cycle. In the quotient $Y_U$, $u$ has three
edges to the basepoint indexed by that path. The triangle with $u$
and the two outer path edges identifies the two outer choices up to
homotopy relative to their ends. After this elementary reduction
each letter contributes one circle. Denote the loop going out by the
middle choice and back by an outer choice by $\lambda_u$.

Two letters at different remaining ports are compatible. They create
a bridge edge and a triangle for every five-cycle edge disjoint from
both. All the triangles not already discussed are of this form. No
three ports remain and there are no higher-dimensional cells. The
table gives the possible five-cycle edges.
$$
\begin{array}{c|cccccccc}
 uv&fg&fh&fi&fj&gi&gj&hi&hj\\ \hline
 \text{choices}&c,d&d&b&b,c&e&c&a,e&a
\end{array}
$$
One triangle eliminates the bridge in each case. For $fg,fj,hi$
the second triangle identifies $\lambda_u$ with the inverse of
$\lambda_v$, based at the collapsed circle. Indeed, one of the
two common choices is middle for $u$ and outer for $v$, and the
other reverses these roles. Equivalently, starting with the single-letter
subcomplex, push out each bridge and its first triangle, a homotopy
equivalence relative to the old space, then attach the second triangles
along the resulting loop relations. This order avoids collapsing any
edge still in use. Since the relation graph is a forest, reversing
loop orientations on one colour class makes the relations equalities.
Eliminating leaf loops against their relation disks leaves a wedge
with one free circle per component of $P_R$. These eliminations can
also be performed by replacing attaching maps by based homotopic
ones and cancelling a loop used once in a single remaining disk.

Fix one such oriented loop at each letter using the single-letter
subcomplex. Fix a based homotopy for each of the three relations in
the subcomplex on its two letters and the collapsed core. Send each
vertex circle of the left side of (2) to its fixed loop and each edge
cylinder by its fixed homotopy. This gives actual commuting maps on
all inclusions, with no higher choices since $P_R$ is a graph.
On each component a chosen vertex circle maps to the corresponding
free circle in the preceding reduction. Thus (2) is a homotopy
equivalence at every index, including the case of no letters.
The two components $S,L$ in the full forest split its source into
a based wedge of two diagrams.

## 3. Splitting before further suspension

Here are details of the join construction to keep track of one
suspension which can otherwise be lost in a stable argument. Let
$K$ be the simplicial complex of mutually compatible external edges.
Its vertices are the three edges on each of the $m$ paths. Its
incompatibility graph is the disjoint union of paths on three
vertices. For $\sigma\in K$, let $U_v(\sigma)$ be the set of
ports touched at $v$. The matching complex is precisely the union
$$
 Z(\mathbf X)=
  \bigcup_{\sigma\in K}
      \Delta^\sigma * \mathop{*}_{v\in V(H)} X_{U_v(\sigma)} .
                                                               \tag{3}
$$
The empty simplex contributes just the internal join. Each internal
factor has a common basepoint vertex at every index. Let $L_v$
be the subcomplex where the internal contribution at $v$ is
either empty or just that basepoint. Every nonempty family of these
subcomplexes has intersection a cone, since any one of the chosen
basepoints can be added to every face there. Their union is
contractible, by the nerve lemma or by induction with pushouts.
Collapsing that union is a homotopy equivalence.

For general based diagrams $\mathbf W$ indexed by external
simplices, with maps from a simplex to its faces, define
$\mathcal C(\mathbf W)$ as follows. For each $\sigma\in K$
take
$$
 C_\sigma\times W_\sigma,\qquad
 C_\sigma=\{(r_j)_{j\in\sigma}\ge0:\ \sum r_j\le1\},\qquad
 W_\sigma=\bigwedge_v W_{v,\sigma}.
$$
Use the structure maps on the faces $r_j=0$, and collapse to the
common basepoint the top face $\sum r_j=1$ and every based
section. For $\sigma=\varnothing$ use the single point $C_\sigma$
with no top face. All diagrams in use are finite based CW diagrams.

The quotient of (3) by $\bigcup L_v$ is canonically
$$
             \Sigma^{n-1}\mathcal C(\mathbf X).              \tag{4}
$$
Here the suspension on based spaces is reduced. Indeed $r_j$ is
the external barycentric weight. The normalized internal weights
form $\Delta^{n-1}$, whose entire boundary is collapsed because
an internal factor is missing there. At total external weight one
all internal factors are missing. If all internal weights are
positive, the corresponding internal points give the smash product
after the based sections collapse. This description gives the
quotient homeomorphism by the barycentric formulas, or directly by
a continuous bijection of compact Hausdorff spaces.

Three elementary properties of $\mathcal C$ will be used.

1. An objectwise based equivalence induces an equivalence. Filter by
   increasing $|\sigma|$, attaching each product along
   $(\partial C_\sigma\times W_\sigma)\cup(C_\sigma\times *)$.
   These are CW pairs, with objectwise equivalences on both pieces
   of each attachment and on the attaching domain. The gluing lemma
   proves the assertion inductively.
2. A cellular inclusion of based subdiagrams in one coordinate
   induces a cofibration, with quotient obtained by taking the
   objectwise quotient in that coordinate. This follows from the
   same filtration, or from the cells indexed by the interiors of
   the $C_\sigma$ and the nonbasepoint smash cells. A simultaneous
   retraction induces a retraction.
3. Replacing a coordinate by a based wedge of diagrams gives the
   corresponding wedge of outputs, since every smash product and
   every gluing respects that wedge.

Consequently first replace $X_\varnothing$ by $*$ at each
vertex. Split out the $E$-subdiagram one vertex at a time. For
a retracting cofibration $A\to B$ with retraction $r$, the
suspension pinch followed by $\Sigma r$ and the suspended
quotient gives
$\Sigma B\simeq\Sigma A\vee\Sigma(B/A)$ in the connected case
used here. Indeed it is a homology isomorphism by the split exact
sequence, and the suspensions are simply connected. All the
$\mathcal C$ spaces at this stage are connected, since each
$W_\sigma$ is connected and so is each product meeting the common
basepoint. The factor $n-1\ge1$ in (4) supplies the suspension
at every step, with the same suspension present on each new
summand. Apply (2) and distribute the remaining $S,L$ wedges.
This proves a wedge decomposition indexed by $\alpha$, already
at the homotopy type of $M(G)$.

## 4. Identifying every summand

Temporarily replace every complete bipartite cross-edge set in
$D_\alpha$ by three new vertices $p,r,q$ and edges joining
$p$ to every vertex of $A_{vs}$, $q$ to every vertex of
$A_{wt}$, and $p-r-q$ as a path. Denote this graph by
$\widehat D_\alpha$. The external choices in
$I(\widehat D_\alpha)$ are precisely $K$ from (3).
An incident selected external vertex removes the corresponding
$A_{vs}$. Thus at $v$ the centre survives exactly when
$U=\varnothing$, in which case it is isolated in the local
remaining graph.

At an $E$ label join the local independence complex with a fixed
$S^1$. When $U\ne\varnothing$, the local graph is empty and
the result is just that circle. At $S,L$ join instead with a fixed
$S^0$. For $U\ne\varnothing$, the local independence complex is
the disjoint union of the point $z_v$ and the independence complex
of the remaining leaves, with the latter omitted if no leaves
remain. At $S$ this leaf complex is the induced subgraph of
$h-i$ on remaining ports $6,7$. At $L$ it is the induced
subgraph of $g-f-j$ on remaining ports $6,5,7$, since the
only forbidden leaf pair is $6,7$. Collapsing the contractible
suspension of $z_v$ identifies the result up to natural
equivalence with the corresponding factor of (2). Use a fixed
sphere vertex as basepoint and collapse all empty-deletion entries
to $*$, valid because the surviving centre makes each such entry
a cone. This supplies a natural objectwise equivalence to the
diagram used for $\alpha$ in §3.

The fixed sphere factors in the ordinary join (3) occur at every
external simplex. They factor out as a join with
$S^{n+e(\alpha)-1}$. By (4) and the gluing property, the
$\alpha$-summand is therefore
$\Sigma^{n+e(\alpha)} I(\widehat D_\alpha)$.

For completeness the removal of $p,r,q$ works for arbitrary disjoint
endpoint sets $A,B$. Denote the graph on all other vertices by
$D$ and put $J=I(D)$, $J_A=I(D-A)$ and analogously for
$J_B,J_{A\cup B}$. The independence complex with the three
extra vertices is the union of the cone $r*J$ and the complex
$$
 (p*J_A)\ \cup\ (pq*J_{A\cup B})\ \cup\ (q*J_B).
$$
The latter is contractible. Start with the middle term and attach
the two outer cones along $p*J_{A\cup B}$ and $q*J_{A\cup B}$,
respectively. The intersection with $r*J$ is $J_A\cup J_B$,
the independence complex after adding every edge between $A,B$.
Both parts are contractible and the inclusions are cofibrations,
so this union is a suspension of that intersection. Repeating for
each edge gives $m$ suspensions and proves (1).


## 5. Finite tests

Run [the integer check](../../experiments/verification/check_universal_split.py)
with Python 3.9+ and assertions enabled. It builds each labelled graph
separately and enumerates its independent sets. It compares the sum of
the shifted Betti tables to matching homology by integral edge attachments.
The 17 cases include different choices of ports, an isolated vertex,
a triangle, a claw and the complete graph on four vertices. For the
first triangle the full Betti ranks in dimensions eight and nine are
one and 69. Other port choices can change the full ranks. The all-$E$
term is always two nine-spheres for a triangle.
