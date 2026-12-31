# Two primes in matching complexes of planar graphs

**[PROVED, computer-assisted]** The graph of the icosahedron has
$$
 \boxed{M(I)\simeq\bigvee^{64}S^3\vee M(3,3).}
$$
Here $M(G)$ denotes the ordinary matching complex and
$M(a,d)=S^d\cup_a e^{d+1}$ the Moore space for a positive integer
$a$. There are planar examples with a summand of order two as well.
Every graph in the table is regular and has vertex connectivity
equal to its degree.

| Graph | Vertices | Degree | $d$ | $a$ | $b$ | $c$ |
|---|---:|---:|---:|---:|---:|---:|
| Icosahedron $I$ | 12 | 5 | 3 | 3 | 64 | 0 |
| Cube with four alternate corners truncated $D$ | 16 | 3 | 4 | 2 | 3 | 3 |
| $Q_2$ | 18 | 4 | 5 | 2 | 94 | 17 |
| $Q_3$ | 18 | 4 | 5 | 3 | 144 | 14 |

For each entry the full homotopy type is
$$
 M(G)\simeq M(a,d)\vee\bigvee^b S^d\vee\bigvee^c S^{d+1}.
 \tag{1}
$$
In particular planarity allows both two- and three-torsion even at
degree four and connectivity four.

## Prior work and scope

Bayer, Jelić Milutinović and Vega, [*Matching Complexes of
Outerplanar Graphs*, v2 (23 September 2026), Theorem 2 and
Conjecture 11](https://arxiv.org/pdf/2411.04601v2#page=7), proved
a wedge or contractibility theorem for outerplanar graphs and asked
for its extension to planar graphs. The paragraph following their
conjecture asks about graph properties and torsion.

Zihuan Xu, [*A Planar Counterexample to the Sphere-Wedge Conjecture
for Matching Complexes* (17 October 2026)](https://doi.org/10.5281/zenodo.23437631),
Theorem 1.1, already disproved the extension using the torus for
the pentagonal bipyramid. Its integral homology is free. Corollary
5.2 gives seven vertices as a torsion-free range and explicitly
leaves open whether any planar example has torsion. The table above
answers that existence question. It gives a homological obstruction
independent of the cup product of the torus.

The comparison uses these versions. Searches on 31 December 2026 UTC
included arXiv, OpenAlex and web searches for planar and cubic graph
matching complexes, the icosahedron, Moore spaces and two-torsion.
They give no assurance of priority. Perfect matching complexes,
whose faces must extend to perfect matchings, are a different problem.

## The four graphs

The [rotation systems](../../experiments/certificates/plane-graphs.json)
give all edges and the cyclic order at each vertex. For $I$ the two
poles are 0 and 11. The neighbours of 0 form a 5-cycle $1,\ldots,5$.
The neighbours of 11 form another $6,\ldots,10$. Join each $i$ of the
first cycle to $i+5$ and its successor on the second, reading cyclically.

For $D$ the four triangular faces have vertex sets
$\{0,2,3\},\{4,8,9\},\{5,10,11\},\{12,13,15\}$. Contracting each
triangle gives the bipartite graph on these four vertices and
$1,6,7,14$ with exactly a perfect matching omitted between the sides.
This is the cube. The reverse operation truncates the four corners
of one colour.

For all four graphs the [verifier](../../experiments/verification/check_planar.py)
checks symmetric simple incidence, degrees, connectivity after
fewer deletions than the degree and $|V|-\alpha(G)\ge9$, with
$\alpha$ the independence number. It also checks the short graph6
encoding against the rotation lists. Tracing each directed edge
$(u,v)$ to $(v,w)$, where $w$ follows $u$ in the cyclic list at
$v$, gives the following numbers of faces.

| Graph | Triangles | Quadrilaterals | Hexagons |
|---|---:|---:|---:|
| $I$ | 20 | 0 | 0 |
| $D$ | 4 | 0 | 6 |
| $Q_2,Q_3$ | 8 | 12 | 0 |

Gluing discs along these boundary walks gives a connected closed
orientable surface. Each edge has two opposite occurrences and each
vertex link is a cycle by the rotation rule. In every case the Euler
characteristic is two. The surface is therefore a sphere. This
verifies planarity from the lists alone.

## A calculation on all faces

Use augmented integral chains graded by matching size. A matching
of size $k$ is a simplex of dimension $k-1$. The
[full-face program](../../experiments/verification/plane_faces.py)
starts at the empty matching. For each successive edge append it to
every matching avoiding its endpoints and retain all the original
matchings. Each matching occurs exactly once by its last edge.
The signed incidence for deleting the edge in position $i$, counting
from zero in the fixed order, is $(-1)^i$.

Pair the faces by visiting the edges in order. At an edge $e$, pair
every still unpaired face $A$ with $A\cup\{e\}$ whenever $e\notin A$
and the latter face also exists and is still unpaired. This includes
a pair at the empty face. Direct paired incidences upward and all
other incidences downward. There is no directed cycle. Indeed it
would have to alternate up and down, since up steps cannot be
consecutive. Choose the earliest edge added on its up steps. This
edge must be deleted on a down step. The faces at the two ends of
that step were both unpaired just before the chosen edge was visited.
Thus they would have been paired with one another, a contradiction.

For clarity, in each size the submatrix between the chosen upper
and lower faces is triangular with diagonal $\pm1$ after topological
sorting. The upper faces and their boundaries form a contractible
subcomplex, free on these generators. Quotient by it. This kills
upper faces and replaces each paired lower face $A$ by
$$
 -[B:A]\sum_{C\ne A}[B:C]C,\qquad B=A\cup\{e\}.
$$
The recursion terminates by acyclicity. The quotient is free on
unpaired faces and has the same homology. Apply this replacement
to the boundaries of the unpaired faces. The program takes Smith
forms using Euclidean reduction, as in the
[integral calculation for short strips](four-row-closures.md#verification).

Only sizes $d+1,d+2$ remain. Here are the respective counts and the
number of unit factors of the residual boundary. Its only other
nonzero Smith factor is $a$ in each case. A second run reverses both
the orientation order and the order used for pairing.

| Graph | Increasing lexicographic order | Reversed |
|---|---|---|
| $I$ | 124, 60, 59 | 95, 31, 30 |
| $D$ | 18, 18, 14 | 17, 17, 13 |
| $Q_2$ | 295, 218, 200 | 238, 161, 143 |
| $Q_3$ | 340, 210, 195 | 245, 115, 100 |

This proves the integral homology in (1). For example the icosahedron
has $1,30,315,1400,2535,1482,125$ matchings in successive sizes from
zero. Its reverse-order residual matrix has 95 rows, 31 columns
and rank 31. The cokernel is $\mathbb Z^{64}\oplus\mathbb Z/3$.

## From homology to the spaces

**Lemma.** If $|V(G)|-\alpha(G)\ge9$, then $M(G)$ is simply connected.

A maximal matching leaves at most $\alpha(G)$ vertices exposed.
Even after deleting at most four vertices a maximal matching has at
least three edges. The matching complex of a graph with three
disjoint edges is connected. Every other edge is disjoint from at
least one of those three. Fix a vertex $v$ of $M(G)$. For each step
$e_i,e_{i+1}$ in an edge loop choose an edge $w_i$ disjoint from
$e_i,e_{i+1},v$. This is possible since deleting six vertices leaves
more than $\alpha(G)$ vertices. Insert $w_i$ by a triangle move.
Both $w_{i-1}$ and $w_i$ belong to the connected matching complex
obtained after removing the endpoints of $e_i$ and $v$. Replace the
path through $e_i$ by a path there, using the cone with apex $e_i$.
The resulting loop is in the star of $v$. It contracts. $\square$

It follows by Hurewicz that each space is $(d-1)$-connected and
that its homotopy group in degree $d$ is the calculated integral
homology group. Represent the free generators by spheres and extend
a sphere for the torsion generator over a degree-$a$ attachment.
The [Hurewicz map one degree higher](four-row-top-spheres.md#1-a-disc-with-two-labels)
is onto. Add sphere representatives of a basis in that degree.
The resulting map from the wedge in (1) is an integral homology
isomorphism between simply connected CW complexes. Whitehead proves
(1). $\square$

## Reproduction and second algorithm

~~~sh
python3 experiments/verification/check_planar.py
make check-planar
~~~

The first command needs only Python 3.9+ with the standard library.
The second adds a [separate C++17 calculation](../../experiments/verification/planar_scan.cpp)
in three orders, constructing a chain model one graph vertex at a
time. It takes under two seconds for the four examples on the review
machine with Python 3.12.14 after compilation. This proof needs no
exhaustive generation of graphs.
