# All links in strips with a prescribed first layer

**[PROVED, computer-assisted]** Write $M(G)$ for the complex of all
matchings of the finite simple graph $G$. Let $H$ be one of the following
graphs on $m$ vertices.

* $P_m$ for $1\le m\le11$.
* $P_2\square P_b$ for $b=2,4,5$.
* $P_2\square P_2\square P_2$.
* $P_2\square C_5$.

Let $G_n(W)$ be $H\square P_n$ for $n\ge1$ with modifications specified
by a word $W$ of length $m$. At each vertex of the first layer D deletes
the vertex, R retains it, and P retains it and adds a pendant edge to
a new vertex. Put $\eta(K)=2+\operatorname{conn}(K)$, so the empty
realization has index zero and a contractible space has infinite index.
A matching $F$ has size $|F|$ and set of endpoints $V(F)$.

**Theorem.** For every word $W$ and every matching $F$ in $G_n(W)$,

$$
mn-3\bigl(|F|+\eta(M(G_n(W)-V(F)))\bigr)\le v_H(W),
\tag{1}
$$

where the integer weights are given in the
[certificates](../../experiments/certificates). The weight for
the ordinary graph, $v_H(\mathrm R^m)$, is at most one.

**Corollary.** In a product of paths on $N$ vertices, if the product
of all but one of the side lengths is at most eleven, homotopical
depth is exactly $\lceil(N-4)/3\rceil$. If at least two sides are
nontrivial, the connectivity is one less and the first nonzero degree
of reduced integral homology is $\lceil(N-4)/3\rceil$.

Indeed, on the ordinary graph (1) gives the lower link estimate
$|F|+\eta\ge\lceil(N-1)/3\rceil$. The link of a face in a skeleton
is the corresponding skeleton of its link, so this implies the
depth bound as in the [four-row proof](four-row-support.md). If any
factor is divisible by three use the [divisible-side argument](periodic-depth.md).
Ignoring factors of size one, every product through eleven with at
least two factors and with no side divisible by three is $2\times2$, $2\times4$, $2\times5$ or
$2\times2\times2$. For a single path the [rectangle proof](rectangle-depth.md)
also gives sharpness. Otherwise the
[class surviving edge additions](detection.md) gives sharpness.

For the ordinary path layers, the [geometric proof](rectangle-depth.md)
already handles unbounded width. The interest of (1) is in the other
layers and in the uniform estimate on all the modified graphs.
The proof does not give vertex decomposability for all these graphs.

## One layer

We give the precise inequalities verified by the short
[C++17 program](../../experiments/verification/check_depth.cpp).
It takes the weights as untrusted input. Use the two cutting rules,
the link convention and the join inequality of
[§1 of the four-row proof](four-row-support.md).
Only the lower bound on $\eta$ is used.

A local graph $C$ consists of an induced subgraph of $H$ with zero,
one or two leaves added at each remaining vertex. Define a lower bound
$q(C)$ on $\eta(M(C))$. When there is an added leaf, choose one leaf
edge $ab$, with $a$ the leaf. Take the minimum of
$1+q(C-\{b,c\})$ over the other edges $bc$ at $b$. The empty minimum
is infinity. Deleting isolated vertices, such as unused leaves at a
removed vertex, has no effect. To justify this step, the matchings
allowing only $ab$ at $b$ form a cone. Each other choice $bc$ at $b$
adds a cone along the complex with $b,c$ deleted. Intersections of
distinct added cones lie in the original cone. Its collapse gives
the wedge of the corresponding suspensions, with a new component
if the attaching complex has only the empty face. This works even
when $H$ has cycles.

In a graph with no added leaves put $q=0$ for no edges and $q=\infty$
for a component that is a single edge. In the other cases take

$$
q(C)=\max_{xy\in E(C)}
\min\bigl(q(C-xy),\,1+q(C-\{x,y\})\bigr),
$$

where $C-xy$ deletes just the edge. This is Rule 0. Both recursions
decrease graph size. The [layer calculation](../../experiments/verification/depth_layers.hpp)
uses these choices, taking the least-indexed vertex with an added leaf
first. It gives valid lower bounds whether or not all are sharp.

## The inequalities

Write $v=v_H$. Check the following for every word $W$.

1. **Fixed internal edge.** For each edge of the first layer including
   any added leaf edge, let $W'$ replace by D the letters at its endpoints
   in $H$. Check $v(W')-3\le v(W)$.
2. **One column.** Check $m-3q(G_1(W))\le v(W)$.
3. **Fixed seam edges.** Choose any subset $T$ of nondeleted positions
   in $W$. On the first layer replace those positions by D. Start a
   suffix word $Z$ with D on $T$ and R everywhere else.
   Each remaining nondeleted position is pending. Select a pending
   position and one of the following rules, then require both branches.
   The next selection can depend on the branch.

| Rule | First branch | Second branch |
|---|---|---|
| 0 | Keep both letters | Delete both, add one shift |
| 1 | Delete the left vertex and put a pendant on the right | Add a pendant on the left and keep the right vertex |

Each processed position stops being pending. On the left an additional
pendant may give a second leaf. At a leaf of this binary decision tree
let $C$ be the resulting first layer, $Z$ the updated suffix word and
$h$ the total number of shifts. The test is

$$
v(Z)-3q(C)\ \le\ v(W)-m+3|T|+3h.
\tag{2}
$$

## Why the finite checks suffice for every length

Induct on $(n,w)$ in lexicographic order, with $w$ the base-three
index of $W$ using D, R, P as $0,1,2$. If $F$ contains a first-layer
internal edge, remove that edge and pass to $W'$ as above. The
remaining matching is a matching there, and deleting its endpoints
gives the required link graph up to isolated vertices. Its index
$w'$ is strictly smaller. The first inequality proves (1).
This leaves the empty matching at $n=1$, treated by the second
inequality.

At $n\ge2$ the remaining $F$ consists of fixed seam edges at positions
$T$ and a matching $F'$ wholly in the suffix. Their endpoints are
removed. In the link graph cut the other seam edges by the verified
tree. When a right endpoint is already occupied by $F'$, Rule 0
has only its first branch. In Rule 1 the extra right leaf then becomes
isolated. Its two branches are deletion of the left vertex and addition
of a pendant at that vertex. They still give the lower bound by the
cofiber argument of [§1](four-row-support.md). Thus the tree covers
all actual branches without needing the suffix matching in advance.
In particular no branch used deletes a required endpoint of $F'$
from its ambient suffix graph.

At termination the link graph is the disjoint union of $C$ and the
link of $F'$ in $G_{n-1}(Z)$, up to isolated vertices. Its index is
bounded below by the sum of the two indices. The induction hypothesis
on the suffix, (2) and $|F|=|T|+|F'|$ give

$$
\begin{aligned}
mn-3\bigl(|F|+h+q(C)+\eta(M(G_{n-1}(Z)-V(F')))\bigr)
&\le m-3(|T|+h+q(C))+v(Z)\\
&\le v(W).
\end{aligned}
$$

Both cutting rules take a lower bound by the minimum of their shifted
branch indices. This proves (1) at the root and finishes the induction.
$\square$

## Reading and checking the certificates

The first line specifies the layer. A positive integer denotes the
path with that many vertices. A product such as `2x5` denotes the
corresponding product of paths. The label `2xC5` gives a pentagonal
prism with the two extra pairs $0,8$ and $1,9$. Index vertices starting at zero,
with the first coordinate varying fastest. Thus the cube is indexed
by binary digits. The next $3^m$ integers in order give $v(W)$ at
indices $\sum_{i=0}^{m-1}W_i3^i$ using the digits specified above.
Lines of 27 entries have no mathematical significance.

The verifier loops over all words and fixed subsets, exactly $5^m$
pairs per graph. It implements (2) by a Boolean recursion on the
pending positions. The cache key encodes the left layer in radix four,
the suffix in radix three and the pending set in radix two. Its value
is less than $24^m$ and the largest permitted $m$ is twelve. The table
index uses unsigned multiplication, but a hit requires equality of
the complete key. For a fixed key success is monotone in the budget.
A successful budget and a failed budget bound future answers.
Collisions only evict entries. The finite scores and changes are
bounded in magnitude by $6m$, far below the sentinel 1000.
A local infinity is accepted explicitly.

The sixteen input files give 397,020 words and 81,348,280 pairs.
Run `make check-depth`. The longest check takes about half a minute
locally. [Generation and restart instructions](../../experiments/README.md)
are separate. No convergence assertion about an infinite search is
part of the theorem.
