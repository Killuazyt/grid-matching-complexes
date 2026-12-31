# A finite integral calculation on ten vertices

**[PROVED, computer-assisted]** Let $G$ be a simple graph
on ten vertices admitting a perfect matching. The torsion subgroup
of $H_2(M(G);\mathbb Z)$ is $(\mathbb Z/3)^s$ with $0\le s\le8$.
The upper endpoint occurs. This calculation applies to all such
graphs, including disconnected graphs and graphs with leaves.

## 1. Relative presentation

Choose a perfect matching $F$ and call its five edges the blocks.
In $M(G)$ the union $U$ of the closed stars of these edges is
contractible. Every intersection is the star of the corresponding
subset of $F$, since additions of disjoint edges are compatible.
Thus the nerve is a simplex. A face outside $U$ contains no edge
of $F$ and meets all five blocks. Two graph edges can meet at
most four blocks, so the relative chains in dimension one vanish.
We can therefore compute the entire second homology as the
cokernel of the relative boundary of four-edge matchings.

Label the vertices $0,\ldots,9$ with matched pairs $2j,2j+1$.
In the complete graph retain the $40$ edges between distinct
blocks. A relative triple must use six distinct vertices and
meet all five blocks. On contracting the blocks it consists of
a path of length two and a separate edge. There are $960$
such triples. For each four-edge matching take its signed
simplicial boundary and omit terms that miss a block. The complete
enumeration gives $2400$ two-term and $320$ three-term equations.
For example, a fourth edge added to a triple joins two of
the four yet unoccupied vertices. A three-term equation occurs
when it closes the two-edge path on the blocks to a triangle.
The other five choices give two-term equations, accounting for
$960/3$ and $5\cdot960/2$ equations respectively.

To check orientations, order edges by their larger endpoint
then their smaller endpoint. Use $(-1)^j$ for deleting the edge
with zero-based index $j$ in the matching. For each two-term
equation $a x+b y=0$ with $a,b\in\{\pm1\}$ propagate relative
orientation signs according to $\epsilon_y=-ab\epsilon_x$.
Start each connected component with sign $1$. The verifier
checks every propagation for consistency. It then verifies
that in these same signs every three-term equation has three
equal coefficients. Thus the full presentation uses ordinary
identifications and equations $x+y+z=0$. In particular it
works integrally. For a subgraph containing $F$, retain just
the available triples and the equations from available
quadruples. A deletion term meeting all blocks is automatically
available in that subgraph.

## 2. Checking all graph types

For the graph input start with every
[seven-vertex orbit representative](../../experiments/verification/check_first_homotopy.py).
Extend by one vertex at a time. For each extension test every
choice of neighbours for which the new vertex minimizes the
following code in the new graph:
$$
 c(v)=2^{44}\deg(v)+\sum_{w\sim v}2^{4\deg(w)} .
$$
This code orders first by degree, since the second term is
less than $2^{44}$ on at most ten vertices. It is invariant
under isomorphism. Hence no graph type is lost. Indeed delete
a minimizing vertex and reverse the operation on a retained
copy of the smaller graph. The program tests the degree part
first. If the new degree is one larger than the old minimum,
every old vertex of minimum degree must be among the new
neighbours. A larger increase is impossible.

After reaching orders eight and nine the program may permute
vertices before comparing graphs. To save repetitions it
refines degree colours using neighbour-colour multiplicities
and breaks ties by the old order. It merges two graphs only
if the entire resulting adjacency masks coincide. This simple
test need not remove every repetition. The counts at orders
seven through nine are $1044,12478,278059$ respectively.

For the last extension require minimum degree at least one.
Use a recursive perfect matching test that pairs the least
remaining vertex with each available neighbour in turn.
This gives $15345026$ extensions and $15135731$ positive
matching tests, with repetitions allowed. Relabel the vertices
by the matching found, so that §1 applies.

For each graph the program identifies equal generators and
forms the integer matrix of ternary equations on the resulting
classes, allowing repetitions within an equation. For efficiency
each equation of §1 is stored on its largest-indexed triple
together with the extra edge required to activate it. The other
terms are already present when that triple and extra edge are
present. The matrix is reduced by integral row and column
operations. Move a smallest nonzero coefficient to the corner.
Apply Euclidean steps down its column and then across its row,
restarting when a smaller nonzero remainder appears. Once the
column is clear below the corner, a unit permits eliminating
its variable immediately. For a larger entry, column operations
reduce the remaining row modulo the corner without changing
the other rows. A separated entry can be removed as a direct
cyclic factor. The check rejects any such magnitude except one
or three. Divisibility ordering of the diagonal is unnecessary.
Entries are bounded by an enforced limit $10^6$, and products
and differences use signed 64-bit arithmetic before the check.

The distribution by the number $s$ of order-three factors is

| $s$ | Graph tests |
|---:|---:|
| 0 | 7006237 |
| 1 | 7949301 |
| 2 | 160174 |
| 3 | 9887 |
| 4 | 5321 |
| 5 | 2563 |
| 6 | 1464 |
| 7 | 619 |
| 8 | 165 |

These are test counts including repetitions. Together the
coverage argument and the integer diagonal reductions prove
the assertion. $\square$

## 3. Reproduction

The [driver](../../experiments/verification/check_second_ten.py)
uses standard-library Python 3.9+. The
[compiled check](../../experiments/verification/second_ten.cpp)
uses C++17 with the GCC or Clang bit-count intrinsics.
From the repository root run the following.

~~~sh
make check-odd
~~~

The compiled portion took about 26 seconds on the review
machine with a peak resident size below 22 MiB. There are no
precomputed graph lists or matrix certificates.
