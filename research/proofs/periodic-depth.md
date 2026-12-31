# A depth formula with periodic boundaries

**[PROVED, internal review]** Choose $A$ on $m$ vertices and $B$ on $n$
vertices, each a path or a cycle. Paths may have one vertex and cycles
have at least three. Use the simple Cartesian product, so periodic
boundary edges are ordinary graph edges. Put $N=mn$ and
$d=\lceil(N-4)/3\rceil$.

**Theorem.** The $d$-skeleton of $M(A\square B)$ is pure and
vertex-decomposable. Its full matching complex has homotopical depth
$d$ and satisfies the link bound (1) of the
[rectangle theorem](rectangle-depth.md). When at least one factor is
a cycle, its connectivity is exactly $d-1$ and the first nonzero
reduced integral homology has degree $d$.

This extends the two-dimensional result to cylinders and tori. It
also supplies an alternative proof for open rectangles. The choice of
directions in the open proof used a bottom row. Here a monotone map
makes the choices simultaneously.

## A side divisible by three

The following argument works for a product of an arbitrary finite
simple graph $J$ with $P_{3b}$ or $C_{3b}$. Use consecutive triples
along the latter factor at each vertex of $J$. Ask all edges between
the middle vertices, with the [decision tree convention](rectangle-depth.md).
For a yes answer replace the two affected triples by the two parallel
pairs of corresponding ends. This never asks either of the pair
edges. Centres not so removed have no neighbours other than their
two ends. For $C_3$ also ask each edge between the ends of an intact
triple. A positive answer leaves the centre alone. We have at most
$N/3$ parts and the lemma of the rectangle proof applies. This is
Jonsson's divisible-side construction, with the last edge of a
cycle allowed.

## All other side lengths

Use the same full blocks, residual strips and corner as in
[§2 of the rectangle proof](rectangle-depth.md). Both remainders are
now positive. With a cycle join the outside boundary of its residual
strip to the opposite boundary of the full blocks. Include all middle
edges across the resulting length-three interfaces in the first round
of questions. Skip an edge already lost with an endpoint. Thus the
marked interfaces are a matching of the queried edges, with no
requirement that the entire list be disjoint. In particular, opposite
sides of a one-cell strip can never both have a mark at the same centre.
A full block still loses only side midpoints. Where no full blocks
exist just use the strip and corner parts.

Let $D$ be the set of full blocks, $H_0$ the bottom-strip blocks
and $V_0$ the right-strip blocks. Vertical neighbours meet across
a north or south side, horizontal ones across an east or west side.
For $H_0\subseteq H\subseteq H_0\cup D$ put

$$
\begin{aligned}
 U(H)&=\{z\in D:\ z\text{ has a marked vertical interface with }H\},\\
 V(H)&=V_0\cup(D\setminus U(H)),\\
 T(H)&=H_0\cup\{z\in U(H):\
       z\text{ has no marked horizontal interface with }V(H)\}.
\end{aligned}
$$

Enlarging $H$ enlarges $U(H)$ and shrinks $V(H)$, hence enlarges
$T(H)$ in the weak sense. Iterate $T$ from $H_0$. The increasing
chain stops at a fixed point $H$. Assign type H to $H$, type V to
$V(H)$, and type M to all remaining full blocks. The fixed point
equation has two consequences.

* No marked interface joins an H to a V. At a vertical mark a V
  in $D$ cannot meet an H by the definition of $U$. At a horizontal
  mark an H in $D$ cannot meet a V by the definition of $T$.
  Strip interfaces of length three have the H strip on a north or
  south side, or the V strip on an east or west side.
* Each M has at least one marked vertical interface with an H and at
  least one marked horizontal interface with a V.

Call these last interfaces the **donating sides** of M. The facing
ordinary triple has lost its centre and both of its ends survive.
It donates these ends to M. No triple can donate twice, since the
centre can be selected only once. An end of a donating triple in a
full block is a corner. The ends of such triples in the strips
are also untouched by the first round.

## The four possible turns

Suppose M has $p$ donating vertical interfaces and $q$ donating
horizontal interfaces, $p,q\in\{1,2\}$. At each of its four corners
on at least one donating side, take that corner together with the
adjacent end across each incident donating side. This is an edge
or a three-vertex path. A path middle has lost both inside neighbours
and its only outside neighbours are its two chosen ends.

What remains in M is a $(3-p)\times(3-q)$ rectangle with possible
deletions of side midpoints. Cover the rectangle before those deletions
by parallel pairs and possibly a singleton, then omit missing vertices.
The following counts include the donor ends.

| $p,q$ | Parts at corners | Further parts at most | Available |
|---|---:|---:|---:|
| $1,1$ | 3 | 2 | 5 |
| $1,2$ | 4 | 1 | 6 |
| $2,1$ | 4 | 1 | 6 |
| $2,2$ | 4 | 1 | 7 |

For ordinary blocks a marked interface through a centre is either a
donation or a pair of facing centres of parallel triples. In the
latter case take the two parallel pairs of ends. Other marks erase
only ends of ordinary triples or optional midpoints of M.
Ask the remaining centre-to-centre edges inside ordinary blocks
as in [§4](rectangle-depth.md). The same partition argument applies,
including to the strips. The corner block touches only endpoints of
ordinary triples. This proves the desired lower bound by the decision
tree lemma with $t=\lceil N/3\rceil$.

## Sharpness

For $m,n\ge2$ use the [class surviving completion](detection.md)
on the spanning open rectangle. In the remaining periodic cases
the graph is a single cycle $C_N$. For $N\equiv0,1\bmod3$ use consecutive
triples along a spanning path, and for $N\equiv2\bmod3$ use the cycle
itself in the same detection criterion. In each case reduced integral
homology in degree $d$ is nonzero. The remaining path cases were treated
in the rectangle theorem. $\square$

## Tests

The [graph test](../../experiments/verification/check_periodic_depth.py)
checks every branch for side lengths from $\{1,2,4,5,7\}$ with at
least one periodic side and no cycles of size below four. There are
31,961 terminal branches and all four turns occur. It also samples
800 larger tori. The divisible-side argument and the fixed point proof
are independent of the test.
