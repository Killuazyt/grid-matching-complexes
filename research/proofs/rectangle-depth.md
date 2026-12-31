# The homotopical depth of every rectangular grid

**[PROVED, internal review]** Let $G=P_m\square P_n$ be the open rectangular
grid, $m,n\ge1$. Its matching complex $X=M(G)$ consists of **all** matchings.
Set

$$
N=mn,\qquad L=\left\lceil\frac{N-1}{3}\right\rceil,\qquad
d=L-1=\left\lceil\frac{N-4}{3}\right\rceil.
$$

**Theorem.** The $d$-skeleton of $X$ is pure and vertex-decomposable.
The homotopical depth of $X$ equals $d$. For every matching $F$,

$$
\operatorname{conn}(\operatorname{lk}_X F)\ \ge\ d-|F|-1 .
\tag{1}
$$

When $m,n\ge2$, the connectivity of $X$ equals $d-1$. There is a
spherical integral class in degree $d$ that stays nonzero even after
adding all missing edges to $G$.

This proves the two-dimensional case of
[Jonsson's Conjecture 2.6, p. 4](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf#page=4).
His Theorem 2.4 already gives the vertex decomposition when $3\mid N$
in **any** dimension, and his Proposition 2.7 gives the depth when
a side of the rectangle has length at most two. Our proof of the lower
bound works uniformly, with no computation. It extends his partition
argument by allowing the direction of three-vertex paths to change at
a corner. No statement about the homotopy types above the skeleton
is needed here.

## 1. A decision tree criterion

We use the following special case of the method in
[Jonsson, Theorem 1.1 and proof of Theorem 2.4](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf).
To **ask** an edge is to branch on it. A no answer erases the edge.
A yes answer erases its two endpoints and counts one selected edge.
Skip edges already lost with an endpoint. The two operations give the
deletion and link of the corresponding vertex in the matching complex.

**Lemma.** Suppose that at the end of every branch the surviving vertices
can be partitioned into at most $t$ parts. Each part induces a singleton,
an edge or a path on three vertices. The middle of each path has no
other neighbours in the surviving graph. Then the original matching
complex has pure vertex-decomposable skeletons in all dimensions from
$-1$ through

$$
\left\lceil\frac{N-t}{2}\right\rceil-1 .
\tag{2}
$$

**Proof.** Continue by asking every edge between different parts.
A path can lose either endpoint or both, but never its middle. Discard
empty parts. If $k$ answers in the entire branch were yes and $c$ final
parts have at least two vertices, then $N-2k\le t+2c$. The final
matching complex is a join of $c$ discrete sets of size one or two.

For $0\le r\le c$ the faces of size at most $r$ of this join form a
pure vertex-decomposable complex of dimension $r-1$. At $r=0$ this is
$\{\varnothing\}$. For $r>0$ delete an element from a two-element set
if one exists. Otherwise, if $c>r$, delete any element. The deletion
still has at least $r$ nonempty sets, and the link uses $r-1$ choices
from the other $c-1$ sets. Induction on the number of vertices proves
the assertion, with a simplex left when $c=r$ and all sets are singletons.

Thus each terminal branch supplies (2) lowered by its $k$. Work back
up the tree. For a required pure dimension $j\ge0$, deletion commutes
with taking the $j$-skeleton and the link is the $(j-1)$-skeleton of
the original link. These dimensions differ by one, so no facet of
the link is a facet of the deletion. This gives the pure
vertex-decomposability recursion. A requirement of dimension $-1$
is automatic. This proves the lemma. $\square$

## 2. First questions and the choice of direction

Write $m=3a+s$, $n=3b+r$, $0\le s,r\le2$. Place $a$ rows and $b$
columns of full $3\times3$ blocks at the upper left. A full block
has the following nine vertices.

$$
\begin{array}{ccc}
 \mathrm{NW} & \mathrm N & \mathrm{NE}\\
 \mathrm W & \mathrm O & \mathrm E\\
 \mathrm{SW} & \mathrm S & \mathrm{SE}
\end{array}
$$

The right strip consists of $3\times r$ blocks of vertical triples
(type V), the bottom strip of $s\times3$ blocks of horizontal triples
(type H). Omit zero-width strips. Partition the $s\times r$ corner
into $\lceil sr/2\rceil$ edges or singletons using parallel edges
when $s=r=2$. No other part will use these vertices.

Ask just the **middle edge** across each interface of length three.
For example the edge at a horizontal step between full blocks joins
E on the left to W on the right. Include the interfaces of full blocks
with the right and bottom strips. The short interfaces between
consecutive blocks of a strip have no questions. The edges asked
are disjoint. Call an interface **marked** if its answer is yes.

Assign types to the full blocks one row of blocks at a time, from
bottom to top. In each row do the following two steps.

1. Let $A$ consist of those full blocks whose south interface is
   marked and whose neighbour below has type H. All full blocks
   of the row outside $A$ get type V.
2. A member of $A$ with a marked east or west interface to a V block
   gets type M (mixed). Give every other member of $A$ type H.
   Include any right-strip V block in this test.

The second step inspects only the already identified V blocks. There
is no simultaneous choice to solve. For H and V use the corresponding
horizontal and vertical triples. Allow one part per triple, and three
per mixed block, for a total including the corner of

$$
t=\frac{N-sr}{3}+\left\lceil\frac{sr}{2}\right\rceil
 = \left\lceil\frac{N}{3}\right\rceil.
\tag{3}
$$

The last equality uses $sr\in\{0,1,2,4\}$. A full block always has
three parts available before combining it with its neighbours.

## 3. The turn at a mixed block

Each M block has S removed and an H block immediately below.
The facing horizontal triple there has lost its centre. Call its
surviving ends $s_l,s_r$ from left to right. A marked interface with a
V block to the east likewise supplies the top and bottom ends $e_t,e_b$
of its facing vertical triple. Use $w_t,w_b$ on the west if appropriate.
Count one extra part for every such triple used.

**One marked side facing V.** By reflection take it to be the east.
The following diagram lists the parts by letters. A dash marks a
removed vertex. Parentheses denote vertices that may already be
missing. The bottom row and right column of the diagram show just
the two neighbouring triples used.

$$
\begin{array}{ccc|c}
 D &(D)& B & B\\
 (D')&D'& - & -\\
 C & - & A & A\\ \hline
 C & - & A &
\end{array}
$$

In detail, use the path $e_b,\mathrm{SE},s_r$ and the edges
$\{\mathrm{NE},e_t\}$ and $\{\mathrm{SW},s_l\}$. The only other
possible neighbours of SE are E and S, both gone. On the remaining
square use the two horizontal pairs

$$
\{\mathrm{NW},\mathrm N\},\qquad\{\mathrm W,\mathrm O\},
$$

omitting missing vertices. Even if N and W are both gone, the two
singletons use only two parts. The total is at most $3+2=5$.

**Two marked sides facing V.** Use both paths
$w_b,\mathrm{SW},s_l$ and $e_b,\mathrm{SE},s_r$. Both middles have
lost their two other neighbours. Use the edges $\{\mathrm{NW},w_t\}$
and $\{\mathrm{NE},e_t\}$, then $\{\mathrm N,\mathrm O\}$ with N
omitted if absent. This uses five of the six available parts.

In both cases the edges across the interfaces lie alongside the middle
edges and have never been asked. Each donated triple has its centre
erased and both ends intact. In a full block these ends are corners.
Only the top triple of H can be used by an M above it. In a full V
block only the two distinct outer triples can be used, each by the
neighbour on its own side. A residual strip one cell wide has full
neighbours on just one side. Thus two mixed blocks never use the
same triple.

## 4. Ordinary triples and the second questions

Consider each marked interface after the mixed parts are set aside.

* **Upper and lower blocks.** If the lower block is H, the upper
  block lies in $A$. For upper M this is the donation in §3.
  For upper H both facing centres are gone. Pair the corresponding
  ends by the two parallel edges across the interface, using two
  parts for those two triples. If the lower block is V or M, the
  upper block is V. It loses just the bottom end of its middle
  triple. Below it, the loss is the top end of a middle vertical
  triple or the optional N of an M block.
* **Left and right blocks.** With a V on either side, the other
  block is V or M by step 2. For two V blocks use the two parallel
  pairs as above. The M case was handled in §3. With no V on
  either side, an H loses just an end of its middle triple. An
  M loses an optional vertex of its remaining square. This includes
  a mark between two M blocks.

Every ordinary triple with a missing centre has now been accounted
for. Ask all remaining edges between centres of parallel triples
**within** each ordinary block, including strip blocks. When the
answer is yes, pair the corresponding ends of the two triples,
omitting missing vertices and empty pairs. Both pair edges run
parallel to the asked edge, through the ends, and were never asked.
A triple whose centre survives uses one part, shrinking to an edge
or a singleton if necessary.

The only extra neighbours of a surviving horizontal centre could be
directly above or below. Inside its block the corresponding edges were
asked or lost, and across the boundary they were first questions.
At a short side of a strip or next to the residual corner only
endpoints are exposed. The transposed argument holds for vertical
centres. The mixed middles already satisfied the condition in §3.
This proves every hypothesis of the decision tree lemma. Combining
(2) and (3) gives $d$. The construction also applies when $a=0$ or
$b=0$, with no mixed blocks.

## 5. Links and sharpness

For completeness, the recursion for a pure vertex-decomposable
$j$-complex gives $(j-f-1)$-connectivity for the link of every
face of size $f$. This follows by induction from the simplex case.
A face containing the chosen vertex uses a link inside the vertex link.
For one avoiding it, its link is either unchanged from the deletion or
obtained by attaching a cone along the link of the enlarged face.
That attaching space is one degree less connected than required,
which suffices by the cone attachment argument in
[the link estimate, §1](four-row-support.md). In dimension zero this
just uses nonemptiness. The empty realization has connectivity $-2$.

The link of $F$ in the $d$-skeleton is the $(d-|F|)$-skeleton of its
full link. Higher cells preserve the stated bound. This proves (1)
and the homotopy Cohen–Macaulay property of the $d$-skeleton.
Homotopical depth means the largest dimension of such a skeleton, as
in [Jonsson's thesis, §3.6.1](https://kth.diva-portal.org/smash/get/diva2%3A7886/FULLTEXT01).

If $m,n\ge2$, the [sphere detected under completion](detection.md)
gives nonzero reduced integral homology in degree $d$, including
$N\equiv2\bmod3$. This excludes higher connectivity and higher depth.
If one side is one, write $N=3q+u$ with $0\le u\le2$. The edges
$(2,3),(5,6),\ldots,(3q-1,3q)$ along the path, together with
$(3q+1,3q+2)$ if $u=2$, give a maximal matching of size $L$. No
higher skeleton can be pure of its prescribed dimension. This also
handles $N=1$ by the empty matching. The connectivity claim was
restricted to two nontrivial sides because $M(P_{3q+2})$ is contractible.
$\square$

## 6. Audit

The [graph test](../../experiments/verification/check_rectangle_depth.py)
reconstructs the surviving vertices and edges, checks all part edges,
checks every path middle against its full surviving neighbourhood and
checks the count. It explores all answers in both rounds through
$8\times8$ and 500 seeded larger branches. The 68,450 small terminal
cases and the larger samples together include a mark from one mixed block to another, two-sided turns
and both optional deletions at a turn. The theorem uses the argument
above for arbitrary lengths. This is an internal review only.
