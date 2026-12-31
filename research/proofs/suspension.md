# Iterated suspensions of matching complexes and claw-free independence complexes

**[PROVED, internal review]** This proof uses no computation. It gives
a model for the space being suspended. We count a based one-point space
as a suspension of itself. Write $\Sigma^j$ for reduced suspension
of based CW complexes (equivalently use ordinary suspensions up to
homotopy here). For a finite graph $G$, write $I(G)$ for its
independence complex and $\alpha(G)$ for its independence number.

**Theorem 1.** Suppose $G$ has no induced $K_{1,r+1}$ with $r\ge2$.
Put $b=1+r(r-1)$. If
$$
         1+b+\cdots+b^k\ \le\ \alpha(G),
$$
then $I(G)$ has the homotopy type of a $k$-fold suspension of a
finite based CW complex. In particular

* for a claw-free graph the sufficient thresholds for one, two,
  three and four suspensions are $4,13,40,121$ respectively,
* for an ordinary matching complex the same assertions hold with
  the matching number $\nu$ in place of $\alpha(G)$, and
* for matchings in an $r$-uniform hypergraph the first statement
  applies with $\nu$ in place of $\alpha(G)$.

In the last two cases the graph for the theorem is the line graph.
Disjoint neighbours of a hyperedge must use distinct points on it.
Parallel edges are allowed and repeated copies are distinguished.
At $\nu=3$, $M(K_{3,4})$ is a torus and is not a suspension, so the
first matching threshold cannot be lowered.

## 1. A slice of a coloured complex

**Lemma.** Let $U$ be a nonempty contractible subcomplex of a finite
simplicial complex $X$. Colour the vertices of $X$ with $k+1$ colours,
$k\ge1$, allowing adjacent vertices of the same colour. Assume that
each face outside $U$ uses all colours. Let $Z\subset |X|$ be the
slice on which each colour has total barycentric weight $1/(k+1)$.
Put $Z_U=Z\cap |U|$. Then

$$
        |X|\simeq \Sigma^k \big((Z\sqcup\{*\})/(Z_U\sqcup\{*\})\big).
        \tag{1}
$$

The disjoint point also covers the case $Z_U=\varnothing$.

**Proof.** For $z\in Z$ and $t\in\Delta^k$ multiply the coordinates
of colour $i$ by $(k+1)t_i$. This gives a point of $|X|$ with
colour totals $t$. On $\partial\Delta^k\times Z$ and on
$\Delta^k\times Z_U$ the image lies in $|U|$. Thus the map, with
the extra point sent to the basepoint, factors through
$$
  (\Delta^k/\partial\Delta^k)\wedge
       \big((Z\sqcup\{*\})/(Z_U\sqcup\{*\})\big)
       \longrightarrow |X|/|U|.
$$
It is bijective away from the basepoints and has no further
preimages of the basepoint. Indeed every point outside $|U|$ has
strictly positive totals and can be uniquely normalized to $Z$
without changing its support face. This is a homeomorphism by
compactness and Hausdorffness. In each simplex the slice is empty
or a product of simplices, joined to the other products along
faces. The quotient is therefore a finite CW complex. Collapsing
$U$ is a homotopy equivalence. $\square$

## 2. Forcing each colour

Take an independent set $F$ of cardinality $1+b+\cdots+b^k$.
Let $U$ be the union of its closed stars in $I(G)$, a contractible
star cluster by [Barmak, Lemma 3.2](https://arxiv.org/pdf/1007.0418#page=5).
A face $\sigma$ outside $U$ has a neighbour of every $f\in F$.
A vertex $x$ has at most $r$ neighbours in $F$. Conversely each
$f\in F$ has at most $r$ neighbours in $\sigma$. Both facts follow
from the forbidden induced star.

Order the elements of $F$ in blocks $F_0,\ldots,F_k$ of sizes
$b^0,\ldots,b^k$. Colour $x$ by the first block it meets in its
neighbourhood. If there is none give it the last colour. Suppose
an outside face misses colour $i$. Every element of $F_i$ must
then be met by some member of $\sigma$ meeting an earlier block.
There are at most $r\sum_{j<i} b^j$ such members and each has at
most $r-1$ neighbours left for $F_i$. But
$$
 r(r-1)\sum_{j<i} b^j=b^i-1<|F_i|.
$$
Thus all colours occur. Apply (1). For $k=0$ no assertion is
needed. This proves Theorem 1. $\square$

## 3. A sharper bound from distance

**Theorem 2.** For **any** graph $G$, if $F$ is a set of $t\ge2$
vertices at pairwise distance at least three, $I(G)$ is up to
homotopy a $(t-1)$-fold suspension. In particular $M(H)$ is a
$(t-1)$-fold suspension if the graph $H$ contains an induced
matching of size $t$.

**Proof.** The open neighbourhoods of the vertices of $F$ are
disjoint. Give each such neighbourhood its own colour and the
remaining vertices any colour. Every face outside the star cluster
meets every neighbourhood. The lemma applies. For the second
assertion pass to the line graph. $\square$

The corresponding *connectivity* statement is
[Barmak, Corollary 5.14](https://arxiv.org/pdf/1007.0418#page=17).
For example in a simple graph $H$ of maximum degree $\Delta\ge1$
take a maximum matching and form the graph on its edges in which
two are adjacent if their endpoints are joined by an edge. Its
maximum degree is at most $2(\Delta-1)$. Greedy independent selection
therefore gives
$$
 t\ge\lceil\nu(H)/(2\Delta-1)\rceil.
$$
The guaranteed number of suspensions grows linearly with the
matching number at bounded degree. In a rectangular grid one
can use horizontal dominoes starting at columns $1,5,9,\ldots$
in odd rows and $3,7,11,\ldots$ in even rows, omitting incomplete
dominoes. These form an induced matching.

## 4. Exact single-suspension criterion for ordinary matching complexes

**[PROVED, computer-assisted for the finite exceptional families]**
Let $X=M(H)$ be nonempty and connected, allowing parallel edges.
The following conditions are equivalent.

1. $X$ is homotopy equivalent to a suspension.
2. $\pi_1(X)$ is free.
3. The underlying simple graph with isolated vertices removed
   neither contains the seven-point graph $J$ on exactly seven
   vertices nor is one of $B,T_0,T_1,T_2,T_3$ in the
   [fundamental group theorem](first-homotopy.md).

A suspension of a nonempty finite CW complex has free fundamental
group by van Kampen (one circle for each component beyond the
first). The cited theorem gives the equivalence of 2 and 3.
If $\nu\ge4$ use Theorem 1. If $\nu\le3$ and the fundamental
group is free, the cited decomposition gives a wedge of circles
and two-spheres, hence a suspension. This proves the criterion.

In particular the higher cases have zero products of
positive-degree cohomology classes over every commutative
coefficient ring. A suspension can still have nontrivial stable
operations, as in [the planar transfer](universality.md).
