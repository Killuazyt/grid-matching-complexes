# The least second-degree annihilator is three

**[PROVED, computer-assisted]** Use arbitrary finite undirected
multigraphs, arbitrary uniform integer capacities $d\ge1$ and
integral homology. A face of $M_d(G)$ is an edge subset with
degree at most $d$ at every vertex, counting a loop twice.

**Theorem.** The least positive integer annihilating the torsion
in every $H_2(M_d(G);\mathbb Z)$ is $b_2=3$. The same lower bound
already holds for simple bipartite graphs at capacity one.

This determines another constant from [Ai, Ramos and Shi,
Theorem 1.6(ii)](https://arxiv.org/pdf/2611.27657v2#page=4).
Their [Question 8.1](https://arxiv.org/pdf/2611.27657v2#page=25)
explicitly singles out $b_1$. See [degree one](first-torsion.md)
for that question and [the effective bound](annihilator-upper.md)
for all degrees.

## Proof and dependencies

At capacity at least two there is no second torsion by
[the capacity reduction](second-capacity.md). It includes the
links that occur on restoring parallel copies. For capacity one,
ignore loops and let $m$ be the maximum number of disjoint edges.

| $m$ | Reason | Torsion in degree two |
|---|---|---|
| At most 3 | The complex has dimension at most two | Zero |
| 4 | [Tutte–Berge reduction, four-row boards and nine points](second-small.md) | Killed by three |
| 5 | [Odd first-degree reduction](odd-structure.md) and [ten points](second-ten.md) | Killed by three |
| 6 | [Even first-degree basis](line-graph-equality.md) with three pairs | Zero |
| At least 7 | The union of the closed stars of a maximum matching is contractible and contains the two-skeleton | Zero |

In the last row the relative complex has no cells in dimension
two, as three edges can meet only six members of the matching.
In the fourth row the basis is integral. In the third row the only
smaller odd matching number needed after a deletion is three,
handled by [the first torsion proof](first-torsion.md). Thus the
calculation has no dependence on the homotopy conclusions below.
The lower example is $H_2(M(K_{5,5}))=\mathbb Z/3$, with a
[direct calculation](odd-presentation.md#5-examples). This is the
classical five-by-five chessboard example. $\square$

Run `make check-second` for the finite inputs, including the
seven-point checks. A separate [verification at matching number
five](second-five.md) removes the use of the odd structural
reduction by computing the possible relations from external
vertices. Run `make check-second-full` for this additional, longer
calculation. It is unnecessary for the stated theorem.

## Consequences

In the [homotopy classification](first-homotopy.md) at $m=4$
the two-dimensional Moore groups are now restricted to order
three. At $m=5$ the [dimension-four argument](second-homotopy.md)
splits off all degree-two spheres and Moore spaces. It leaves
open the list of possible cyclic factors in degree three.
The claim about $b_2$ concerns torsion exponent. Even the number
of copies of $\mathbb Z/3$ is unbounded. For instance the
disjoint union of $K_7$ and the star $K_{1,t+1}$ gives the join
of $M(K_7)$ and $t+1$ points, hence the wedge of $t$ suspensions
of $M(K_7)$, with $t$ factors in degree two.
