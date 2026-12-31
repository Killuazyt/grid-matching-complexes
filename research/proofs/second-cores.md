# The subgraph and minor obstructions in degree two

**[PROVED, computer-assisted]** All graphs here are finite.
For ordinary matching complexes let
$$
 t(G)=\dim_{\mathbb F_3}\operatorname{Tors}H_2(M(G);\mathbb Z).
$$
This makes sense by [the small cases](second-small.md), the
[odd structure theorem](odd-structure.md) and the even argument
below. Write $G_0$ for the simple graph obtained by ignoring loops,
merging parallel edges and deleting isolated vertices. Orders below
count nonisolated vertices. Let $J$ be $K_{3,3}$ with an extra
vertex joined to two points in each shore. A graph of **type $J$**
has seven nonisolated vertices and contains $J$.

**Theorem 1.** There are exactly **235 simple subgraph-minimal
graphs** with $t(G)>0$. The same list consists of all the
minor-minimal simple graphs with $t(G)>0$, for the convention of
merging parallel edges after contraction. Allowing multigraphs
and retaining multiplicities adds exactly one graph, the disjoint
union of $J$ and a pair of parallel edges. The
[complete table](../../experiments/certificates/second-cores.tsv)
lists the simple graphs in its rows with `minimal=1`.
Every minimal graph has a single order-three factor in degree
two. Among the simple ones, ten have nine vertices and 225 have ten.

In particular every subgraph-closed or minor-closed class has
torsion-free second homology for every graph in the class if
and only if it omits the corresponding list. For an individual
simple graph on at most ten vertices, $t(G)>0$ if and only if it
contains a listed simple graph as a subgraph. The restriction on
order in this last assertion is necessary. For example, adjoining
a disjoint edge makes a matching complex contractible.

**Theorem 2.** Let $J^-$ be $J$ with one of the edges at the
extra vertex removed. Let $E$ be the line graph of the graph
obtained by subdividing one edge of $K_{3,3}$ once. If $t(G)>0$,
then $G$ contains $J^-$ as a minor or $E$ as a subgraph. The
exception $E$ has no $J^-$ minor. In every case $G$ contains
the minor $Q$ obtained by adding two edges to the same shore
of $K_{3,3}$. Moreover $G$ contains a subdivision of $K_{3,3}$
using at most four extra vertices. Four are necessary for $E$.
Thus for planar graphs both first and second homology are free
abelian for every capacity $d\ge1$, by
[the first classification](first-homotopy.md) and
[the higher capacity theorem](second-capacity.md).

## 1. Reductions and an exact large-graph formula

The first possible matching size in relative chains after collapsing
the union of the closed stars of a maximum matching $F$ is
$\lceil |F|/2\rceil$. This gives $H_2=0$ for $|F|\ge7$.
For $|F|=6$, each relative triple pairs up the six members of $F$,
with its three edges joining the indicated pairs of members.
Orient triples by the least index in each pair. A disjoint fourth
edge can replace one of the three precisely when it meets the
same pair. Thus all relations kill one generator or identify
two with the same sign. The cokernel is free. At matching number
at most three the second homology is already free by dimension.
This leaves matching numbers four and five.

For a graph with parallel edges let $m_e$ be the multiplicity of
$e$ in the original graph, for $e\in E(G_0)$. Then
$$
 t(G)=t(G_0)+\sum_e(m_e-1)
               [\,G_0-V(e)\text{ is of type }J\,].               \tag{1}
$$
Indeed each duplication adds the suspension of its link, and the
first homology of that link has a single order-three summand exactly
in the indicated case. When only the second term is positive,
$G$ contains $J$ disjoint from a pair of parallel edges.

For simple graphs use the following exact reductions.

* If $G=G_1\sqcup G_2$ with each factor containing an edge, the
  reduced join formula gives
  $t(G)=h(G_1)c(G_2)+c(G_1)h(G_2)$, where
  $h(D)=[D\text{ is of type }J]$ and
  $c(D)=\operatorname{rank}\widetilde H_0(M(D))$.
  There is no Tor term from the two free groups in degree zero.
  Two distinct intersecting edges exist in any factor contributing
  a nonzero $c$, by taking vertices of different components of its
  matching complex.
* For a leaf $v$ adjacent to $u$, the leaf splitting gives
  $t(G)=\sum_{w\in N(u)-\{v\}} h(G-\{u,w\})$.
  If the matching number is five, a fixed matching of size four
  in $G-u$ shows that at most eight summands can be nonzero.
  Each contributing $w$ must be one of its endpoints.

Either reduction gives $J\sqcup P_3$ as a subgraph whenever it
gives positive torsion. In this note $P_3$ is a path on three
vertices. The graph $J\sqcup P_3$ itself has $t=1$ by the join
formula.

Now assume $G$ simple and connected with minimum degree at least
two. For matching number four and order at least ten the reduction
in [second-small.md, §1](second-small.md) gives $t(G)=0$. Indeed
the four-row case has no torsion. Any other positive outcome
would need a seven-vertex odd component of type $J$ contributing
first homology and a remaining piece of matching number one.
Connectedness requires a nonempty barrier, hence its size is one,
and the remaining piece is a star on the singleton components.
These are leaves, a contradiction.

For matching number five and order at least eleven the
[split injection](odd-structure.md#4-splitting) gives the exact rule
$$
 t(G)=
 \begin{cases}
  1,&G-V(e)\text{ has type }J\text{ for some }e,\\
  0,&\text{otherwise}.
 \end{cases}                                                     \tag{2}
$$
To prove this, the injection takes $H_2$ into a direct sum of a
free group and the $H_1$ of the edge deletions of endpoints.
Take $e=ab$ satisfying the condition. The seven nonisolated
vertices of $G-V(e)$ support a graph $C$ containing $J$, and its
remaining set $T$ has at least two vertices. Every point of $T$
has precisely the neighbours $a,b$ in $G$ by the minimum degree
assumption. A different edge $f$ cannot satisfy the same condition.
If it is disjoint from $e$, it lies in $C$ and leaves $T$ at
degree two in $G-V(f)$. If it meets $e$, some point of $T$
remains at degree one. Both contradict minimum degree three in $J$.
This proves the upper bound of one.

For the lower bound choose $x\in T$. The subgraph
$C\sqcup\{ab,ax\}$ gives the suspension of $M(C)$. Collapse the
deletion of the vertex $ab$ in $M(G)$ to obtain
$M(G)\to\Sigma M(G-V(e))=\Sigma M(C)$. On the displayed
subcomplex the map collapses one cone of a suspension, a homotopy
equivalence. Hence its order-three factor survives. This also
gives a copy of $J\sqcup P_3$. In particular (2) is achieved
precisely by joining the two ends of $e$ to all points of $T$
and allowing arbitrary contacts to $C$ consistent with connectedness.

These arguments prove the large-graph assertion without a planarity
test. Every positive simple graph of order above ten contains the
positive graph $J\sqcup P_3$. The ten-vertex bound in
[second-ten.md](second-ten.md), (2), and the leaf formula also
give $t\le8$ at matching number five for simple connected graphs.
The bound is attained in arbitrarily large order by adjoining
a vertex to all of $K_8$ and giving this new vertex at least two
private leaves.

## 2. Lists obtained by deletion

On at most eight vertices the group is free by dimension and the
private-row argument in [second-small.md](second-small.md).
On nine vertices every positive graph has minimum degree at least
two after discarding isolates, by the same proof. The nine-vertex
verification gives 7471 positive tests with repetitions. The
[core verifier](../../experiments/verification/check_second_cores.py)
reduces these to 221 isomorphism types. For each it checks that
adding any missing edge gives one of those same 221 types.
Consequently positivity is upward closed on nine vertices. There
are ten types with no positive one-edge deletion. For each of
these ten, and each vertex $v$, the check finds an incident edge
$vw$ whose endpoint deletion leaves a copy of $J$ as a subgraph.
Thus connecting an additional vertex to any vertex of a nine-point
minimal graph always produces a copy of $J\sqcup P_3$.

On ten vertices with matching number four the first section
already shows that positivity requires $J\sqcup P_3$. For ten
vertices with a perfect matching take the positive tests of
[second-ten.md](second-ten.md). From each graph repeatedly delete
an edge if doing so preserves both a perfect matching and positive
torsion. To generate the possible stopping graphs it suffices to
test every positive graph for the existence of a single such
deletion. Indeed the coverage at order ten is up to isomorphism
and both properties are invariant. The test finds 355 stopping
graphs with repetitions, giving 227 isomorphism types. Exactly
three contain $J\sqcup P_3$.

| Edges | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ten-point stopping types | 1 | 17 | 43 | 30 | 81 | 48 | 7 |
| Ten-point minimal types, including the disjoint union | 2 | 14 | 43 | 30 | 81 | 48 | 7 |

| Edges | 24 | 25 | 26 | 27 | 28 |
|---|---:|---:|---:|---:|---:|
| Nine-point minimal types | 1 | 2 | 1 | 3 | 3 |

Isomorphism tests use a canonical adjacency mask. Start with one
cell of vertices and iteratively split each cell by the tuple of
neighbour counts in all current cells, sorting the subcells by
these tuples. Once stable, if a nonsingleton cell remains choose
one of smallest size, breaking ties by cell position. In turn
individualize each of its vertices as a singleton just before the
rest of that cell and recurse. Return the least adjacency mask at
discrete leaves. Vertices with equal neighbourhoods off their pair
may share one branch because their transposition is an automorphism.
This construction is isomorphism invariant by induction and only
merges graphs whose actual labelled adjacency matrices agree
after permutation. As an independent check, all entries in the
table are recomputed on the full face poset over the integers.
Each has second torsion exactly $\mathbb Z/3$. Moreover the only
possible free groups are in degrees two and three. The earlier
[low-dimensional results](second-homotopy.md) and [matching number
four argument](first-homotopy.md) give the full homotopy type
$P(3,2)\vee\bigvee^{\beta_2} S^2\vee\bigvee^{\beta_3} S^3$.
Reading the two ranks in the table, exactly 44 of the minimal simple
graphs have just the Moore space.

## 3. Survival on adding further edges in order ten

To pass from the stopping list to an exact criterion we must
still check that adding edges preserves positive torsion in this
range. A common cocycle on $M(K_{10})$ does this.

Use the five blocks $2i,2i+1$. On a triple of disjoint edges in
increasing order of larger and then smaller endpoint define
$\lambda$ to be zero if a block edge occurs or a block is missed.
Otherwise cyclically order the three edges so that the first two
meet a common block. Put $\lambda$ equal to the product of
$(-1)^v$ over their six occupied graph vertices, omitting the
vertex of the second edge at the common block. Extend by alternating
signs. The verifier checks all $4725$ four-edge matchings. The
values of the ordinary coboundary are $0,3,-3$ with counts
$4405,160,160$ respectively. Thus $\lambda\bmod3$ is a cocycle.

Restrict to any one of the ten-vertex stopping types or to
$J\sqcup P_3$. The verifier checks by elimination over $\mathbb F_3$
that the system on the full matching complex of this subgraph
$$
              \delta u=\delta\lambda/3\pmod 3                     \tag{3}
$$
has no solution. This says precisely that the class of
$\lambda\bmod3$ does not lift to cohomology over $\mathbb Z/9$.
In one direction a solution makes $\lambda-3u$ a cocycle modulo
nine. In the other, adjust a lifting cocycle by a coboundary
so that its reduction agrees with $\lambda$ on cochains.

For these graphs $H_1$ is free by the first classification.
By universal coefficients the lifting question is therefore the
lifting of a homomorphism from $H_2$ through
$\mathbb Z/9\to\mathbb F_3$. Since the torsion is annihilated
by three, a homomorphism lifts precisely when it vanishes on all
torsion elements. Thus the common cocycle detects a torsion class
on each graph in the list. In particular some torsion class
survives under inclusion into $M(K_{10})$ and hence under inclusion
into every intermediate graph. Any chosen labelling of the tested
graph suffices for this conclusion, by relabelling the complete
graph as well.

This proves upward closure among ten-point graphs containing one
of the 227 stopping types or $J\sqcup P_3$. A nine-point obstruction
in a ten-point graph either leaves an isolated vertex or yields
$J\sqcup P_3$ by §2. This proves the assertion for all simple graphs
of order at most ten. In particular every simple graph with exactly
ten nonisolated vertices and positive torsion maps a torsion
element onto a generator of $H_2(M(K_{10}))\cong\mathbb Z/3$.
The verifier checks this last group independently.

## 4. Minimality under subgraphs and minors

At order nine the ten graphs are minimal by the addition test
of §2. Each of the 224 ten-point stopping types without the
disjoint union is minimal as well. A positive proper subgraph
with a perfect matching would give a positive one-edge deletion
retaining a perfect matching by §3. A positive proper subgraph
without one would have to contain $J\sqcup P_3$ or a nine-point
positive graph. The former has been excluded, and the latter
requires at least 24 edges. The disjoint union is minimal by the
join formula or its edge count. This proves the simple
subgraph list. A proper minor obtained by a contraction or
vertex deletion has at most eight vertices, or at most nine
vertices and at most 21 edges. It cannot be positive. Thus the
simple minor list is identical.

For multigraphs (1) adds only the direct obstruction consisting
of $J$ and a disjoint pair of parallel edges. This has order nine
and is minimal. If a simple ten-point graph in the list gave this
new obstruction after contraction, a single contraction would
have to create the pair. The edge contracted and the two original
edges forming that pair make a triangle disjoint from the
seven-point copy of $J$. This already contains $J\sqcup P_3$ as
a proper subgraph, contrary to minimality. This proves Theorem 1.

## 5. The minor and the subdivision

The ten-point stopping graphs are all connected. To test for
$J^-$, enumerate partitions of their vertex sets into seven
nonempty connected parts by contracting edges three times.
Such partitions suffice since any unused vertices in a connected
minor model may be absorbed into branch sets. For two triples of
parts require all nine contacts across them. The seventh part
must meet at least two on the first side and at least one on
the second. In all but one graph this succeeds. The exception
has mask $20141682807329$, and direct construction gives exactly
the canonical form of $E$. It has no $J^-$ minor by the exhaustive
test. All the nine-point stopping graphs and $J\sqcup P_3$
contain $J$ itself. This proves the first assertion of Theorem 2.

For $J^-$ let the extra point touch $x_1,x_2,y_1$ in the two
shores $x_1,x_2,x_3$ and $y_1,y_2,y_3$. Contract $x_3y_1$.
The merged point and $x_1,x_2$ give the first shore of $Q$,
with $y_2,y_3$ and the extra point on the other side. In the
exceptional graph $E$ the two shores of a $Q$ minor have branch
sets $\{4,5,6\},\{0,1\},\{2,3\}$ and $\{7\},\{8\},\{9\}$ in the
table labelling. The first set meets each of the next two.

To find a shortest subdivision of $K_{3,3}$ take three left
branch points and three pairwise disjoint connected sets avoiding
them, each adjacent to all three points. Each set can be reduced
to a tree joining its three contacts and then to the three paths
from their median, allowing coincident contacts. This produces a
subdivision. Conversely a subdivision gives such sets by assigning
all internal vertices of its paths to their right branch points.
Thus minimizing the number of occupied vertices gives the required
minimum. The verifier tries supports in order of size, omitting
any with a vertex of degree below two on the support and requiring
degree at least three at the left branch points. The counts on
the 227 stopping types are as follows.

| Extra vertices | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Types | 16 | 64 | 94 | 52 | 1 |

The sole final type is $E$, as can also be seen by reading the
table. The remaining obstruction graphs contain $K_{3,3}$ itself.
This proves Theorem 2. $\square$

## 6. Reproduction and table format

From the repository root use the following commands with C++17
and standard-library Python 3.9+.

~~~sh
make check-cores
~~~

The program recreates the table before comparing it byte for
byte. Adding `--write PATH` instead writes the regenerated table at
that path. Each graph uses labels starting at zero and mask index
$v(v-1)/2+u$ for $u<v$. The last column gives the edge pairs
explicitly. The type records the nine-point list, the ten-point
perfect-matching list or the extra disjoint union. The minimal
flag discards the three redundant stopping graphs. The next two
entries are the free ranks in homological dimensions two and
three. In the two model columns, digits in one group form one
branch set. The comma-separated groups in the first give the
three left parts, three right parts and the apex of $J^-$ in
that order, with the required apex neighbours listed first
on each shore. A dash means the exception $E$. The second model
gives the three left singleton parts and the three right
connected sets for a shortest subdivision.
