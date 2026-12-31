# Explicit common torsion annihilators for matching complexes

**[PROVED, internal review]** Let $G$ be a finite undirected graph, allowing
loops and parallel edges. For an integer $d\ge1$, write $M_d(G)$
for the simplicial complex of sets of edges with at most $d$ ends
at each vertex, counting a loop twice. Let $b_i$ denote the least
positive integer annihilating the torsion of $H_i(M_d(G);\mathbb Z)$
for every such $G,d$, and introduce $b_i^{\rm pl}$ for planar
graphs. The unrestricted quantity is the one in
[Ai, Ramos and Shi, Theorem 1.6(ii) and Question 8.1](https://arxiv.org/pdf/2611.27657v2#page=25).
We give elementary effective upper bounds. The [first-degree proof](first-torsion.md)
separately gives the exact value for $i=1$. The
[ranked representatives argument](annihilator-rankings.md)
improves the unrestricted asymptotic bound. Section 6 below also
gives an elementary improvement for moderate and large capacities.

**Theorem.** For $p=i+1$ one has
$$
 b_i\le 2^{2^{200p^3}},\qquad
 b_i^{\rm pl}\le 2^{2^{1400p}} .
 \tag{1}
$$
The upper bound in (1) for all graphs answers the general part of
the question. The proof also specifies finite products that annihilate
the groups. The numerical bounds themselves are bounds for those
products and need not be multiples of the torsion orders. The planar
bound applies uniformly over **all** capacities. The only topology
used below is augmented simplicial homology and coning.

## 1. Three elementary reductions

Use the augmented chain complex in matching-size grading. A size
$p$ generator represents dimension $i$. The torsion agrees with
that in ordinary homology, including $i=0$. If $d\ge 2(p+1)$
the complex contains the entire $(i+1)$-skeleton of the simplex
on the edge set. We may therefore take $d\le2p+1$.

**Support.** If there is a family $F$ of more than $2p$ vertex-disjoint
edges, each individually admissible, then $\widetilde H_i=0$.
For every face $\sigma$ of size at most $p$, restrict the complex
to the edge set $F\cup\sigma$. Some edge of $F$ is disjoint from
all endpoints of $\sigma$. It is a cone point of that restriction.
These subcomplexes increase with the face. Thus the augmented
identity through size $p$ is chain nullhomotopic. Explicitly, fill
the empty generator by any vertex in $F$. Once $h$ has been defined
on proper subfaces of $\sigma$, fill $\sigma-h\partial\sigma$
in the cone assigned to $\sigma$. This gives $\partial h+h\partial=1$
in the required sizes, without any flag-complex hypothesis.

Take the endpoints $S$ of a maximal ordinary matching of non-loop
edges. With $r=|S|$ we have $r\le4p$, and every non-loop edge meets
$S$. For $d=1$ discard loops. For $d\ge2$ at most $2p$ distinct
vertices carry a loop, by taking one loop from each in the support
argument. Set aside the looped vertices outside $S$. The other
outside vertices form an independent set $X$ and have neighbours
only in $S$.

**Local reductions.** Suppose there are $p+1$ pairwise disjoint
sets of edges $A_j$ and simplicial self-maps $f_j$ which fix all
edges outside $A_j$, map $A_j$ into itself and factor through
proper subgraphs. If an edge is repeated in a simplex image, the
induced oriented chain is zero in its original degree. The maps
commute since they act on disjoint sets. In size $p$,
$$
 \prod_{j=1}^{p+1}(1-f_{j\#})=0 .
 \tag{2}
$$
Every generator misses some $A_j$, so its corresponding difference
kills the generator. On $H_i$, expansion expresses the identity
as a signed sum of maps through the indicated smaller graphs.
If an integer annihilates the torsion of each intermediate group
it also annihilates the torsion of the original group. Indeed every
map sends torsion to torsion. The same proof works for commuting
maps with disjoint sets of **moved** edges and images outside all
other moved sets.

**Parallel edges.** Keep one representative per endpoint pair,
including coincident endpoints. Any single nonrepresentative edge
can be mapped to the representative with all other edges fixed.
This is simplicial, since degrees do not increase. These maps
commute and each misses the moved edge. By (2) and induction on
the number of edges we may assume at most $p$ extra edges in
total. Isolated vertices may always be ignored.

## 2. Arbitrary graphs

If $|X|>p(r+1)+r$, there are $p+1$ disjoint subsets $B$ of $X$,
each inclusion-minimal subject to $|N(B)|<|B|$. Indeed any set
of $r+1$ outside vertices violates the inequality of Hall's
marriage theorem. Choose a minimal violating subset and remove
it, at most $r+1$ vertices at a time. Isolated vertices have been
removed.

For each chosen $B$, minimality gives $|N(B)|=|B|-1$. After
omitting an arbitrary $x\in B$, Hall's theorem gives a matching
of $B\setminus\{x\}$ to all of $N(B)$. For each $a\in N(B)$
write $e_a$ for its edge in that matching. Send every edge joining
$a$ to $B$ to $e_a$, and fix the other edges. In a simplex the
number of incident edges at $a$ cannot increase, and inside $B$
each image vertex is incident with at most one image edge.
This is a simplicial map for every $d$. It misses $x$ and
factors through the graph with $x$ deleted. Different blocks have
disjoint edge sets even when their neighbour sets overlap.
Applying (2) and induction leaves only graphs with
$$
 |X|\le p(r+1)+r\le 4p^2+5p.
 \tag{3}
$$

For explicit counting, pad the three sets $S$, looped outside
vertices and $X$ by isolated vertices to sizes $4p,2p,4p^2+5p$
respectively, and label the slots. Possible endpoint pairs number
at most
$$
 \binom{6p}{2}+6p+4p(4p^2+5p)\le 60p^3 .
$$
Choose any subset of these pairs, and distribute at most $p$
additional copies among them. The number of graphs, even including
the choice of capacity, is at most
$$
 (2p+1)\,2^{60p^3}\binom{60p^3+p}{p}\le 2^{124p^3}.
$$
They have at most $64p^3$ edges. Take the product of the torsion
orders in degree $i$ of all these models, counting the trivial
torsion group with order one. The preceding reductions prove
that this product annihilates all the original groups. Section 5
bounds its size.

## 3. Two-neighbour vertices for ordinary matchings

The following local identity will improve (3) in the planar case.
Give a graph a distinguished set of vertices and label a matching
by the subset of that set which it covers. For disjoint edge sets
of two graphs meeting only along distinguished vertices, the
matching chains of their union are obtained by taking the
subcomplex of the tensor product on pairs with disjoint labels.
Consequently an integral change of basis within each label and
size can be used before adjoining the rest of the graph.

Let $k\ge3$ independent vertices have the same two neighbours
$a,b$, with no parallel edges at those vertices. Delete these
vertices to obtain $G_0$. Let $C$ denote ordinary augmented
matching chains, and superscripts $+a,+b$ mean supplying a
separate new leaf at each indicated vertex. The original graph
has chain complex isomorphic to
$$
 \begin{aligned}
 C(G_0^{+a,+b})
 &\oplus C((G_0-a)^{+b})[1]^{\oplus(k-1)}
 \oplus C((G_0-b)^{+a})[1]^{\oplus(k-1)}\\
 &\oplus C(G_0-a-b)[2]^{\oplus(k^2-3k+1)} .
 \end{aligned}
 \tag{4}
$$
Here $[s]$ shifts sizes up by $s$, with the usual suspension
sign. All resulting graphs may be realized as subgraphs.

To see this, the local matching complex is the bipartite graph
on $u_1,\ldots,u_k$ and $v_1,\ldots,v_k$ with edges $u_i v_j$
for $i\ne j$. Give $u_i$ label $a$, $v_j$ label $b$, and
each edge label $ab$. This graph is connected when $k\ge3$.
Retain $u_1,v_2$ and their edge, together with the empty generator.
Replace all other vertices by the differences from $u_1$ or $v_2$
on their own side. Each such difference is the boundary of an
integral path. Choose one path per difference. Together with
the retained edge, these paths map to an integral basis of the
augmentation kernel on vertices. Supplement them by a basis of
the graph cycle group, of rank $k(k-1)-2k+1$. The changes are
unimodular and preserve labels. The retained simplex is the
two-leaf piece. Each path and its boundary difference give a
shifted one-leaf piece with the opposite endpoint blocked.
Every cycle blocks both endpoints and contributes shift two.
Gluing the rest of the graph proves (4).

The single-neighbour case with any number of ordinary leaves
has the same elementary reduction. Keep one leaf edge and replace
each additional edge by its difference from the first. Each such
difference is a cycle of size one blocking its endpoint.

## 4. Planar graphs of arbitrary capacity

Start from §1. Mark outside vertices with a loop and outside
vertices incident to any parallel family. There are at most $3p$
of them. Among unmarked outside vertices, those with at least
three distinct neighbours number at most $2r$. Indeed on these
vertices and $S$ take only the intervening edges. Planarity and
the simple bipartite edge bound give $3h\le2(r+h)-4$ when
$h>0$. The other unmarked vertices have degree one or two.

For $d=1$ there are at most $3r$ distinct unordered neighbourhoods
of size two. Choose one vertex per pair and contract one of its
incident edges, obtaining the corresponding simple planar graph
on $S$. For each such neighbourhood keep its vertices when there
are at most two. Otherwise apply (4). For the original degree-one
families keep at most one leaf per row by the single-neighbour
calculation. These operations may be performed simultaneously
before gluing. Every summand has at most $2(3r)+r$ retained
vertices from the low-degree families. Blocked vertices of $S$
are deleted and can only reduce the count.

For $d\ge2$ every unmarked vertex of degree at most two imposes
no condition at all. Replace its incident edges by edges to
distinct fresh leaves, keeping their endpoints in $S$. This
preserves the simplicial complex and planarity. Now reduce the
new leaves at each $a\in S$ as follows. For $k\ge1$ leaves use
the integral exterior-algebra basis
$$
 e_1,\quad e_j-e_1\quad (2\le j\le k).
$$
The augmented boundary is the derivation sending each original
$e_j$ to one, so all the differences are closed. The basis
change preserves the number of edges at $a$, hence respects all
capacity constraints, also in the presence of the other graph
edges. For a fixed set of $t_a$ selected differences the remaining
factor has just the first leaf and capacity $d-t_a$ at $a$, with
a shift of $t_a$. This gives a direct sum of complexes with
possibly unequal capacities. Capacity zero means no incident edge
may be used. Contributions to the original group in size $p$
require $\sum t_a\le p$.

Thus in all planar cases the remaining graph has at most
$$
 r+3p+2r+7r\le43p
$$
vertices. Pad by isolated vertices to $n=48p$. Its simple
underlying graph has at most $3n$ non-loop edges. Including loops
and the at most $p$ extra parallel copies gives at most $200p$
edges. All operations preserved planarity. The capacities for a
given original $d$ are obtained by subtracting nonnegative
integers summing to at most $p$. This extra freedom applies only
to the finite list of test graphs.

Here is a crude self-contained count of the unlabelled simple
planar graphs on $n$ vertices. Add edges to make such a graph
connected, if necessary. Choose a plane embedding and a rooted
ordered spanning tree. There are at most $4^n$ tree choices.
Cut along the tree, equivalently remove the interior of a regular
neighbourhood of the tree on the sphere. This leaves a disc.
At most $2n$ other edges have their endpoints in its $2n-2$
ordered tree corners. For a fixed number $l$ of other edges,
distributing their $2l$ ends in these corners has at most $2^{6n}$
choices. Within a corner the ends are read in order around the
disc. Noncrossing pairing of the ends has at most $4^l$ choices.
These data recover the underlying graph. Including the $2n+1$
choices for $l$ and deleting arbitrary edges of the resulting
connected graph overcounts by at most the product of the indicated
bounds with $2^{3n}$, for an overall upper bound $2^{17n}$.

Choose one representative per unlabelled graph. Adding loops
costs at most $2^n$ choices, distributing extra parallel copies
at most $2^{4n+p}$, and the possible capacity reductions at most
$2^{n+p}$. Include $2p+1$ choices of original capacity and $p+1$
choices of total size shift. Thus at most $2^{1110p}$ tests are
needed. Form the product of their torsion orders in the indicated
sizes. Direct sums in §3 and this section require no factor for
multiplicity. The product annihilates all planar cases.

## 5. Size of the products

For a model with $m$ edges, each boundary column entering size
$s\le p$ has at most $p+1$ entries, all $\pm1$. If the boundary
has rank $a$, the torsion order in that size is the product of
its $a$ nonzero Smith factors, since the next image is free.
It divides any nonzero $a$-rowed minor. Hadamard's inequality gives
an upper bound $(p+1)^{a/2}$, with $a\le2^m$.
Thus the base-two logarithm of the product for all graphs is at
most
$$
 2^{124p^3}\,2^{64p^3}\log_2(p+1)\le 2^{200p^3}.
$$
For planar graphs the corresponding bound is
$$
 2^{1110p}\,2^{200p}\log_2(p+1)\le 2^{1400p}.
$$
This proves (1). $\square$

## 6. A sharper bound for fixed capacity

Write $b_{i,d}$ for the least annihilator when the capacity is
fixed at $d$. For $p=i+1$ we have
$$
 \log_2\log_2\max(2,b_{i,d})
 \le 200\bigl(p^3/d^3+p^2/d+p\log_2(p+1)\bigr).            \tag{5}
$$
In particular the right side is $O(p^2)$ uniformly for
$d\ge p^{1/3}$. A product for this whole range costs at most an
additional $\log_2(2p+1)$ in (5). As before, take $d\le2p+1$,
discard loops when $d=1$ and use induction on the edge count to
keep at most $p$ extra parallel copies.

Put $c=\lceil d/2\rceil$. Take an inclusion-maximal set $F$ of
non-loop edges of degree at most $c$ at every vertex. We may
assume
$$
 |F|\le 2pc/(d-c+1)\le 2p .
$$
Indeed in any face $\sigma$ of size at most $p$ there are at most
$2p/(d-c+1)$ vertices of degree greater than $d-c$, counting loops
twice. If the inequality fails, some edge in $F$ avoids every
such vertex. At each of its endpoints the degree in $F\cup\sigma$
is at most $d$. This edge is a cone point of the restriction to
$F\cup\sigma$, so the chain contraction in §1 applies.

Take $S$ to be the vertices saturated in $F$. Then
$$
 r=|S|\le 2|F|/c\le 4p/(d-c+1)\le 8p/d.
$$
All non-loop edges disjoint from $S$ belong to $F$ by maximality.
Set aside the vertices outside $S$ incident to $F$ or to a loop.
There are at most $6p$ of these, using §1 for loops. Every remaining
vertex has neighbours only in $S$. At such a vertex of total degree
at most $d$ the capacity is automatic. Replace its incident edges
by edges to separate new leaves, retaining their endpoints in $S$.
The matching complex is unchanged. Of these leaves keep at most one
per row in $S$ and at most $p$ further leaves overall. In fact each
additional leaf edge can be sent to the retained one with all other
edges fixed. If there are more than $p$ extras, (2) reduces to fewer
edges. The replacement by leaves has not increased the edge count,
so the induction still applies.

Let $X$ be the remaining outside vertices of degree greater than $d$.
Choose a minimal nonempty $B\subseteq X$ with $|N(B)|<d|B|$.
Such a block can be chosen whenever $|X|>\lfloor r/d\rfloor$,
and then with $|B|\le\lfloor r/d\rfloor+1$. Each row in $N(B)$
can be assigned to an adjacent column of $B$, using each column
at most $d$ times. For any nonempty $C\subseteq B$, the number
of rows in $N(B)$ whose neighbours within $B$ all lie in $C$ is
$$
 |N(B)|-|N(B\setminus C)|\le d|C|.
$$
This gives Hall's condition after replacing each column by $d$
slots. Map all edges from a row into $B$ to one representative
joining that row to its assigned column. This is simplicial.
It misses an edge since there were more than $d|B|$ edges at $B$
and fewer than $d|B|$ representatives. Applying (2) to disjoint
blocks and inducting as in §2 leaves
$$
 |X|\le p+(p+1)\lfloor r/d\rfloor\le p+16p^2/d^2.
$$

For completeness, pad the labelled sets $S$, the vertices set
aside, $X$, and the new leaves with isolated slots to the integer
parts of $8p/d,6p,p+16p^2/d^2,9p$, respectively. In total there
are at most $40p^2$ slots. The number of possible non-loop pairs
touching $S$ is at most
$$
 D=(8p/d)(8p/d+16p+16p^2/d^2)\le 192p^2/d+128p^3/d^3.
$$
Choose a subset of those pairs. All other non-loop pairs can be
listed with $2p$ entries, each either blank or one of at most
$36p^2$ pairs among the set-aside vertices. There are at most
$14p$ slots for loops. Encode the extra parallel copies by $p$
entries, each blank or one of at most $1600p^4$ pairs. Thus
the base-two logarithm of the number of tests is at most
$$
 D+14p+2p\log_2(36p^2+1)+p\log_2(1600p^4+1)
 \le D+37p\log_2(p+1).
$$
Here $36p^2+1\le(p+1)^6$ and $1600p^4+1\le(p+1)^{11}$
for $p\ge1$. There are at most $D+17p\le337p^3$ edges per
test. The rank in §5 is at most $(337p^3)^p$, whose base-two
logarithm is at most $12p\log_2(p+1)$. The same product and
Hadamard argument therefore give (5). $\square$
