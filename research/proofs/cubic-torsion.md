# Moore spaces on cubic graphs from four rows

**[PROVED, computer-assisted]** There is a 3-connected cubic bipartite
graph on 16 vertices whose matching complex is a Moore space of
order three. Another such graph, on 48 vertices, has a Moore summand
of order 27. The table gives the full homotopy types in six cases.

## Reading the table

Start with $P_4\square P_n$. The rows are numbered from zero.
Join row $i$ in the last column to row $\pi(i)$ in the first.
The four images of $0,1,2,3$ are written in order. Then remove a
perfect matching on the middle two rows. Read the word from left
to right. A $V$ deletes the middle vertical edge in the next column.
An $H$ uses the next two columns and deletes both horizontal edges
between them in the middle rows. The seam itself is retained.

Write $M(a,d)=S^d\cup_a e^{d+1}$ for the Moore space. The indicated
list $L$ gives orders, with a superscript in parentheses denoting
repeated entries. The ordinary matching complex of each graph $G$
is homotopy equivalent to
$$
 \bigvee^b S^d\ \vee\ \bigvee_{a\in L} M(a,d)
       \ \vee\ \bigvee^c S^{d+1}.
 \tag{1}
$$

| $n$ | $\pi$ | Word | Bipartite | $d$ | $b$ | $L$ | $c$ |
|---:|:---:|:---|:---:|---:|---:|:---|---:|
| 4 | 0321 | VVH | yes | 4 | 0 | 3 | 0 |
| 4 | 3120 | HH | no | 4 | 0 | 6 | 6 |
| 9 | 1230 | VVHVHVV | yes | 11 | 50 | $3^{(5)},12$ | 34 |
| 12 | 0321 | VVVVVHVHH | yes | 15 | 254 | $3^{(6)},27$ | 1640 |
| 12 | 0213 | HVHVVVHH | no | 15 | 363 | $3^{(12)},6,24$ | 2453 |
| 12 | 0132 | HVHHVHH | no | 15 | 247 | $3^{(10)},6,36$ | 2103 |

The two outer edges of each vertical column give $2n$ disjoint
edges. The middle matching deletes exactly one incident edge at each
vertex of degree four. The graphs are therefore cubic. The
[program](../../experiments/verification/check_cubic.py)
checks connectivity after deleting each pair of vertices and checks
the bipartition column by an independent two-colouring search.
For each positive entry, the parity of row plus column works.

## Integral verification

Use the boundary on matchings including the empty matching. The key
for the code is size $k$, so the two degrees in (1) appear at
$k=d+1,d+2$. Order the edges by columns, introducing edges from the
preceding column first, then the vertical edges. End with the seam.
At a cut, label each generator by the set of occupied vertices that
occur again in later edges. For a new edge $xy$, adjoin shifted copies
of the generators with neither $x$ nor $y$ occupied. The boundary
of a copy $\bar z$ is $z-\overline{\partial z}$ by placing $xy$
first. The label of $\bar z$ also occupies $x,y$. Forget the finished
vertices and perform the equal-label unit cancellations from the
[strip computation](four-row-closures.md#verification).
A differential only decreases the label under inclusion. Thus each
cancellation is valid on the subcomplex avoiding any choice of future
endpoints. Its contraction commutes with restriction to all those
subcomplexes. Equivalently, one may filter by the remaining edges and
cancel the same acyclic pair in every compatible summand.

At the end take integer Smith forms, checking the square of the
differential. In degree $k$ subtract the ranks of both adjacent maps
from the number of generators. The nonunit factors of the incoming
map give the torsion. Indeed the quotient of the chain group by
incoming boundaries maps onto the free group of outgoing boundaries
with kernel the desired homology. The possible degrees and the
list of nonunit factors are exactly as in (1), allowing zero entries
in the free ranks. The program asserts vanishing in all other degrees.

The separate [vertex sweep](../../experiments/verification/planar_scan.cpp)
introduces a whole star at each step, with all new edges mutually
exclusive. It repeats the calculation in three different vertex
orders and checks the answers by another Smith algorithm. For both
16-vertex graphs a third calculation uses
[all matchings](planar-torsion.md#a-calculation-on-all-faces) in
two orders. All three methods work over the integers.

## Lifting

For any graph with at least five disjoint edges the matching
complex is simply connected. In fact take the union of the closed
stars of those five vertices of the complex. Every intersection of
a nonempty subfamily is the closed star of the corresponding face,
since pairwise disjointness suffices. This union is contractible by
the nerve lemma. Each matching of size at most two meets at most four
of the fixed edges, so the union contains the entire 1-skeleton.
Cellular approximation proves the assertion.

Now use Hurewicz in degree $d$, surjectivity in degree $d+1$ and
the homology Whitehead theorem as in the
[order-nine calculation](four-row-nine.md#3-realizing-the-homotopy-type).
This gives (1). Coprime factors of any one order can also be separated
as Moore summands. Choose generators of their cyclic subgroups in
degree $d$, extend over their degree maps, and use Whitehead again.
For instance the fifth row includes an order-eight summand. $\square$

## Running the verification

~~~sh
python3 experiments/verification/check_cubic.py
make check-cubic
~~~

Python 3.9+ with the standard library suffices for the first command.
The second adds a C++17 compiler supporting checked integer operations
(GCC or Clang). The initial run with explicit edge deletions and a
second run from the words give the same groups. The table gives
existence results. It does not give minimal orders or a classification
of torsion in cubic graphs.
