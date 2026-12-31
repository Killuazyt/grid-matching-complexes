# Fundamental groups and small matching numbers

**[PROVED, computer-assisted]** Graphs are finite and can
have loops and parallel edges. A loop contributes two to the degree.
Write $M_d(G)$ for the complex of edge subsets of maximum degree at
most $d$, with $M(G)=M_1(G)$. For ordinary matchings let $\bar G$
be obtained by ignoring loops, merging parallel edges and deleting
isolated vertices. Write $\mu$ for the matching number of $\bar G$.
Define three graphs or families on seven vertices.

* $J$ is $K_{3,3}$ together with a seventh vertex adjacent to two
  vertices on each side.
* $T_k$ is $K_{3,4}$ together with $k$ edges among the three vertices
  on its smaller side, for $0\le k\le3$.
* $B$ is the pentagonal bipyramid, the graph join of $C_5$ and two
  nonadjacent vertices.

Write $P(a,j)$ for the Moore space obtained by attaching a
$(j+1)$-cell to $S^j$ by a degree-$a$ map, with $a>1$.

**Theorem.** The following statements hold componentwise. In all
exceptional cases below the matching complex is connected.

1. For $d\ge2$ every fundamental group of $M_d(G)$ is free.
2. For $d=1$ there are three possibilities.
   * If $\bar G$ has seven vertices and contains $J$ as a subgraph,
     then $M(G)$ is a wedge of $P(3,1)$, circles and two-spheres.
     The fundamental group is $\mathbb Z/3 * F_r$.
   * If $\bar G$ is $T_k$ or $B$, then $M(G)$ is a wedge of one
     torus, circles and two-spheres. Its fundamental group is
     $\mathbb Z^2*F_r$. For the simple graphs $T_k$ the extras are
     exactly $3k$ circles, and for $B$ there are no extras.
   * In every other case the fundamental group is free.
3. For $\mu\le3$ all the remaining ordinary matching complexes
   are wedges of circles and two-spheres on each component. For
   $\mu=4$ the whole matching complex is a wedge of spheres in
   dimensions $1,2,3$ and Moore spaces $P(a,2)$. For $\mu\ge5$
   the matching complex is simply connected.

Here $F_r$ denotes a free group of rank $r\ge0$. A wedge with no
summands denotes a point and the complex having no vertices has no
components to classify. No restriction on $a$ in the $\mu=4$ case
is needed for the fundamental group assertion. The separate
[second-degree theorem](second-torsion.md) forces $a=3$ there.

In particular $H_1(M_d(G);\mathbb Z)$ has torsion precisely in the
first ordinary matching case, with a single cyclic summand of order
three. This gives $b_1=3$ in [Ai, Ramos and Shi, Question 8.1](https://arxiv.org/pdf/2611.27657v2#page=25).

## 1. Elementary splittings

Adding a vertex to a complex cones off its link. If the link
already lies in a cone in the old complex, the result splits up to
homotopy by wedging on the suspension of the link at the cone point.
For an empty link this adds an isolated point. A suspension of a
nonempty space with $c$ components is homotopy equivalent to a wedge
of their suspensions and $c-1$ circles. These statements follow
directly from the homotopy pushout of the cone attachment. We use
unreduced suspensions, with the usual based identifications on
connected CW complexes.

For any $d$, duplicating an individually permitted edge adds
such a vertex, as in [the torsion proof](first-torsion.md). The
link of the duplicate lies inside the closed star of the original
vertex in the old complex. Indeed a face of the link either already
contains the original edge or can be extended by it in place of
the duplicate. In particular parallel edges only add free factors
to fundamental groups.

For $d=1$ the link is the matching complex after deleting the two
graph endpoints. For $\mu\le3$ each such link
is at most a graph, and for $\mu=4$ it has matching number at most
three. In the latter case the added suspensions still have the type
in the theorem, using $\Sigma P(3,1)=P(3,2)$ and
$\Sigma(S^1\times S^1)\simeq S^2\vee S^2\vee S^3$. The latter
also follows by suspending the commutator attaching word, which
then has zero degree on both suspended circles. We can therefore
prove the ordinary assertions first for simple graphs.

We will use two standard low-dimensional CW observations, recalled
to specify the scope of the homotopy claims.

* A simply connected complex of dimension at most two
  is homotopy equivalent to a wedge of two-spheres. Its second
  homology is free, and a basis can be represented by spheres by
  Hurewicz. The resulting homology equivalence is a homotopy
  equivalence by simple connectivity.
* A simply connected three-dimensional complex has simply connected
  two-skeleton. Replace this skeleton up to homotopy by its wedge
  of two-spheres. The attaching maps of the three-cells are classified
  by their degree columns by Hurewicz. Smith reduction is realized
  by homotopy equivalences of the source and target wedges of
  two-spheres. Indeed unimodular matrices give homology equivalences
  of those wedges. Taking the cofiber of the diagonal matrix leaves
  the two- and three-spheres and the Moore spaces stated above.

## 2. Four or more independent edges

Take four edges $e_1,\ldots,e_4$ of a matching and let $U$ be the
union of their closed stars in $M(G)$. Each intersection of these
stars is the star of the corresponding simplex and is contractible.
All intersections are nonempty. Thus $U$ is contractible. Every
vertex lies in $U$, since a graph edge meets at most two of the
four edges. The same observation with five edges covers the entire
one-skeleton, giving simple connectivity when $\mu\ge5$.

Consider $\mu=4$ and collapse $U$. Write $\sigma(x)$ for the set of
indices of base edges met by a graph edge $x$. A matching pair
$\{x,y\}$ outside $U$ must have $\sigma(x)$ and $\sigma(y)$
complementary two-element sets. These pairs index all generators
in the one-vertex presentation. For each partition into two pairs,
orient every such generator from the side containing index $1$
to the opposite side. A triangle has at most two of the generators
on its boundary, since three two-element sets cannot be pairwise
complementary. If there are two, their supports give the same
partition and they are both incident at their common end in the
same orientation. Thus a triangular relation either kills one
generator or identifies two with the same sign. This proves the
free fundamental group assertion.

There is also a geometric splitting. Call a generator surviving if
its class under these identifications is never killed. For a
surviving pair $x,y$ with supports $12,34$, any third graph edge
disjoint from $x,y$ must have support $12$ or $34$, since otherwise
the triangle would kill the generator. The only possibilities are
the edge $x'$ joining the two unused endpoints of $e_1,e_2$ and the
corresponding $y'$ for $e_3,e_4$. Here we use simplicity of the graph.
Put $A=\{x\}$ augmented by $x'$ if it exists, and likewise $D$
for $y,y'$. The surviving class consists of exactly the pairs in
$A\times D$. All those pairs are identified by triangles, and
repeating the same argument at any such pair permits no other
identification. Every coface of any such pair lies inside the one
simplex on $A\cup D$.

Remove all surviving pairs and their cofaces to form a subcomplex
$K_0$. It still contains $U$. The presentation after collapsing
$U$ in $K_0$ kills every remaining generator, since the removed
triangles involve only surviving ones. Hence $K_0$ is simply
connected. For each surviving class we recover its simplex by
attaching along the two disjoint faces $\Delta A$ and $\Delta D$.
Distinct classes intersect within $K_0$. Each such attachment adds
one wedge circle by the homotopy pushout description, since the
simplex and both faces are contractible. The three-dimensional
observation of §1 applies to $K_0$.

## 3. At most three independent edges on eight or more vertices

For $\mu\le2$ the matching complex is at most a graph. Take
$\mu=3$, discard isolated vertices, and suppose the graph has at
least eight vertices. If it has more than one graph component with
edges, use the join formula for matching complexes. The possible
matching numbers of the components are $2+1$ and $1+1+1$.
Joining with a discrete nonempty set gives a wedge of suspensions,
by collapsing one cone. Thus these cases are wedges of circles and
two-spheres.

A leaf with edge $uv$, where $v$ is the leaf, also suffices.
Collapse the cone on $M(G-u)$ with apex $uv$. For every other
edge $uw$ this leaves a suspended $M(G-\{u,w\})$, of dimension
at most two after suspension. The only intersections of the cones
were in the collapsed subcomplex, so the claim follows from §1.

Assume now that $G$ is connected and has minimum degree at least
two. By the [Tutte–Berge formula](https://www.cs.mcgill.ca/~ytamit/files/proof-tutte-berge.pdf#page=1)
there is a set $S$ with
$$
 |S|+\sum_{C\ \mathrm{component\ of}\ G-S}
            \left\lfloor |V(C)|/2\right\rfloor=3.
$$
The empty set is impossible by the order and connectedness. A
singleton is impossible because every component outside it has at
least two vertices, so a sum of floors at most two permits at most
six outside vertices. Two cases remain.

**Two vertices in $S$.** Write $S=\{a,b\}$. There is just one
nonsingleton component $C$ outside $S$ and it has two or three
vertices. The other $t\ge3$ vertices are adjacent to both $a,b$
and to nothing else. Their incident edges give $M(K_{2,t})$, the
connected graph $L$ with vertices $A_i,B_i$ and edges $A_iB_j$
for $i\ne j$. The nonempty set of internal edges of $C$ gives
a discrete complex $D$, disjoint in graph support from these edges.
The resulting matching subcomplex is $L*D$, a wedge of two-spheres.

For an additional vertex of the matching complex corresponding to
$ac$ for $c\in C$, its link in that subcomplex is the discrete
set of all $B_i$, possibly coned by the unique edge of $C$ avoiding
$c$. Thus attaching it adds circles or preserves the homotopy type.
The statement for $bc$ uses the $A_i$. Any matching pair of two
new edges has no third edge disjoint from it. The possible edge
$ab$ is adjacent in the matching complex only to $D$. These final
additions are graph attachments and only contribute circles.

**Three vertices in $S$.** All $t\ge5$ vertices outside $S$ are
independent and each has at least two neighbours in $S$. Regard
them as columns with the vertices of $S$ as three rows. Some
row $A$ has at least four entries, since there are at least ten
entries. In the other rows the matching complex $L$ has vertices
$B_i,C_i$ for the available entries, with edges between $B_i,C_j$
exactly for $i\ne j$. Each entry $A_i$ attaches a cone over
$L_i=L-\{B_i,C_i\}$, omitting a listed vertex if absent.

First attach separate cones on the connected components of each
$L_i$. We claim that each resulting component is simply connected.
It suffices to contract every chordless cycle of $L$, since chords
split longer cycles and arbitrary walks split into simple cycles.
In this bipartite graph each vertex misses at most one neighbour
on the opposite side, so a chordless cycle has length four or six.
A six-cycle uses only three columns, since the three opposite
nonedges must be matched by column. It therefore lies in some
$L_i$ with $A_i$ present. A four-cycle uses four distinct columns.
Again it lies in such an $L_i$ unless these columns are exactly
the columns of row $A$. In that case choose a fifth column $j$
outside row $A$, which has both $B_j,C_j$. Using $B_j$ as a
third vertex on the $B$ side splits the four-cycle into two
four-cycles along the path through $B_j$. Each new cycle misses
one original $B$ column and lies in the corresponding $L_i$.
This proves the claim by van Kampen, since coning a connected
subcomplex introduces no fundamental group generators.

The components obtained so far are wedges of two-spheres by §1.
Joining the cone points for each $A_i$ by a tree and collapsing
the tree realizes their required identification up to homotopy.
This adds only graph attachments. Edges inside $S$ are adjacent
in the matching complex only to a discrete set of entries in the
opposite row, so completing the graph again adds only graph
attachments. This proves the required wedge description.

## 4. The finite seven-vertex calculation

The [verifier](../../experiments/verification/check_first_homotopy.py)
examines every orbit of simple graphs on seven vertices, retaining
isolated vertices to include smaller graphs. It uses the following
elementary CW reduction, which keeps track of two-spheres as well
as fundamental groups.

The matching complex has dimension at most two. Contract a
spanning forest in its one-skeleton and orient every other edge.
Each triangle now attaches by a cyclic word. If triangles exist,
the matching complex is connected, since every graph edge misses
at least one of any fixed three disjoint edges. With no triangles
each component is already a graph.

Freely and cyclically reducing a word changes its attaching loop
by homotopy. If a generator occurs exactly once in a word, use
that word to express the generator by the remaining letters and
substitute in every other attaching word. This preserves the
two-dimensional homotopy type. Indeed first attach just this
disk. The disk with its generator retracts onto the remaining
one-skeleton by pushing the arc traversing that generator across
the disk to the complementary boundary path. Attaching the
remaining disks to this retract gives the stated substitutions
by homotopy invariance of CW attachments. Keep a disk even when
its attaching word becomes empty.

The verifier checks that each final presentation has one of just
three forms, ignoring empty words and unused generators.

| Nonempty words | Number of graph orbits | Additional factor |
|---|---:|---|
| none | 999 | none |
| powers of one letter with exponents divisible by three, including a cube up to inverse | 40 | $P(3,1)$ |
| one commutator on two letters | 5 | $S^1\times S^1$ |

Unused letters and empty words give additional circles and
two-spheres. In the second case attach the cubing disk first.
Every other power is then nullhomotopic and adds another
two-sphere. The standard square with its opposite sides identified
is the model in the third case. The program separately tests every
orbit against containment of a labelled copy of $J$ and against
the five stated torus graphs. It checks both equivalences and
the extra circle and sphere counts of the latter. Together with
§§1–3 this proves the ordinary matching assertions.

For reproducibility number the $21$ possible edges by lexicographic
order on increasing endpoint pairs from $0,\ldots,6$, starting at
bit zero. Take the least mask in each vertex permutation orbit,
marking all its images under the $7!$ permutations. List its edges
in reverse lexicographic order. Process matching pairs by increasing
second index and then first index to choose the spanning forest.
List triangles in lexicographic order of the three edge indices,
and take the oriented boundary $[i,j][j,k][i,k]^{-1}$ for
$i<j<k$. At each elimination minimize, in order, the length of
the chosen word, the total occurrences of the chosen generator
up to sign, the word index, and then the position in that word.
For a word $u x v$ use $x=(vu)^{-1}$ with its displayed sign.
All substitutions and reductions are on ordinary integer lists
of signed letters.

Run from the repository root with standard library Python 3.9+
using the following command.

~~~sh
python3 experiments/verification/check_first_homotopy.py
~~~

The local runs took 1.95 s with Python 3.12.14 and 2.36 s with
Python 3.9.6, with peak resident memory below 22 MiB.

## 5. Degree bounds greater than one

By §1 it suffices to retain one edge of each type, including at
most one loop at each vertex. Write $L$ for the subcomplex on
the nonloop edges. Its one-skeleton is complete. We will use the
fact that if all triangle boundaries in a complete one-skeleton
are nullhomotopic, the space is simply connected when nonempty.
Indeed the triangles through a fixed basepoint suffice to contract
every edge loop.

**The case $d=2$.** If the nonloop edges have no common endpoint
and are nonempty, $L$ is simply connected. The only missing
triangles in $L$ come from three edges incident to a common graph
vertex $v$. Since parallel edges have been removed, each pair of
these three has only $v$ in common. An edge avoiding $v$ therefore
cones off the boundary by three filled triangles. If all nonloop
edges share an endpoint, $L$ is at most a graph.

The union $A$ of the closed stars of the loops is contractible
whenever nonempty. Each intersection is the star of the indicated
loops together, since their vertices are distinct and the only
restriction from a loop is that no other selected edge may use
its vertex. Also $M_2(G)=A\cup L$. Collapse $A$ if present.
If $L$ is a graph this just collapses a subgraph and leaves a
graph. If $L$ is simply connected and $A\cap L$ is nonempty,
identifying each connected component of $A\cap L$ separately to
a point preserves simple connectivity by van Kampen. Identifying
these points with each other then adds only free generators,
as can be seen by connecting them by a tree before contracting
that tree. The disjoint and empty cases are immediate.

**The case $d=3$.** Both the loop subcomplex and the nonloop
subcomplex, if nonempty, have complete two-skeleta and are
simply connected. Contract each for the fundamental group
calculation, using van Kampen. All remaining edges run from the
first point to the second. Each mixed triangle identifies two
such edges with the same orientation. The result is a graph
presentation and all fundamental groups are free.

**The cases $d\ge4$.** All triples are allowed, since at most
one loop at a given vertex remains. This gives simple connectivity
when the simplified complex is nonempty. Restoring parallel
copies as in §1 proves the assertion. $\square$

## 6. Comparison

The ordinary torus types include $K_{3,4}$ and the pentagonal
bipyramid, the latter used by [Xu](https://doi.org/10.5281/zenodo.23437631).
The graph $J$ occurs in [Karasuma, §5](https://zenodo.org/records/25632758/files/odd_torsion_paper.pdf#page=13).
See the [first torsion proof](first-torsion.md) for a separate
reduction to seven vertices and its checks by abelian methods.
The present classification uses the actual attaching words in place
of abelianization. No priority or classification of higher homotopy
groups is claimed.
