# Joins of cycle and path classes detected in the complete graph

**[PROVED, internal review]** Use augmented homology with the [size
grading](four-row-support.md), so size $k$ means homological degree $k-1$. We obtain nonvanishing under arbitrary **edge additions on the same vertex set**.
The number of vertices of $P_m$ and $C_m$ is $m$.

## A detection criterion

**Proposition.** Suppose that a graph $G$ has pairwise vertex-disjoint subgraphs

$$
 C_{3b_1+2},\ldots,C_{3b_t+2},\qquad
 \underbrace{P_3,\ldots,P_3}_{p\ \mathrm{copies}}
$$

covering all but $\varepsilon\in\{0,1\}$ vertices. They need not be induced. Put
$s=p+\sum_i b_i$, where $b_i\ge1$ and $s\ge1$. Thus $N=|V(G)|=3s+2t+\varepsilon$. A
spherical integral class in $\widetilde H_{s+t-1}(M(G);\mathbb Z)$ has nonzero
image under inclusion into $M(K_N)$, and the reduction of that same image modulo
three is nonzero.

**Proof.** Fix an ordered matching $E=(e_1,\ldots,e_t)$ in a graph $J$. Define a
map on oriented matching chains by sending faces not containing $E$ to zero and
deleting $E$ from the front of each remaining face after the signed reordering that
puts $E$ first. This map, denoted by $\rho_E$, satisfies

$$
 \rho_E\partial=(-1)^t\partial\rho_E .
$$

Indeed, terms deleting an edge of $E$ disappear. The remaining terms have exactly
the indicated shift of the deletion index. The target is the augmented matching
chain complex of $J-V(E)$, with size lowered by $t$. This gives a map on homology
over any coefficient ring and commutes with adding edges on the same vertex set.

For $b\ge1$, the endpoint leaf splitting on a path gives $M(P_{3b})\simeq S^{b-1}$
and $M(P_{3b+2})\simeq *$. In detail, for $m\ge3$ the endpoint leaf has exactly one
competing edge. The splitting gives the suspension of $M(P_{m-3})$, with the
convention that the suspension of $\{\varnothing\}$ is $S^0$. The initial $M(P_2)$
is a point. This is also a special case of [Engström, Lemma
2.5](https://arxiv.org/pdf/math/0512420#page=2).

A generator of the integral homology of $M(P_{3b})$ is the join of the edge
differences on $b$ consecutive triples of vertices. It is primitive because
choosing the first edge on each triple gives a maximal matching in the whole path.
The unmatched vertices are three steps apart, so the cochain of this matching is a
cocycle with unit pairing.

Choose an edge $e$ of $C_{3b+2}$. Deleting it leaves $P_{3b+2}$, and removing its
endpoints leaves $P_{3b}$. Attaching a cone along the link to the contractible
deletion shows $M(C_{3b+2})\simeq S^b$. The relative chain map for this deletion is
precisely the signed projection $\rho_e$. The exact sequence therefore gives an
isomorphism

$$
 \widetilde H_b(M(C_{3b+2});\mathbb Z)
 \xrightarrow{\ \rho_e\ }
 \widetilde H_{b-1}(M(P_{3b});\mathbb Z).
$$

In particular **any** choice of the edge sends a fundamental class to the product
of the $P_3$ differences, up to sign in homology.

Take one such edge on each cycle to form $E$. Join the fundamental classes on the
cycles with the $p$ edge differences. This class is represented by a sphere, since
the matching complex of the disjoint union is the join of spaces homotopy
equivalent to spheres. After inclusion into $M(K_N)$ and projection by $\rho_E$,
its image is, up to relabelling and sign,

$$
 \gamma_{3s}=(12-23)*(45-56)*\cdots*
 \big((3s-2)(3s-1)-(3s-1)(3s)\big)
$$

in the matching complex on $3s+\varepsilon$ vertices. Here $ij$ denotes the edge
$\{i,j\}$. If $\varepsilon=0$, include this complex into $M(K_{3s+1})$ by adding a
vertex.

The resulting class is nonzero by [Jonsson's thesis, Corollary
11.14](https://kth.diva-portal.org/smash/get/diva2%3A7886/FULLTEXT01).
Equivalently, [Shareshian and Wachs, Lemma
2.5](https://arxiv.org/pdf/math/0409054#page=16) give a generating orbit, and
[Bouc's theorem as presented by Jonsson, Theorem
4.2](https://arxiv.org/pdf/1203.5641#page=13) makes the target group $\mathbb Z/3$
for $s\ge2$. Every class in that orbit is then nonzero. Its reduction remains
nonzero by the injective tensor term in the homology universal coefficient
sequence. For $s=1$ the two adjacent edges represent different components of
$M(K_4)$, which consists of three disjoint intervals. Their difference is
primitive. In all cases the original integral and mod-three images in $M(K_N)$ must
have been nonzero. $\square$

When $t=0$ the graph criterion is the one in Jonsson's thesis, Corollary 11.15. The
five-cycle construction and a related projection appear in [Shareshian and Wachs,
Lemma 4.1 and (4.2)](https://arxiv.org/pdf/math/0409054#page=18). The argument here
allows any number of cycles of arbitrary lengths congruent to two modulo three.
Detection in the complete graph alone does not determine whether the integral class
in $M(G)$ has finite order.

## Consequence for rectangular boxes

Let $G$ be a Cartesian product of paths, with at least two nontrivial factors, and
let $N$ be its number of vertices. Then the inclusion $M(G)\to M(K_N)$ is nonzero
on reduced homology in dimension $\lceil(N-4)/3\rceil$ over $\mathbb Z$ and over
$\mathbb F_3$. Every intermediate graph on the same vertex set has the same
nonvanishing in that dimension.

For $N\equiv0,1\pmod3$ partition a spanning path into consecutive triples with at
most one unused vertex. This is the case of [Jonsson's grid supplement, Lemma
2.3](https://web.archive.org/web/20231121130912id_/http://people.kth.se/~jakobj/doc/thesis/grid.pdf#page=3).
Such a path exists by traversing consecutive slices in alternating directions.

Now take $N\equiv2\pmod3$. If some side $a$ is even, the product of the other sides
contains a spanning path on $b=N/a\ge2$ vertices. The box therefore contains a
spanning $a$ by $b$ rectangular grid. It has a Hamiltonian cycle. Start at $(1,1)$
and traverse row one. In rows $2,\ldots,a$ traverse columns $2,\ldots,b$ in
alternating directions, starting row two at column $b$. From $(a,2)$ enter $(a,1)$
and return up the first column.

If all sides are odd, at least one side is two modulo three and hence has length at
least five. Remove three consecutive end layers perpendicular to this side. They
split into $P_3$ blocks parallel to the side. The remaining box still has two
nontrivial factors, its vertex count is two modulo three, and it has an even side.
Apply the preceding Hamiltonian cycle construction. In both cases the proposition
applies with $t=1$, $\varepsilon=0$. The assumption on the number of nontrivial
factors matters, since $M(P_{3b+2})$ is contractible.

This gives the upper bound $\lceil(N-4)/3\rceil$ on [homotopical depth and shifted
connectivity](four-row-support.md), since a more connected complex has zero reduced
integral homology in this degree. The opposite inequality for all boxes does not
follow from this detection argument.

## Independent classes in every supported size of the four-row grid

Write $X_n=M(P_4\square P_n)$. For the map induced by including the grid into its
complete graph, one has

$$
\operatorname{rank}_{\mathbb F_3}
\left(\widetilde H_{k-1}(X_n;\mathbb F_3)\to
\widetilde H_{k-1}(M(K_{4n});\mathbb F_3)\right)
\ \ge\
 [x^ny^k]\frac{1+xy}{1-x^2y^3-x^3y^4-x^4y^6},
 \qquad n\ge1.
$$

To prove this, use the following consecutive blocks. All edge names are local to a
block, as in the [four-row support proof](four-row-support.md) and the [even-strip
proof](four-row-top.md). In particular $L_i,M_i,N_i$ label vertical edges of column
$i$ from top to bottom, and $A_i,B_i,C_i,D_i$ the horizontal edges to the next
column. A marker is an edge selected for the projection.

| Letter | Width | Homology size | Subgraphs and markers |
|---|---:|---:|---|
| $D$ | $4$ | $6$ | Two $C_8$ blocks in the upper and lower two rows as in $z_4$. Mark $B_2$ and $N_1$. |
| $A$ | $2$ | $3$ | The $C_8$ supporting $z_2$. Mark $M_1$. |
| $B$ | $3$ | $4$ | Four horizontal $P_3$ blocks. |
| $C$ | $1$ | $1$ | A vertical $P_3$ and a single unused vertex. |

The two-column cycle $z_2$ is a fundamental class on the matching complex of the
indicated $C_8$. Its maximal matching $135$ has coefficient $1$, so the class is
primitive. The two factors of $z_4$ have this property by relabelling.

Use arbitrary words in $D,A,B$, followed optionally by one $C$. The generating
function counts these words by total width and size. For each word take the join
class of the proposition and the projection on its ordered set of markers. The
markers are disjoint, with precisely one per cycle. Follow the projection by the
inclusion used in the proposition if necessary, and then take a linear functional
over $\mathbb F_3$ nonzero on its detected class. This gives one functional on the
homology of the same complete graph for each word, even when their numbers of
markers differ.

For fixed $n,k$ order the words lexicographically by $D<A<B$. The optional terminal
$C$ cannot cause the first difference between distinct words of equal width. At the
first differing block the earlier word has a marker absent from every face in the
join supporting the later one. For $D$ against $A$ use $B_2$, which crosses the cut
just after the two-column block. For $D$ against $B$ use $N_1$, a vertical edge.
For $A$ against $B$ use $M_1$. Thus the paired matrix is triangular with nonzero
diagonal. This proves the rank bound. It also proves the same lower bound on the
rank of the map to any same-vertex supergraph.

For $\lfloor(4n+1)/3\rfloor\le k\le\lfloor3n/2\rfloor$ and $2k<3n$, take $3k-4n+1$
copies of $A$, $3n-2k-1$ copies of $B$, and one $C$. If $2k=3n$ take $n/2$ copies
of $A$. Hence the bound is positive at every size in the support interval. The
integral cycles in these degrees also survive in the complete graph. When $n=2m$
and $k=3m$, the words consist solely of $D,A$. They are exactly the top basis from
the even-strip theorem, so its full $F_{m+1}$-dimensional mod-three top group
injects under completion.
