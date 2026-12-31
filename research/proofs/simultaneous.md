# A single strip with simultaneous Moore summands

**[PROVED, internal review]** All logarithms are base two. Write $M(A,d)$ for a wedge of degree-$d$ Moore spaces representing the nontrivial finite abelian group $A$. The only realization input is [Theorem 1 on logarithmic size](logarithmic-torsion.md), including its bounded-width square-grid drawing.

**Theorem.** There are fixed integers $a>0,b$ and a family of simple connected planar bipartite subcubic graphs $J_t$ on $O(t)$ vertices, of uniformly bounded pathwidth, such that for every sufficiently large integer $t$ the matching complex $M(J_t)$ has the following *single* homotopy wedge summand.
$$
 \bigvee_{j=0}^{t}\quad
 \bigvee_{\substack{[A]\ \text{finite abelian}\\2\le|A|\le2^t}}\quad
 \bigvee^{2^t} M(A,at+b+j).                                      \tag{1}
$$
The middle wedge is over isomorphism classes. Consequently every sufficiently large degree $d$ admits a graph on $O(d)$ vertices with all groups of order at most $2^{c d}$ simultaneously in that degree, for an absolute $c>0$. In fact $J_t$ is obtained from a fixed-width brick wall by making an identical replacement at every edge.

## 1. The edge replacement

A graph edge $uv$ is replaced by the path $u,a,b,c,v$, the additional path $b,d,e,c$, and the edge $ef$, with all six new vertices private. The middle four vertices $b,c,e,d$ form a square. For a graph $H$ and a set $B$ of its edges let $\Psi_B(H)$ apply this operation on $B$. Then
$$
 M(\Psi_B(H))\simeq
 \bigvee_{T\subseteq B}\Sigma^{2|B|} M((H-B)\cup T).             \tag{2}
$$
All original vertices are retained. Here and below $M$ of an edgeless graph is the augmented complex $\{\varnothing\}$, with its first suspension a two-point space.

For a leaf edge $f'$ of a graph, collapse its contractible closed star in the matching complex. Every competing edge $g$ at its nonleaf endpoint contributes the suspension of its link. Indeed no two competitors coexist, so the cones meet one another only inside the collapsed star, and each cone meets that star along its entire base. This is a homotopy wedge decomposition. In particular a hanging path of length three suspends the original matching complex once.

Apply the rule at $ef$. The competitor $ed$ leaves the length-four path from $u$ to $v$ and an isolated vertex. By [three-vertex subdivision](box-links.md#padding-and-subdivision) its matching complex is the suspension for the graph retaining $uv$. The competitor $ec$ leaves $u,a,b,d$ as a hanging path of length three and $f$ isolated. This suspends the matching complex for the graph deleting $uv$. Each choice receives a further suspension from the leaf rule. Applying this identity at successive edges proves (2), since suspension distributes over finite wedges. The identity is valid with arbitrary other edges present.

Planarity and connectedness are preserved and the new maximum degree is at most $\max(3,\Delta(H))$. For $B=E(H)$ the graph is bipartite, since the original vertices may all have one colour and the replacement extends it. A decomposition of bounded pathwidth remains bounded by adjoining one constant-size bag extension per replaced edge at a bag containing its ends.

## 2. A common brick wall

Let $2\le|A|\le2^t$. By the logarithmic realization theorem there is a planar subcubic graph $G_A$ with $M(A,d_A)$ as a summand of $M(G_A)$, $d_A=O(t)$, and a subdivision drawn as a subgraph of a square grid of constant width and length $O(t)$. We may use one common such rectangle for the family for each $t$. We now choose a drawing in the brick wall in which **every edge of $G_A$ has length $1\bmod3$**.

Scale the grid by six. On any original edge without a horizontal step, divert two middle steps of one of its vertical segments one unit to the side and back. In the brick wall take all horizontal unit edges and the upwards edge at $(x,y)$ exactly for $x+y$ even. Replace a grid point $(i,j)$ by the adjacent pair $P=(20i,20j)$ and $Q=(20i+1,20j)$. Assign left and up to $P$, right and down to $Q$. Horizontal coarse steps run straight between the assigned ends. A vertical coarse step goes from the lower $P$ to the upper $Q$ using twenty upwards steps, with a horizontal step alternately right and left between consecutive upwards steps. At each station take the minimal subtree of $PQ$ joining the assigned ends in use. Since a station has degree at most three this is still a subdivision. The corridors have disjoint interiors by their spacing.

On one horizontal coarse step of each original edge, independently replace zero, one or two horizontal segments of length two by the complementary four edges of the hexagon above. Take their starting abscissas four and ten units to the right of the left station's $P$. This adds $0,2,4$ respectively and thus achieves any required residue. No induced condition is needed, since (2) selects arbitrary edge subsets.

The resulting graph is a subgraph of a fixed-width brick rectangle of height $O(t)$. Its matching complex has a summand $M(A,h_A)$ with $h_A=d_A+\sum_e(\ell_e-1)/3$, where $\ell_e$ is the length used for edge $e$. Since the rectangle has $O(t)$ sites and the subdivision has disjoint edge interiors, we may fix an integer $K$ independent of $A,t$ such that $h_A\le Kt$.

## 3. Distinct branches with aligned degrees

Use a single brick rectangle $H_t$ of even constant width $W\ge4$ and height $Ct$ for a sufficiently large fixed integer $C$. Put the drawings above in its first band. In further rows reserve $(K+1)t$ disjoint horizontal copies of $P_3$ and $3t$ disjoint horizontal copies of $P_4$. We choose only specified edges of the rectangle. Every unused site can be left isolated.

There are at most $2^{2t}$ groups in (1). For order $m=\prod p^{a_p}$ the number is at most $\prod 2^{a_p}\le m$, since the choices for each prime are partitions of $a_p$, bounded by the number of compositions. Summing up to $2^t$ suffices. Give each group a distinct $2t$-bit word. Append an arbitrary further $t$ bits. In the $3t$ copies of $P_4$ choose the left or the right three-vertex subpath according to these bits. This contributes exactly $3t$ suspensions and distinguishes all groups and all $2^t$ repetitions.

For the summand with index $j$, use also the first $Kt-h_A+j$ of the reserved $P_3$ paths. This lies between zero and $(K+1)t$ and distinguishes the different $j$ for any fixed group and word. The resulting subgraphs yield genuinely distinct subsets $T\subseteq E(H_t)$. Their matching complexes contain the indicated summands in degree $(K+3)t+j$. Put $J_t=\Psi_{E(H_t)}(H_t)$. By (2) the summands all occur together, with the common additional shift $2|E(H_t)|$. Since
$$
 |E(H_t)|=(W-1)Ct+(W/2)(Ct-1),
$$
the resulting initial degree is $at+b$ as asserted. The intervals of length $t$ starting at $at+b$ overlap for large $t$ and cover all sufficiently large integers. The order and pathwidth claims follow from the strip construction.

## 4. Double-exponential order in a single group

Let $L_m=\operatorname{lcm}(1,\ldots,m)$ and $m=2^t$. In each degree $d=at+b+j$ select, for every prime $p\le m$, the largest power $p^a\le m$. For $d\ge2$ the wedge of the corresponding Moore spaces is homotopy equivalent to $M(\mathbb Z/L_m,d)$. Indeed its only nonzero reduced homology group is cyclic of order $L_m$ by coprimality. Hurewicz represents a generator by a sphere and shows that its multiple by $L_m$ is null. Extending across the degree-$L_m$ cell gives a homology equivalence of simply connected spaces. Thus one obtains $2^t$ copies of this single large-order Moore summand in each indicated degree.

One has $L_m\ge2^{m-1}$. Every $m\binom{m-1}{k}$ divides $L_m$, since in Legendre's formula for $m!/(k!(m-1-k)!)$ every prime-power floor difference is at most one. The average of these $m$ integers is $2^{m-1}$. In particular a *single* integral homology group contains an element of order $2^{2^{\Omega(t)}}$. This order of growth is optimal even for the order of the entire torsion subgroup on bounded-degree graphs with $O(t)$ vertices. There are $O(t)$ edges and at most $2^{O(t)}$ matching faces. Hadamard's bound on a maximal nonzero boundary minor then gives the upper bound $2^{2^{O(t)}}$.


## 5. Hamiltonian cubic planar graphs at every large even order

**Theorem.** There exist absolute constants $\delta>0$ and $w$ with
the following property. For every sufficiently large even integer
$N$ there is **one** simple planar cubic bipartite graph $J$ with
exactly $N$ vertices, pathwidth at most $w$, a Hamilton cycle and
vertex connectivity three. Every 3-edge cut isolates a vertex.
Simultaneously over all integers $d$ with $|d-N/3|\le\delta N$
its matching complex has a homotopy wedge summand

$$
 \bigvee_{|d-N/3|\le\delta N}\quad
 \bigvee_{\substack{[A]\ \text{finite abelian}\\2\le|A|\le 2^{\delta N}}}
 \quad\bigvee^{\lfloor 2^{\delta N}\rfloor} M(A,d).
 \tag{3}
$$

In each of these degrees its integral homology has an element of
order at least $2^{2^{\lfloor\delta N\rfloor}-1}$. A Moore space for the cyclic group of order
$L_{2^{\lfloor\delta N\rfloor}}$ can be split off as in Section 4. These two descriptions can use separate
copies if $\delta$ is decreased.

**Proof.** In (1) let $n_t=|V(J_t)|=O(t)$, $h_t=at+b$. The embedded
wall with the edge replacements admits a square-grid subdivision
drawing of constant width and length $O(t)$. Indeed the local
replacement can be drawn with its two ends on the external face
inside the old edge corridor. A finite list of vertex and corridor
drawings with aligned ports suffices. The common refinement argument
in [the size proof](logarithmic-torsion.md#3-planarizing-at-linear-cost)
then applies.

Take $t=\lfloor\lambda N\rfloor$ for a sufficiently small constant
$\lambda>0$. Set

$$
 D=\lfloor N/3\rfloor-h_t-\lfloor t/2\rfloor,\qquad
 \epsilon=N-n_t-3D .
$$

Here $|\epsilon|=O(t+1)$ with an absolute implied constant, while
$D=N/3-O(t+1)$. Hence for small enough fixed $\lambda$ the
[Hamiltonian construction](hamiltonian.md) applies with both of
its multiplicity parameters zero, for all large even $N$. The
output has order exactly $N$ and contains $\Sigma^D M(J_t)$
as a wedge summand. The interval in (1) now begins at
$\lfloor N/3\rfloor-\lfloor t/2\rfloor$ and has length $t$.
Take $\delta=\lambda/4$ and use (1) and Section 4. The fixed strip
width gives a fixed pathwidth bound in the final graph. $\square$

**Consequences.** In this class even the largest possible order
of a *single torsion element* in a single degree near $N/3$ has
double exponential growth in $N$. The same holds for the largest
possible order of the whole torsion subgroup and for its exponent,
by the last paragraph of Section 4. The least positive simultaneous
annihilator for this class in degree $i$ has
$\log\log b_i=\Theta(i)$ by taking an even $N$ nearest $3i$ and
using the [general planar upper bound](annihilator-upper.md).

For any nonempty finite simplicial complex $K$ the
[planar transfer](universality.md) followed by the same Hamiltonian
construction yields a suspended copy of $K$ as a homotopy wedge
summand at all sufficiently large even orders. In this statement
the required constant width can depend on $K$. This latter
universality does not follow just from having all the Moore spaces.
