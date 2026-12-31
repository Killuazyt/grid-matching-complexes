# The least first-degree annihilator is three

**[PROVED, computer-assisted]** This answers the first part of
[Ai, Ramos and Shi, Question 8.1](https://arxiv.org/pdf/2611.27657v2#page=25).
We work over $\mathbb Z$. For a finite undirected graph $G$, allowing
loops and parallel edges, $M_d(G)$ is the simplicial complex of sets
of edges of degree at most $d$ at each vertex. A loop counts twice,
and $d\ge1$ is arbitrary. Write $M=M_1$.

**Theorem.** Let $J$ be $K_{3,3}$ with one additional vertex joined
to two vertices in each shore. Remove loops from $G$, suppress
parallel copies and delete isolated vertices to obtain $G_0$.
Then
$$
 \operatorname{Tor} H_1(M_d(G))\cong
 \begin{cases}
  \mathbb Z/3,&d=1,\quad |V(G_0)|=7,\quad J\subseteq G_0,\\
  0,&\text{otherwise}.
 \end{cases}                                                       \tag{1}
$$
Containment is ordinary subgraph containment, with arbitrary
relabelling. Consequently the least positive $b_1$ in their
Theorem 1.6(ii) is exactly $3$. The proof reduces the computation
to graphs on seven vertices.

The general [upper bound](annihilator-upper.md) is proved separately. The
lower bound for $b_1$ from $K_7$ is classical, due to Bouc, and is
explicit in the question. [Karasuma, Remark 5.6 and Proposition
5.7](https://zenodo.org/records/25632758/files/odd_torsion_paper.pdf#page=13)
already identified $J$ and gave the calculation at 13 edges.
Formula (1) treats all graphs and capacities, including the exact
criterion for larger edge sets.

## 1. Parallel edges and capacities at least two

Parallel copies never change first-homology torsion. Indeed suppose
$e,f$ are distinct parallel edges, including the case of two loops
on the same vertex. If they are forbidden individually, remove them.
Otherwise build the complex by restoring $f$ to the deletion.
Its link in the full complex lies in the closed star of $e$ in
the deletion. For a face in the link not already containing $e$,
replace $f$ by $e$. The link thus maps trivially on $H_1$.
Attaching the cone on it adds at most a free group in degree one,
by the exact sequence and freeness of reduced $H_0$. This includes
an isolated new vertex. We may keep one copy of each edge.

For $d\ge4$ every triple is legal after this simplification, since
there is at most one loop at a given vertex. For $d=3$ the 1-skeleton
is complete. If there is no non-loop edge, again every triple is
legal. Otherwise choose a non-loop edge $e$ and collapse the tree
of all edges in the complex from the vertex $e$ to the other
vertices. A pair $x,y$ gives zero in first homology whenever
$e,x,y$ is a triangle. The only surviving pairs consist of a loop
at one end of $e$ and another non-loop incident to that end.
Orient all such pairs from loop to non-loop. A triangle now has
at most two surviving sides, and if two survive, their signs
are opposite in its boundary. Thus the remaining relations only
kill or identify generators. This gives a free group in homology.

For $d=2$ let $L$ be the complex on the non-loop edges. It has a
complete 1-skeleton. If there is no vertex common to all these
edges, then $H_1(L)=0$. In fact the only missing triangles are
triples incident to the same vertex. Any two of the triple have
just that vertex in common. Cone the boundary by an edge avoiding
it, which gives three legal triangles. The triangles of a complete
graph generate its cycle group. In the other case $L$ has
dimension at most one, since all edges have a common endpoint.

The union $A$ of the closed stars of the loops, if nonempty, is
contractible. A loop excludes precisely the other edges at its
vertex, and distinct remaining loops have different vertices.
Every nonempty intersection of these stars is therefore the star
of the whole set of indicated loops. Apply the nerve lemma. We
have $M_2(G)=A\cup L$. Mayer–Vietoris gives a free group in
degree one when $H_1(L)=0$. When $L$ is a graph, the additional
term $H_1(L)/\operatorname{im} H_1(A\cap L)$ embeds in
$H_1(L,A\cap L)$, free because it is the homology in top degree of
a graph pair. Both assertions also hold for an empty intersection.
With no loops we use just $L$. This proves (1) for $d\ge2$.

## 2. Four disjoint edges suffice for freeness

Now $d=1$. Loops and isolated vertices are immaterial. Assume the
graph is simple. Suppose $e_1,\ldots,e_4$ are disjoint edges in $G$.
The union $A$ of their closed stars in $M(G)$ is contractible.
Pairwise disjointness suffices for a matching, so every intersection
is a star. Also $A$ contains all vertices of the complex. We may
compute $H_1(M(G))$ by the relative chains modulo $A$.

A relative generator is a pair $x,y$ of disjoint graph edges
meeting all four $e_i$. Hence $x$ joins two of the four endpoint
sets, and $y$ joins the complementary two. Orient each generator
from the edge whose two sets include the first set to the other
edge. In a triangle two surviving pairs sharing $x$ must have the
other edges joining the very same two sets complementary to those
of $x$. Their mutual pair is therefore absent from the relative
chains. The two surviving pairs point both towards or both away
from $x$, so their signs in the triangle boundary are opposite.
Once more we get only killings and identifications. This proves
freeness.

If the maximum matching has at most two edges, the complex has
dimension at most one. There is also no torsion if at least two
components of $G$ have edges, since the complex is then a join
of two nonempty complexes, with first homology given by the
tensor product of their reduced groups in degree zero.

## 3. Three disjoint edges on at least eight vertices

It remains to consider a connected simple graph of matching number
three. At a vertex $v$, build $M(G)$ from $M(G-v)$ by attaching
one cone for each neighbour $w$, with apex $vw$ and base
$M(G-\{v,w\})$. No two apices occur together. In the exact sequence
of the pair the relative group in degree one is free, by the
direct sum of the cone pairs. Hence **if the cycles from those
bases generate $H_1(M(G-v))$, there is no first-homology torsion**.
This applies immediately at the neighbour of a leaf.

Another useful case is three distinct vertices with the same two
neighbours $v,u$ and no others. In $M(G-v)$ the three vertices
corresponding to their edges at $u$ are pairwise nonadjacent and
have identical open neighbourhoods. A chordless cycle uses at
most two of them. If it used all three, a cycle neighbour of
one would have three neighbours on the cycle. Every cycle is an
integral sum of chordless cycles by cutting along chords. Each
chordless cycle thus omits one of the three vertices, and lies
in a cone base as above. This proves freeness in this case too.

Suppose now that $|V(G)|\ge8$ and the minimum degree is at least
two. By the [Tutte–Berge formula](https://homepages.cwi.nl/~lex/files/tutteb.pdf)
there is a set $S$ with
$$
       |S|+\sum_{C\text{ component of }G-S}\lfloor |C|/2\rfloor=3.
$$
It is nonempty by connectedness. If $|S|=1$ there are no singleton
components, so at most six vertices outside $S$. If $|S|=2$ all
but at most three vertices outside $S$ are singletons. At least
three such singletons have precisely the two neighbours in $S$.
The preceding argument applies.

If $|S|=3$, all components outside $S$ are singletons. Let $m\ge5$
be their number. Delete the edges inside $S$ for the moment. Putting
one back adds a cone on a discrete complex or an isolated vertex,
since the graph outside the endpoints has a one-vertex cover.
This preserves first torsion by the same exact sequence. Call the
three vertices of $S$ rows and the other $m$ vertices columns.

Choose a row $v$ with at least four neighbours, possible since
$2m\ge10$. Delete it. The remaining
matching complex is the bipartite graph on the two rows of edges,
with adjacency between opposite rows precisely for different
columns. Each chordless cycle uses at most four columns. To see
this, write its length as $2r$. A vertex has $r-2$ non-neighbours
on the opposite side of the cycle and at most one in the entire
opposite side. Thus $r\le3$. At $r=3$ the column sets on the two
sides coincide, since every vertex has its unique non-neighbour
on the other side. At $r=2$ the four vertices suffice. Any cycle of these
types missing some column adjacent to $v$ lies in the corresponding
cone base.

The only remaining possibility is a square on four distinct columns
that exhaust the neighbours of $v$. Choose a fifth column $j$.
It contains both remaining rows, as it misses $v$ and has degree at
least two. The vertex in column $j$ of the first remaining row is
adjacent to both opposite-row vertices of the square. Use this
two-edge path to split the square into two squares. Each omits
one of the two original first-row columns. Thus the cone bases
generate in this last case too. This exhausts the graphs with at
least eight vertices after deleting isolated vertices.

## 4. Finite verification

Run the [standard-library verifier](../../experiments/verification/check_first_torsion.py)
with Python 3.9 or later.

~~~sh
python3 experiments/verification/check_first_torsion.py
~~~

The program includes graphs of smaller order by adding isolated
vertices. Begin with the empty graph. To each representative on
$k-1$ vertices add the new vertex with any of its $2^{k-1}$ possible
neighbour sets. This includes every type, by deleting one vertex.
Order the vertices by degree, permute within each degree class,
and keep the lexicographically least sorted edge list. Isomorphic
graphs have the same candidate lists. As an additional check the
sum of the orbit sizes $k!/|\operatorname{Aut}(G)|$ must equal
$2^{\binom{k}{2}}$. The resulting counts are $1,2,4,11,34,156,1044$
through order seven.

For each graph compute the first torsion twice. First use all
matchings, [unit cancellations and Smith form](planar-torsion.md#a-calculation-on-all-faces).
For the second calculation reverse the edge order and take the full
triangle matrix on pairs of disjoint edges. Its cokernel has the
same torsion as $H_1$ since the image of the next boundary is free.
Eliminate coefficients of absolute value one by subtracting column
multiples and deleting the pivot column and row. This just clears a
unit Smith factor. In every test the remainder has rank zero or
one, checked by proportionality to one column. In rank one the gcd
of all entries is its only nonzero Smith factor.

A separate predicate tests containment of every relabelling of
$J$, accepting if at least one succeeds. The only nonzero torsion
is a single group of order three, present precisely on the 40
isomorphism types containing $J$.

| Edges | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Types with first torsion | 1 | 3 | 9 | 10 | 8 | 5 | 2 | 1 | 1 |

As a redundant check, the verifier also tests the five possible
three-row bipartite graphs with at least five columns of degree at
least two and all row degrees at most four. Their column counts,
ordered by the three degree-two types and then the full columns,
are $(1,1,1,2),(1,1,2,1),(1,1,3,0),(1,2,2,0),(2,2,2,0)$.
All have torsion-free first homology. This completes the proof of (1). $\square$
