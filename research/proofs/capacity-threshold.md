# First torsion in bounded degree complexes of simple graphs

**[PROVED, internal review]** The full proof is in
[Part II, pp. 8–14](../../output/pdf/torsion-bounds.pdf) with
[TeX source](../../paper/torsion/transition.tex). Here is a guide
to the statements and the integral steps of the argument.

For a finite simple graph $G$ write $M_d(G)$ for the complex of
edge sets of maximum degree at most $d$. Let $p$ be the size
grading, so we consider $\widetilde H_{p-1}$ over the integers.

## Two sharp lower bounds

For $d\ge3$, torsion requires
$$
                  p\ge P(d)=\lfloor d(d+2)/2\rfloor,
              \qquad |V(G)|\ge d+3.
$$
At $p=P(d)$ it occurs precisely for the capacities given here.

| Capacity | Witness on $d+3$ vertices | First size |
|---|---|---|
| odd $d\ge7$ | delete $(d-7)/2$ independent edges from the complete graph | $(d^2+2d-1)/2$ |
| even $d\ge10$ | delete $(d-10)/2$ independent edges | $(d^2+2d)/2$ |

For $d=3,4,5,6,8$ equality cannot occur. For odd $d\ge15$
and even $d\ge18$ every size from $P(d)$ onward admits a graph
with three-torsion. This quantifies over graphs for each size
separately. The two inequalities are for simple graphs.

## Why the covering resolution is integral

A graph vertex is active if its degree exceeds $d$. The relative
chains of the full simplex modulo $M_d(G)$ resolve into free groups
on pairs $(F,S)$ where $F$ is a set of edges and every vertex of the
nonempty set $S$ violates the bound in $F$. Vertical boundary drops
an edge. The horizontal differential adds a vertex. For fixed $F$
exactness is the simplex calculation on its set of violations.
Only covers $S$ of the graph can survive vertical homology. The
group at size $p$ comes from $|F|-|S|=p$ and satisfies
$2p\ge(d-1)|S|$.

Complementing $F$ gives cochains under bounds $\deg_G(v)-d-1$
on $S$. At $|S|\le d+2$ each positive bound comes with an
edge to an unconstrained vertex. The vertical groups are free,
given by tensors of exterior powers of augmentation kernels.
**Freeness of the terms would not suffice.** To show that the
first differential has primitive image one needs a second
resolution, this time on the labels omitted simultaneously
from the tensors. Lemma 4.2 handles the possible extra row
for the empty label set. No later differential can enter the
first two columns.

For larger covers let $\delta=2p-(d-1)|S|$. It counts external
edges of $F$ plus the sum of unused complementary capacities.
Each vertex with a neighbour outside $S$ costs at least one unit
after collapsing designated leaf stars. For $\delta\le1$,
every surviving dual face lifts individually to a cocycle after
dropping a suitable constraint, so the full column dies. For
$p=P(d)$ and $|S|=d+3$ the budget is two or three. The same
lifting argument leaves at most one vertex incident with external
edges. For $d=3,4$ the possible further column has budget zero
and dies by the same argument.

## Which groups occur at equality

Write $T_m$ for the torsion of
$\widetilde H_{\lfloor m/2\rfloor-3}(M(K_m))$.
It is nonzero for even $m\ge10$ and odd $m\ge13$ and zero
otherwise, by connectivity and
[Jonsson, Theorem 3](https://arxiv.org/pdf/1203.5641#page=3).
After deleting isolates the complete list is as follows.

1. $K_{d+3}$ minus a matching, with $m$ universal vertices,
   gives $T_m$. Theorem 5.1 actually computes every degree
   from the ordinary matching cochains on these $m$ vertices,
   with a truncation for odd $m$ and explicit free summands.
2. For even $d$ there can be $d+3$ active vertices with all
   other vertices leaves at a single active vertex $z$.
   Require at least one leaf and at most two nonneighbours of
   $z$ among the other active vertices. Let $w$ be that number,
   $j=2-w$, and $m$ the number of other active vertices universal
   on the active set. This gives $\binom mj$ copies of $T_{m-j}$
   if $m\ge j$, and zero otherwise.

Discard zero groups in these two cases. Every other graph has zero
torsion in this size. The table of minimum-order witnesses uses
$m=10,13$, and each has torsion exactly $\mathbb Z/3$ in that size.

[Independent full-face calculations](../../experiments/verification/check_capacity_transition.py)
check all fourteen complete graphs minus a matching of orders four
through seven, including $m=0,1$. These tests check indexing and
free ranks. They do not reach the first nonzero torsion example.
