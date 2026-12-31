# Two different sets of homotopy types

**[PROVED, internal review]** Jonathan A. Barmak, [*Star clusters in
independence complexes of graphs*](https://doi.org/10.1016/j.aim.2013.03.016),
*Advances in Mathematics* **241** (2013), 33–57, asks on
[p. 49, after Proposition 5.12](https://www.ancefn.org.ar/user/FILES/PREMIOS/2019/Barmak2013.pdf#page=17)
whether the homotopy types of matching complexes and of independence
complexes of claw-free graphs differ. See also
[the preprint, p. 16](https://arxiv.org/pdf/1007.0418#page=16).
Example 5.9 there distinguishes simplicial isomorphism types.

**Answer.** They differ. The following argument covers also the
convention of allowing parallel edges. For simple underlying graphs
one can distinguish the classes even among connected spaces.
We do not attempt a full classification of the connected spaces.

## 1. The entire disconnected case

For integers $c\ge2$ and $b_i\ge0$, put

$$
 D(b_1,\ldots,b_c)=\coprod_{i=1}^c\bigvee^{b_i} S^1 ,
$$

where a zero bouquet is a point. The following list is exact up to
homotopy.

| Origin of the disconnected space | Possible $D(b_1,\ldots,b_c)$ |
|---|---|
| Independence complex of a claw-free graph | All |
| Matching complex of a simple graph | All $b_i=0$, or $c=2$ with at most one positive $b_i$ |
| Matching complex of a loopless multigraph | At most two $b_i$ positive, or $c=3$ |

In particular the complement of **four disjoint four-cycles** is a
connected claw-free graph whose independence complex is four
disjoint circles. This is not the homotopy type of any matching
complex, even with parallel edges. For simple matching complexes
one circle and **two** isolated points suffice.

**Proof.** In an independence complex of a claw-free graph every
triangle dominates its one-skeleton. A vertex in a different
component would be the centre of an induced claw. So any
disconnected example is a graph, and its components retract up
to homotopy to bouquets of circles. Conversely realize each
positive $b$ by $K_{2,b+1}$ and each zero by a point. The disjoint
union is triangle-free, hence is the entire independence complex
of its complement, whose independence number is at most two.
Thus the complement is claw-free.

For a matching complex of dimension at most one with a disjoint
pair of graph edges $a,b$, every graph edge outside their component
in the complex must meet both. If a **second** component contains
a disjoint pair, it uses exactly the same four graph vertices.
Every graph edge in the first component then meets this new pair
and also lies on these four vertices. All graph edges now lie on
the four vertices. The three partitions into pairs give three
possible components with an edge, each a complete bipartite graph
on two parallel families. If all three occur, all six endpoint
pairs have been used and there are no more components. If just
one component contains an edge, it need not be on four vertices,
but contributes only a single bouquet to the list. This proves
necessity for multigraphs. Conversely use one of the three
partitions per positive $b$, with multiplicities $2,b+1$. If
there are at most two positive entries, use parallel copies of
just one edge in an unused partition for any required isolated
points. The all-zero case can also be realized by a star.

For a simple graph with a positive first Betti number in some
component, take a cycle in that component. Choose a graph edge
$uv$ in a different component. All graph edges on the cycle
meet $uv$ so they are of type $u x$ or $v y$ with $x,y\ne u,v$.
On the cycle there are at least two distinct edges of each type.
A further edge meeting them all and containing $u$ must contain
$v$ as well, since the $v$-edges have distinct other endpoints.
Similarly if it contains $v$. If it contains neither, all other
endpoints of both types must lie among its two ends. There would
be just two edges of each type and each would be disjoint from
only one of the other type, which is impossible on a cycle. Thus
$uv$ is the only possible edge in all other components combined.
It is an isolated vertex of the complex. Conversely, to give
$D(b,0)$ take $uv$ with two leaves at $u$ and $b+1$ other leaves
at $v$. The nontrivial component is exactly $K_{2,b+1}$. This
completes the table. $\square$

## 2. Connected spaces for simple matching complexes

For every $t\ge1$ there is a connected claw-free graph on $12+t$
vertices whose independence complex has homotopy type
$$
              (S^1\times S^1)\vee\bigvee^t S^2 .                 \tag{1}
$$
No **simple** graph has matching complex of that type. The
nonexistence argument is computer-free for $t\ge105$ and uses
a small finite check to get all the way down to $t=1$.

Start from $K_{3,4}$ and take $t$ extra parallel copies of a single
edge. Take its simple line graph. This is a connected claw-free
graph, since three pairwise disjoint edges cannot meet a common
edge. Its independence complex is the matching complex of the
multigraph. Before the copies are added we have the 3 by 4 chessboard
complex. Each vertex link is the 2 by 3 chessboard, a six-cycle.
The space is connected and has 12 vertices, 36 edges and 24 triangles.
Orient each triangle by the row order times the sign of the
permutation of its three columns followed by the unused column.
The two completions of an edge exchange the missing row's column
and the unused column, giving opposite orientations along the
edge. Thus this is a closed connected orientable surface of Euler
characteristic zero, a torus. Each new vertex cones off the same
six-cycle already in the star of the original vertex, giving (1).

Suppose (1) were $M(H)$ up to homotopy, with $H$ simple and
isolated vertices discarded. Its fundamental group $\mathbb Z^2$
is not free. The [infinite reductions in §§2–3](first-homotopy.md#2-four-or-more-independent-edges)
force $\nu(H)=3$ and at most seven vertices. Thus there are at
most $7\cdot15=105$ triangles in $M(H)$, by choosing the omitted
vertex and pairing the other six after padding to seven. This
already excludes $t\ge105$ by the rank of $H_2$. To finish the
small cases use [the seven-vertex calculation](first-homotopy.md#4-the-finite-seven-vertex-calculation).
Among simple graphs giving $\pi_1=\mathbb Z^2$, the only ones
up to isolated vertices are $K_{3,4}$ and the pentagonal bipyramid.
Both have second Betti number one, giving the contradiction.
This example itself uses a parallel family, so it addresses the
simple connected comparison only.

## 3. What higher independence number allows

Both classes have the same [iterated suspension lower bound](suspension.md).
In particular the cup product obstruction used for (1) can only
occur at independence number at most three. This does not classify
the higher homotopy types.

The literature check on 31 December 2026 UTC included the journal
text, the arXiv text index, searches for the author with matching
complexes, claw-free graphs, classification, homotopy types and
suspension, and the OpenAlex incoming citations of
[the article](https://openalex.org/W2145035161). No prior answer
was identified in these searches. This is a limited priority check,
especially for a short observation which could occur without being
indexed as such.
