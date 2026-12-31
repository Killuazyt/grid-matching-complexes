# Prescribed suspensions in Hamiltonian graphs of logarithmic girth

**[PROVED, internal review]** All matching complexes here are ordinary.
Write $\Delta(G)$ for the maximum
degree and $M(G)$ for the complex of all matchings. The order is
the number of vertices. We use $\Sigma$ for suspension and require
a homotopy equivalence with a wedge including the indicated summand.

**Theorem A.** Fix $r\ge3$. Let $G$ be any finite simple graph with
$n$ vertices, $e>0$ edges and $\Delta(G)\le r$. Take integers $g\ge6$,
$D\ge0$ and $\epsilon$, and put
$$
 N=n+3D+\epsilon,\qquad
 \epsilon_+=\max(\epsilon,0),\quad
 \epsilon_-=\max(-\epsilon,0).
$$
There is a constant $C_r$ with the following property. If $N$ is
even and
$$
 N\ \ge\ C_r\left(n+(g+1)(e+\epsilon_-)+\epsilon_+
                          +(r-1)^g\right),                    \tag{1}
$$
then there is a simple bipartite graph $J$ of order **exactly** $N$
that is Hamiltonian, $r$-regular and $r$-vertex-connected, has girth
at least $g$, and satisfies
$$
                 M(J)\simeq \Sigma^D M(G)\vee Y .             \tag{2}
$$
There is no planarity or bipartiteness requirement on $G$.

In particular at every sufficiently large even order congruent to
$n$ modulo three, one can take $\epsilon=0$ and
$g\ge\log_{r-1}N-O_r(1)$. The shift $(N-n)/3$ then preserves the
difference of three times the matching size and the graph order.
For unrestricted even orders take $\epsilon\in\{0,1,2\}$ in the
correct residue class. The graph construction is deterministic
and polynomial in the output order for fixed $r$.

**Theorem B.** For each fixed $r\ge3$ there are positive constants
$c_r,K_r$ such that at every sufficiently large even $N$ there is
one such Hamiltonian, $r$-regular, $r$-connected bipartite graph
with girth at least $\log_{r-1}N-K_r$ having the following homotopy
wedge summand in its matching complex. Put
$t=\lfloor c_r N/\log N\rfloor$, with natural logarithm. Then the
summand is
$$
 \bigvee_{|d-N/3|\le t}
 \quad\bigvee_{\substack{[A]\ \mathrm{finite\ abelian}\\2\le |A|\le 2^t}}
 \quad\bigvee^{2^t} M(A,d).                                  \tag{3}
$$
The degrees are integers. Here $M(A,d)$ is a wedge of Moore spaces
$S^d\cup_a e^{d+1}$ for the cyclic factors of $A$. Each indicated
integral homology group has an element of order at least
$2^{2^t-1}$. With any fixed girth requirement the same assertions
hold with $t=\lfloor c_{r,g} N\rfloor$.

The graph argument works independently of the torsion examples.
We first prove a completion theorem for a balanced bipartite graph
$H$. The paths used to regularize it also supply the retraction.
A Hamiltonian cycle will use some of the edges at these paths,
while the remaining edges will enforce degree and connectivity.

## 1. Adding matchings without short cycles

All graphs in this step have maximum degree at most $r$ and girth
at least $g$. Set
$$
 B=1+r\sum_{i=0}^{g-3}(r-1)^i.
$$
This bounds every ball of radius $g-2$.

**Matching lemma.** Let $A,B'$ be disjoint sets of $s>3B$ vertices
each, all having one degree available. One can add a perfect
matching between the sets while preserving simplicity, the degree
bound and the girth bound.

Greedily join free vertices at distance at least $g-1$, allowing
infinite distance. If no further pair is available, take unmatched
$a\in A,b\in B'$. At most $B$ vertices are free on each side, by
the ball bound. Among more than $2B$ added edges there is one
$cd$, $c\in A,d\in B'$, with both ends outside both balls at
$a,b$. Remove $cd$ and add $ad,cb$. A cycle using only one new
edge has length at least $g$. A cycle using both contains either
an old detour from $c$ to $d$ of length at least $g-1$, or old
paths from $a$ to $c$ and $b$ to $d$, both of length at least
$g-1$. Each step increases the matching size. $\square$

We will also switch two distinguished edges $ab,cd$ from different
cycles of a spanning 2-factor when both ends of the latter are
outside the two balls at the former. Deleting the two and adding
$ad,cb$ preserves the girth by the same proof and merges their
cycles. Distances are tested in the **whole** current graph.

## 2. Two regular cores

For $2\le k\le r-1$ and
$$
                  h\ge 2^{k-2}(3B+2)
$$
there is a simple $k$-regular, $k$-connected bipartite graph of
girth at least $g$ with $h$ vertices in each part. Use $C_{2h}$
for $k=2$. Inductively take two $(k-1)$-regular cores with part
sizes $\lfloor h/2\rfloor,\lceil h/2\rceil$. The size conditions
hold at each step. If the sizes differ, connect two vertices of
opposite colours in the larger core at distance at least $g-1$.
They exist since the other colour class has more than $B$ vertices.
Call these vertices exceptional. Match all other vertices across
the two cores, between opposite colours in each direction, using
the matching lemma twice. This gives the degree and girth claims.

Delete at most $k-1$ vertices. If both cores lose at most $k-2$,
each stays connected and a cross edge survives. Otherwise all
deletions are in one core. Every surviving nonexceptional vertex
there is joined to the intact core. A surviving exceptional vertex
has $k-1$ old neighbours, all nonexceptional. If all were deleted
then the other exceptional vertex survives and retains all its old
neighbours, as the two neighbour sets have opposite colours.
The extra internal edge therefore also connects this vertex to
the intact core. This proves the induction.

## 3. Completion data and connectivity

Let $H$ be a simple balanced bipartite graph on $m$ vertices, with
girth at least $g$ and maximum degree at most $r$. Write
$$
 h=rm/2-|E(H)|.
$$
It is the number of missing incidences on **each** colour class.
Assume the following conditions.

1. Every nonempty connected vertex set $A$ of $H$ satisfies
   $$
     |N_H(A)\setminus A|+\sum_{x\in A}(r-\deg_H x)\ge r.       \tag{4}
   $$
2. There is a spanning disjoint union of $s$ paths in $H$, with
   isolated vertices allowed as paths. Every endpoint has an
   available incidence, two in the case of an isolated path. We
   require $3B<s\le 2h/3$.
3. $h>9B$ and $h\ge 2^{r-3}(3B+2)$.

Use $h$ new three-vertex paths of each colour pattern. Name their
vertices $u,v,w$ and $u',v',w'$ in path order, with sets
$U,V,W,U',V',W'$ of size $h$. The colour classes of the new vertices
are $U,W,V'$ and $U',W',V$. Attach each missing incidence on the
first colour of $H$ to a different vertex of $V$, and each on the
other colour to a different vertex of $V'$. These are all the
attachments to $H$.

Place the two $(r-1)$-regular cores of §2 on $U,W'$ and on $W,U'$.
The four families of path edges are bijections between the
corresponding sets. Finally use $r-3$ disjoint perfect matchings
between $V,V'$, where disjoint here means edge-disjoint. Whenever
the choices give a simple graph, its order is $m+6h$ and its
degree is $r$ everywhere. In the next section we specify the
choices. The connectivity proof is independent of them.

Delete at most $r-1$ vertices. All surviving core vertices belong
to a single component $K$. If each core loses at most $r-2$
vertices, both remain connected, and a complete three-vertex path
joins them since the $2h$ paths are disjoint. Otherwise every
deletion is in one core and every survivor there has a path to
the other core.

Call a surviving middle vertex good if it has a surviving path
endpoint. It is in $K$. For a component $A$ of what remains of
$H$, let $z$ be the number deleted in $H$. By (4) at least $r-z$
distinct middles were attached to $A$. There are at most $r-1-z$
deletions outside $H$ and each spoils at most one of their paths.
Thus every such component meets a good middle. All survivors of
$H$ are in $K$.

For any surviving middle that lost both endpoints, two deletions
are spent. If none of its $r-3$ opposite middle neighbours is good,
each costs at least one more deletion on its own path. The whole
budget is then spent outside $H$, so the attachment to $H$ survives.
This includes $r=3$. Hence all survivors belong to $K$.

## 4. A Hamilton cycle at no extra cost

Choose a spanning path system as in §3. For each path endpoint
select one attachment, and for a singleton select two different
ones. On every path the number of endpoints of the first colour
minus the number of the other colour equals twice the imbalance
of its vertex counts, also for a singleton. Consequently $s$
middles of each kind are selected, since $H$ is balanced. The
paths together with their selected attachments form $s$ paths
with endpoints at selected middles. All other attachments are
present in the graph but will be unused by the cycle.

Take a perfect matching in the second core $W,U'$. In the first
core $U,W'$ take two edge-disjoint perfect matchings $P,P'$.
They exist by Hall applied successively to regular bipartite
graphs of degree at least two. Use all of $P$ and choose $s$
edges of $P'$ so that the union is acyclic. Indeed $P\cup P'$
has cycles of length at least six, so omitting one $P'$ edge on
each cycle leaves at least $2h/3$ choices available. The result
is $h-s$ paths, each with ends in $U,W'$ and with $s$ internal
vertices of each colour in total.

Use the matching lemma to join the $h-s$ endpoints in $U$ to
the unselected members of $V$ and likewise the endpoints in $W'$
to the unselected members of $V'$. The size is at least $h/3>3B$.
Together with the paths through $H$ these now give **$h$ paths**
covering $H$, all middles and the first core. Each middle is an
endpoint of exactly one of these paths.

Join $V$ to $W$ and $V'$ to $U'$ by two further perfect matchings
using the lemma. The selected path system, these two matchings and
the perfect matching in the second core form a spanning 2-factor.
Every cycle contains a second-core matching edge, and the same
positive number of $VW$ edges as second-core matching edges.
If several cycles remain, take one containing at most $h/2$ of
the $VW$ edges. Given one such edge, more than $2B$ of the same
type lie on other cycles. A switch as in §1 therefore merges two
cycles. Continue to obtain a Hamilton cycle.

It remains to join the $s$ internal $U$ vertices of the first
core paths to the selected $V$ vertices and likewise the internal
$W'$ vertices to the selected $V'$ vertices. These two matchings
are large enough by hypothesis. Finish with the $r-3$ matchings
between opposite middles. None is used in the Hamilton cycle.
Apply the matching lemma at each step, starting with the graph
containing $H$, its attachments and both cores. Before adding
the path edges this graph has the required girth since the
middles are leaves. All switches respect the colour classes and
the path-edge types. This finishes the construction.

## 5. The actual wedge

Let $F$ be the $2h$ edges between $U,V$ and between $U',V'$.
It is a matching. The unmatched vertices outside $H$ are in
$W,W'$ and induce no edges, nor are they adjacent to $H$. Thus
the link of $F$ is $M(H)$. Put
$$
 Y=\{T\in M(J): F\not\subseteq T\}.
$$
The closed star of $F$ is $\Delta(F)*M(H)$, meeting $Y$ in
$\partial\Delta(F)*M(H)$. The inclusion of this intersection in
$Y$ is nullhomotopic. Indeed the join of the $2h$ two-point
matching complexes of our three-vertex paths is a cross-polytope
boundary. Removing the open facet $F$ gives a closed ball $D_0$
containing $\partial\Delta(F)$. The inclusion factors through the
contractible $D_0*M(H)\subseteq Y$. Since this is a gluing along
subcomplexes and the star is contractible, we obtain
$$
                  M(J)\simeq Y\vee\Sigma^{2h}M(H).             \tag{5}
$$
Additional edges need not preserve the matching complex of the
paths as an induced complex on graph vertices. It suffices that
these matchings and their joins with matchings in $H$ are present.

## 6. Choosing the order and shift

For disjoint unions the matching complex is the join of the
individual complexes. A disjoint $P_3$ or $P_4$ gives one
suspension. A disjoint $P_6$ gives two. A disjoint $C_{3a+2}$
gives $a+1$. These identities follow by the elementary deletion at
a neighbour of an endpoint in the independence complex of a path,
and by the contractible deletion of a cycle edge in the last case,
as in [the path proof, §8](planar-path-retracts.md#8-cycles-and-rectangular-grids).
Replacing one edge by a path of length $1+3j$ gives $j$ suspensions
by the [line-graph subdivision identity](box-links.md#padding-and-subdivision).

Start by replacing every edge of $G$ by a path of the least length
$L\ge\max(64,g)$ congruent to $4\bmod 6$. The result is bipartite
with all original vertices of the same colour, has girth at least
$g$ and has no adjacent degree-$r$ vertices. Balance its two colour
classes by adding disjoint copies of $P_3$ in the needed orientation.
Then add $\epsilon_+$ copies of $P_4$ or $\epsilon_-$ copies of the
even cycle $C_{3a+2}$ with the least $3a+2\ge\max(64,g)$ even.
Let $H_0$ be the graph at this point. The size cost is at most
a constant times $n+(g+1)(e+\epsilon_-)+\epsilon_+$.

For a balanced intermediate graph $H$ put
$$
 m=|V(H)|,\qquad h=rm/2-|E(H)|,\qquad N(H)=m+6h .
$$
If $M(H)\simeq\Sigma^b M(G)$ by the displayed operations, the
difference $m-n-3b$ is unchanged by the subdivisions and balancing.
Each $P_4$ adds one to it, each chosen cycle subtracts one.
Consequently $N(H_0)$ is even and congruent to $N$ modulo three.
Use two final types of additions.

| Balanced addition | $\Delta m$ | $\Delta h$ | $\Delta N(H)$ | $\Delta b$ |
|---|---:|---:|---:|---:|
| Two $P_3$ with opposite colourings | 6 | $3r-4$ | $6(3r-3)$ | 2 |
| One $P_6$ | 6 | $3r-5$ | $6(3r-4)$ | 2 |

The two order increments divided by six are consecutive. Every sufficiently
large multiple of six is thus available. Indeed modulo $3r-4$
choose between zero and $3r-5$ copies of the larger increment and
use the smaller for the rest. By choosing $C_r$ in (1) sufficiently
large we can take $N(H)=N$ with these additions. Now
$$
                  D=b+2h .                                   \tag{6}
$$

We verify the three hypotheses of §3. Every vertex of degree
$r$ has only neighbours of smaller degree. If $A$ contains such
a vertex its $r$ neighbours are counted either outside $A$ or
by at least one missing incidence inside $A$. Otherwise each of
the $a_0=|A|$ vertices has a missing incidence. This suffices
if $a_0+z\ge r$ where $z=|N_H(A)\setminus A|$. In the other
case the left side of (4) is at least
$$
 z+a_0(r-a_0+1-z)=r+(a_0-1)(r-a_0-z)\ge r.
$$

For the path system choose up to two incident initial segments
of length one at each original vertex, using exactly two if
possible. Each vertex and its chosen neighbours form one path.
On the remainder of each subdivided edge, at least $L-3$ interior
vertices remain. Partition each such interval and each additional
long cycle into paths of orders six through eleven. Use successive
sixes with the remainder added to the final six. Keep the added
$P_3,P_4,P_6$ as single paths. All nontrivial path endpoints have
degree at most two, and a singleton has degree zero. Thus the
needed missing incidences exist. Each path has at most eleven
vertices. We next allocate at least three missing
incidences per path for counting purposes, allowing transfers
between paths. The only possible shortfalls occur on paths
through original vertices. An original vertex
of degree zero or one gives at least three missing incidences
on its path. A vertex of degree at least two contributes at least
two from its two neighbours. If needed charge one further incidence
to an unused interior on an incident edge, as follows.

On every subdivided edge choose a distinct vertex near each end
in the remaining interval, for example the first and the last.
Each interior path of order at least six has at least six missing
incidences, of which at most two are used for these charges. Thus
at least three remain for every interior path. The added short paths
and the long cycles meet the bound directly. This is a count of
the **total** available incidences. It gives
$$
             \frac{2h}{11r}\le \frac m{11}\le s\le\frac{2h}3 .
$$
Since $|E(H)|\le(64/63)m$ and $r\ge3$, we have $h\ge m/3$ and
$h\ge N/9$. The edge bound follows by counting the $L-1$ interior
vertices on each path of $L$ edges and observing that all added
components have at most as many edges as vertices. It suffices
to have $h>20rB$ and $h\ge2^{r-3}(3B+2)$ for the other size
requirements. Both follow from (1) with a sufficiently large
$C_r$ since $B=O_r((r-1)^g)$.

The completion theorem and (5)–(6) prove Theorem A. Each
greedy step or switch uses only graph searches, the number of
operations is polynomial, and the regular perfect matchings can
be found by the ordinary augmenting-path algorithm. $\square$

## 7. One large group in many degrees

Use [the simultaneous brick wall, §§1–3](simultaneous.md)
with parameter $4t$. It gives a simple subcubic graph $G$ with
$n,e=O(t)$, and a simultaneous wedge of Moore spaces in the
interval $h_t,\ldots,h_t+4t$, $h_t=O(t)$, for all group orders
through $2^{4t}$ with $2^{4t}$ copies of each.

Take $g=\lfloor\log_{r-1} N\rfloor-K$ with $K$ a sufficiently large
constant depending only on $r$. Set
$$
 D=\lfloor N/3\rfloor-h_t-2t,\qquad \epsilon=N-n-3D.
$$
Thus $|\epsilon|=O(t+1)$ and
$n+(g+1)(e+\epsilon_-)+\epsilon_+=O_r((g+1)(t+1))$. For small
enough $c_r$ we have $D>0$ and (1). The whole wedge shifts by
$D$ so the interval now contains $|d-N/3|\le t$. This proves
(3) without using the separate planar Hamiltonian construction.
For fixed $g\ge6$ the same choices work with
$t=\lfloor c_{r,g}N\rfloor$. A smaller girth requirement may be
raised to six.

For each prime up to $2^t$ choose its largest power at most $2^t$.
Their direct sum is cyclic of order $\operatorname{lcm}(1,\ldots,2^t)$,
which is at least $2^{2^t-1}$ by [the factorial calculation](simultaneous.md#4-double-exponential-order-in-a-single-group).
This proves Theorem B. At fixed girth the double exponential order
in $N$ is sharp up to constants in the inner exponent by Hadamard
and the bound $2^{rN/2}$ on the number of faces. We do not know
whether the logarithmic loss is necessary for growing girth. $\square$

**Other spaces.** For every nonempty finite simplicial complex
$K$, first take a simple subcubic graph with a suspended copy of
$K$ as a wedge summand by the [pentagon theorem](universality.md).
Theorem A then places a suspension of $K$ as an actual wedge
summand of a graph satisfying all its graph conditions at every
sufficiently large even order. This allows, for example, the nonzero Steenrod square of a
suspended complex projective plane.

## 8. Executable construction

With Python 3.9+ and the standard library run `make check-high-girth`.
This runs the [constructor](../../experiments/scripts/high_girth.py)
and [structural tests](../../experiments/verification/check_high_girth.py).
The constructor checks the numerical inequalities where each is
used, so there is no need to estimate $C_r$ for a particular input.
It keeps the two perfect matchings in the core induction, starting
with the alternate edges of the initial cycles. At an induction
step use the disjoint unions of the two inherited matchings.

| Input | $r$ | Required $g$ | $N$ | $\epsilon$ | $D$ | $h$ |
|---|---:|---:|---:|---:|---:|---:|
| $K_4$ | 3 | 6 | 24,000 | 2 | 7,998 | 3,188 |
| $K_{3,3}$ and an isolated vertex | 3 | 7 | 54,000 | $-1$ | 17,998 | 7,179 |
| $K_5$ | 4 | 6 | 102,006 | 1 | 34,000 | 14,863 |
| $K_6$ | 5 | 6 | 330,000 | 0 | 109,998 | 49,986 |

The examples include both parities in the two-core recursion.
The verifier checks the cycle as an ordering of all vertices,
symmetric adjacency, degrees, bipartition, order equation, the
sufficient condition on saturated vertices and the disjoint paths
used in (5). In a bipartite graph a cycle shorter than $g$ has
even length at most $2\lfloor(g-1)/2\rfloor$. Breadth-first layers
from each vertex through this radius must have the tree sizes
$r(r-1)^{i-1}$, since a collision forces a short cycle and a
shortest such cycle forces a collision. This tests the girth bound.
Connectivity and the homotopy conclusion use the proof, not a
finite extrapolation. No large simplicial complex is enumerated.
