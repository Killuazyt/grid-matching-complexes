# Exact suspensions in cyclically 4-edge-connected Hamiltonian Barnette graphs

**[PROVED, internal review]** A Barnette graph here means a finite simple 3-connected cubic bipartite planar graph. We also require every 3-edge cut to isolate a vertex. For a cubic graph with no smaller cuts this is equivalent to cyclic 4-edge-connectivity. In particular these graphs are dual to 4-connected Eulerian plane triangulations.

**Theorem.** Let $G$ be any finite simple planar graph with $n$ vertices and at least one edge. For any $b,c\ge0$ and $\epsilon\in\mathbb Z$, and every sufficiently large integer $D$ such that
$$
 N=n+3D+\epsilon\quad\text{is even},
$$
there exists a Hamiltonian Barnette graph $J$ as above on exactly $N$ vertices with an actual wedge summand
$$
 \bigvee_{j=0}^{b}\ \bigvee^{2^c\binom bj}
 \Sigma^{D-j}M(G)\quad\text{in }M(J). \tag{1}
$$
Here $M$ is the ordinary matching complex. One can, for instance, use $\epsilon=0$ or $1$ according to parity. The allowed nonzero offsets can also grow linearly with $D$.

If the input has a bounded-width plane strip drawing of length $L$ as specified in Section 6, it is sufficient that
$$
 D\ge C(1+L+|\epsilon|+b+c).
$$
The output has bounded pathwidth in this case. The constant can depend on the fixed drawing templates or width bound.

The finite tables consist of paths in a 26-vertex graph and a local wall calculation. A [short Python script](../../experiments/verification/check_hamiltonian.py) accompanies both. The application to simultaneous realizations is in [the strip construction](simultaneous.md#5-hamiltonian-cubic-planar-graphs-at-every-large-even-order).

## 1. A replacement for an edge and its endpoints

Form $Q$ from the cycle $0,1,\ldots,25,0$ by adding the following matching of chords.
$$
\begin{split}
 &(0,7),(1,22),(2,17),(3,14),(4,13),(5,12),(6,11),\\
 &(8,25),(9,24),(10,15),(16,19),(18,21),(20,23).
\end{split}
$$
The graph is bipartite by parity. Label each chord by its smaller endpoint and join two labels if the endpoints alternate. The resulting interlacement graph has all the edges between $\{0,8,9\}$ and $\{1,\ldots,6\}$, all the edges from 10 to $\{3,4,5,6\}$, and the path $2,16,18,20,1$. It is bipartite and 2-connected. Draw the chord classes on opposite sides of the circle. Any cut of size at most three would consist of two cycle edges and at most one chord between the resulting arcs. On removing that chord if present, the interlacement graph remains connected. Hence the remaining chords all lie in one arc. The other arc is a singleton, as at most one endpoint there can lack a chord in the reduced list. Thus all the required cut properties hold for $Q$.

Remove adjacent vertices $0,25$ from $Q$ to obtain the piece $P$. The neighbours of 0 in $P$ form a port pair $1,7$, and those of 25 form the other pair $8,24$. A Hamilton path between any prescribed ports in different pairs is given by one of these rows.
$$
\begin{split}
 &1,2,3,4,13,14,\ldots,24,9,10,11,12,5,6,7,8,\\
 &1,2,\ldots,24,\\
 &7,6,5,4,3,14,13,12,11,10,15,16,17,2,1,22,21,18,19,20,23,24,9,8,\\
 &7,8,9,10,15,14,13,12,11,6,5,4,3,2,1,22,21,18,17,16,19,20,23,24.
\end{split}
$$
To cover the piece by two paths, each between partners of a single pair, use the successive integers from 1 to 7 and from 8 to 24.

Partition $P$ into the following ordered paths $(u,v,w)$ and mark the first edge of each.
$$
\begin{array}{rrrr}
 (8,7,6)&(5,4,3)&(14,13,12)&(11,10,15)\\
 (23,24,9)&(1,2,17)&(16,19,20)&(18,21,22)
\end{array}
$$
The marked edges cover all four ports. The eight remaining vertices form an independent set.

### Splicing

In a graph $H$ satisfying the stated graph conditions, remove two adjacent vertices and replace them by $P$. Join each of the two port pairs bijectively to the two residual incidences of a different deleted vertex. The two incidences from each endpoint are consecutive on the boundary of a small regular neighbourhood of the deleted edge. The same holds in $Q$, so one may match the four incidences in planar order, using a reflection if necessary. The two ports in a pair have the same colour and opposite pairs have opposite colours. The splice therefore remains plane, simple, cubic and bipartite. If the chosen edge was on the Hamilton cycle use a single spanning path through the piece. Otherwise use the two disjoint paths in the piece to maintain the original connections.

To check cuts, consider the graph remaining after deleting the adjacent pair in either original graph. Each of its vertices is incident to at most one of the four ports by triangle-freeness. Any partition into two nonempty sides has at least two edges across it within this remainder. This is immediate for a singleton side. If neither side is a singleton, both sides had at least four outgoing edges in the original graph. At most four incidences in total went to the deleted vertices, giving the claim. Consequently a cut of size at most three in the splice cannot split both remainders. Replace the unsplit remainder by the pair of adjacent vertices it replaced. This exhibits an equally small cut in one original graph, where it must isolate a vertex on the split side. The splice therefore has the same cut property.

In a simple cubic graph, 3-edge-connectivity implies 3-vertex-connectivity. A separating vertex would have too few incidences to the components. A separating pair must be nonadjacent and leave precisely two components with three incidences to each. Adding one of the separating vertices to a component receiving at least two of its edges gives an edge cut of size at most two, a contradiction.

### Splitting the matching complex

For any matching $E$ of $m>0$ edges of $H$, perform the splice at every member, in any order, and set $U=H-V(E)$. The resulting graph $J$ has
$$
 |V(J)|=|V(H)|+22m,\qquad
 M(J)\simeq Y\vee\Sigma^{8m}M(U). \tag{2}
$$
Indeed take the matching $F$ of $8m$ marked edges. As the unmarked vertices in each piece are independent and no port is unmarked, its link is precisely $M(U)$. Let $Y$ be the subcomplex of faces missing at least one member of $F$. The closed star of $F$ meets $Y$ in $\partial\Delta(F)*M(U)$. For each of the $8m$ disjoint paths the edges $uv,vw$ are alternatives. Their join is a cross-polytope boundary in $M(J)$. Removing the open facet $F$ leaves a ball containing $\partial\Delta(F)$. The inclusion of the intersection in $Y$ therefore factors through the join of this ball with $M(U)$, a contractible subcomplex of $Y$. Attaching the contractible star gives (2).

## 2. A narrow Hamiltonian host for a brick wall

Choose $s\ge2$ and $R\ge2$. At levels $j=0,\ldots,R-1$ take horizontal cycles with positions $i$ modulo $6s$. Join $(i,j)$ to $(i,j+1)$ when $i+j$ is even. At the bottom the unsaturated positions are $6k+1,6k+3,6k+5$ for $0\le k<s$. Attach a new vertex to each triple. At the top take these same triples shifted by $R$ in the position coordinate. When $R$ is odd use them directly. When $R$ is even regroup them into
$$
 (6k+3+R,\ 6k+5+R,\ 6k+7+R).
$$
Again attach a new vertex to each triple. These are consecutive triples in the cyclic order of the unsaturated sites at each end. The graph is simple, cubic, planar and bipartite by the checkerboard colouring. It has order
$$
 L_R=6sR+2s.
$$
Consider a cut of size at most three. Each split horizontal cycle costs at least two edges, so at most one cycle splits. If no cycle splits, all cycles lie on the same side, since $3s>3$, and a cut of this size can only isolate a cap vertex. Otherwise exactly two horizontal edges are cut. The surviving arcs are monochromatic for the two sides of the cut. If the split cycle is internal, the adjacent layers must be on the same side. Indeed if they were on opposite sides, every consecutive pair on a common arc would have at least one vertical edge crossing the cut. The two arcs together supply at least $3s-1>1$ disjoint such pairs. With adjacent layers on the same side, the opposite arc costs its full length in vertical edges and so has only one vertex. All other layers are on the common side and no cap can be separated.

For an end cycle, the arc opposite the next layer has at most one site with a vertical edge into that layer. If that arc has two or more sites, it includes such a site and at least one cap site, with at most two cap sites in total. The cap triple of any included cap site therefore meets both sides, costing another edge. This exceeds the budget. A single site is possible, and the cap vertices must then be on the common side, since changing one would cost at least two edges. This proves the cut property.

For a Hamilton cycle, let $A_j$ be the cyclic list of $6k+1+j,6k+3+j$ as $k$ runs from $0$ to $s-1$. On level $j$ delete the horizontal edges $[a,a+1]$ for $a\in A_j$. Keep the outgoing vertical edges at the positions of $A_j+1=A_{j+1}$. The incoming positions at level $j$ are those of $A_j$. At the ends keep exactly the cap edges at these incoming or outgoing positions, two at each new vertex. This gives a spanning 2-factor. The remaining horizontal paths take index $\ell$ of $A_j$ to index $\ell-1$ of $A_j+1$, with indices modulo $2s$. Through the whole strip the shift is $-R$. The bottom cap pairs indices $2k,2k+1$. At the top the pairing is $2k,2k+1$ for odd $R$ and $2k+1,2k+2$ for even $R$. Pulling back to the bottom gives the complementary pairing in either case. Their union is a single cycle.

The interior contains any prescribed finite rectangle in the infinite brick wall, provided the width $6s$ and the height $R$ are large enough. Avoid the cyclic seam and the end rows.

## 3. A prescribed subdivision and its boundary

Every planar graph has a [planar subcubic replacement](box-links.md#vertex-splitting-removes-the-maximum-degree-restriction) suspending its matching complex once per split. For a vertex of degree at least four separate two consecutive incident edges from the rest and reattach the groups to opposite ends of a four-vertex path. This gives one suspension and adds three vertices. For a proof compare the subcomplex using at most one reattached edge to the join of the original matching complex with $M(P_4)$. The common part using none of them is $M(G-v)*M(P_4)$. For each single reattached edge $vu$ the comparison of cone bases is the join of $M(G-\{v,u\})$ with $M(P_4-\{p\})\hookrightarrow M(P_4)$, a homotopy equivalence for either end $p$. The stars for pairs of reattached edges have links coned by the middle edge and attach along contractible subcomplexes. This proves the claim and includes replacing an edge by a path of length four as a special case.

Draw the resulting graph as a subdivision in the square grid. This first drawing need only be a subgraph. For instance, use small disjoint vertex discs with distinct initial cardinal directions in the given cyclic order. Route the intervening portions in pairwise disjoint open polygonal corridors and approximate them on a sufficiently fine mesh. After scaling by six, arrange at least one horizontal unit step on every original edge. If necessary divert two consecutive steps in the middle of a vertical segment one unit sideways and back. The scaled drawing has room for these diversions.

In the brick wall, all horizontal unit edges are present and the upwards edge at $(x,y)$ exists for $x+y$ even. Represent a coarse grid point $(i,j)$ by the adjacent pair
$$
 A=(80i,80j),\qquad B=(80i+1,80j).
$$
Assign left and up to $A$, right and down to $B$. For a coarse horizontal edge use the horizontal path between the assigned endpoints, initially straight. For a vertical edge go from the lower $A$ to the upper $B$ by alternating an upwards step with a horizontal step, alternately right and left, ending just after the eightieth upwards step. At each used grid point take the minimal subtree of $AB$ containing the ends of the used paths. If necessary take $A$ alone for an isolated vertex.

In coordinates relative to the left station $A$ on every used horizontal coarse edge, modify the following four-step subpaths. For the interval $[12,16]$ take a step upwards at 12, travel along the row above and step down at 16. For $[65,69]$ take the reflected detour downwards. Optionally add zero, one or two more upward detours on $[28,32]$ and $[44,48]$. These are brick wall paths by parity.

These choices give an induced subdivision. Each vertical corridor uses just two columns. Between consecutive levels the only available vertical edge in these columns is precisely the one used. At a station level a vertical corridor meets only its assigned endpoint. Different parallel corridors are well separated, and perpendicular corridors can meet only at a shared station. At a station of degree at most three the local tree introduces no second branch point. Each detour replaces four consecutive edges by six. Its only possible vertical contacts with the original row are at the ends and halfway along, where the old vertex has been removed. Choose the number of optional detours on one horizontal step of each original edge to give that edge total length $1\bmod3$.

Denote the induced subgraph by $S$. Then
$$
 |V(S)|=n+3a_0,\qquad M(S)\simeq\Sigma^{a_0}M(G),
$$
where $a_0$ counts the vertex splits and the three-vertex subdivisions.

### Boundary matching lemma

There is a matching of the wall outside $S$ covering every vertex adjacent to $S$. It suffices to consider a margin of three empty rows and columns around $S$.

Let $B'$ be the outside neighbours of $S$. For one fixed checkerboard colour, place its vertices of $B'$ on the left of a bipartite graph, and all their neighbours outside $S$ on the right. Both sides have degrees at most two. A left vertex has degree two except in the two cases in this table, with coordinates relative to the station $A$.
$$
\begin{array}{c|c}
\text{arms present at the station}&\text{left degree one when of the chosen colour}\\ \hline
\text{right and up}&(2,1)\\
\text{left and down}&(-1,-1)
\end{array}
$$
These statements follow by inspecting the horizontal line, the vertical zigzag, one station, and one detour. In more detail, with
$$
 \mathcal N(x,y)=\{(x-1,y),(x+1,y),(x,y+(-1)^{x+y})\},
$$
the two tests are to list the points of $B'$ with $|\mathcal N(z)\cap S|>1$ and the points outside $S$ with $|\mathcal N(z)\cap B'|=3$. The former are the two displayed cases, each with exactly two neighbours in $S$. The latter list is empty. For direct reproduction use the following templates near a station, taking any at most three arms. For no arms use the origin by itself.
$$
\begin{array}{c|l}
 L & \{(x,0):x\le0\}\\
 R & \{(x,0):x\ge1\}\\
 U & \{(0,0)\}\cup(\{0,1\}\times\mathbb Z_{>0})\\
 D & \{(1,0)\}\cup(\{0,1\}\times\mathbb Z_{<0})
\end{array}
$$
The detour template is the horizontal line with the three sites $1,2,3$ removed and the five sites $(i,1)$ for $0\le i\le4$ inserted. Half-turns and translations preserving the wall give the other positions. Only radius two matters. The accompanying script performs the tests in windows extending at least eight units along the unchanged straight sections. All modified positions in different templates are separated by more than four units.

A deficient path component would have left vertices at both ends. But the path from the upper exceptional site proceeds horizontally through $(2,1),(3,1),\ldots,(11,1)$, terminating on the right. Indeed the even positions up to 10 are in $B'$ and the odd positions between them give their unique successive common neighbours. The point $(11,1)$ has no other neighbour in $B'$ because $(12,1)$ lies on the compulsory upward detour and $(11,2)$ is not in $B'$. The lower exception is the half-turn image, using the compulsory downward detour on its left. Thus each path or cycle admits a matching covering its left side. Do this for each of the two colours. The two matchings combine into one covering all of $B'$. In the union use alternating edges on each cycle and on each path. For an odd-length path choose both end edges. For an even-length path the endpoints have the same colour, so at most one is required, since their original matching edges had different designations. Common edges are kept. This proves the lemma.

Place $S$ with margin in an even-order finite band consisting of whole cylinder layers. The margin excludes the caps. Take the matching just proved and extend it to a maximal matching in that band outside $S$. Any unmatched vertices other than $S$ there are independent and have no neighbour in $S$. We will also leave all $2s$ cap vertices unmatched, with their adjacent layers completely matched horizontally. These independent vertices will not affect the matching complex. Use empty horizontally matched buffer layers between disjoint bands.

## 4. Adjusting the number and the dimensions of the summands

Unused layers can be matched horizontally. To include an additional component in the induced unmatched graph, leave a prescribed interval free in one row or in two consecutive rows and match each even-length remainder along its own horizontal cycle. Use at least one fully matched buffer row between different components. The following possibilities suffice. Take $6s\ge 18$ and keep all intervals away from the cyclic seam.

* A horizontal $P_4$ on four sites contributes one suspension.
* Two horizontal $P_3$ paths in a row with an even gap of at least two sites contribute two suspensions on six sites.
* Let $T_l$ consist of two rows of length $l$ with rungs at positions $0,2,4,\ldots$ in the interval. Align the parity of the first site with the lower row to realize these rungs. For $l=6,10$, each of the two rows has an even-length complement. We use
$$
 M(T_6)\simeq S^2\vee S^3\vee S^3,\qquad
 M(T_{10})\simeq S^6\vee Z
 \tag{3}
$$
for a space $Z$ of no further relevance.

Here is an elementary verification. For a leaf edge of a graph the closed star of that matching vertex is a cone. Every adjacent edge $e$ contributes its own star, and two such edges cannot occur together since they meet the common nonleaf endpoint. Each new star meets the leaf star along its link $M(G-V(e))$. Collapsing the leaf star thus gives a wedge of the suspensions of these links. In particular for a path of at least four vertices one obtains $M(P_l)\simeq\Sigma M(P_{l-3})$. We use the augmented convention $\Sigma\{\varnothing\}=S^0$.

For even $l\ge4$ apply this rule at the upper right leaf of $T_l$. Choosing the last rung leaves $T_{l-2}$ and isolated vertices. Choosing the upper horizontal competitor leaves a lower right leaf with only one competing edge. The second application removes that horizontal pair and gives $T_{l-3}$ up to isolated vertices. Therefore
$$
 M(T_l)\simeq\Sigma M(T_{l-2})\vee\Sigma^2 M(T_{l-3}).
$$
Here $T_1$ is an edge, $T_2=P_4$, $T_3=C_6$, and $M(C_6)\simeq S^1\vee S^1$ by contracting the two disjoint triangles from the alternating triples. Hence $M(T_4)\simeq S^1$ and the first statement in (3) follows.

For $T_7$ start with its perimeter $C_{14}$ and add the rung at 4, then the one at 2. Initially $M(C_{14})\simeq S^4$, by adding one edge to $P_{14}$ with link $M(P_{12})\simeq S^3$, since $M(P_{14})$ is contractible. At the first rung the link is $M(P_8)*M(P_4)$ and is contractible. At the second rung it is $M(P_4)*M(T_4)\simeq S^2$, with null inclusion into the previous $S^4$ up to homotopy. Thus $M(T_7)\simeq S^4\vee S^3$. The recurrence for $l=10$ proves (3).

Let $\epsilon_0$ be the number of isolated unmatched vertices from the cut-out band and the caps. For each unit by which $\epsilon$ exceeds $\epsilon_0$, add a $P_4$. For each unit by which it falls short, add a $T_{10}$ and select the $S^6$ summand. This works because the discrepancy between the number of sites and three times the suspension count is $+1$ for $P_4$ and $-1$ for that summand of $T_{10}$.

Use also $b+c$ copies of $T_6$. Take both top spheres in each of the last $c$ copies. For each of the first $b$ copies take one top sphere and the lower sphere. The top contribution is four suspensions on twelve sites in either case. As disjoint unions give joins, the resulting fixed unmatched graph $U_0$ on $u$ vertices satisfies
$$
 u=n+3a+\epsilon,\qquad
 M(U_0)\simeq
 \left(\bigvee_{j=0}^{b}\ \bigvee^{2^c\binom bj}
 \Sigma^{a-j}M(G)\right)\vee Z'
$$
for some $Z'$, with $a$ counting all highest chosen suspensions so far. We used the equivalence of a nonempty based join with the suspension of a smash and the distributivity of smash over wedges. Isolated graph vertices can be ignored throughout. In particular $u$ is even, since the fixed band has even order, the caps contribute $2s$ sites, and each auxiliary interval construction has even order.

## 5. Exact order

Choose $s\ge3$ sufficiently large for the width and coprime to 11. Let $R_0$ suffice for the preceding bands, buffers and $12s$ extra reserved bands, each able to accommodate a pair of $P_3$ paths. This layout works on every cylinder of $R\ge R_0$ layers. New layers are completely matched horizontally, and the $2s$ cap vertices remain isolated among the unmatched vertices.

Take $N=n+3D+\epsilon$ even and require
$$
 N\ge 12L_{R_0+10}-11u.
$$
Since $N\equiv u\pmod3$ and both are even, the congruence
$$
 12L_R-11u\equiv N\pmod {66}
$$
has exactly one solution class modulo 11, using $L_R=6sR+2s$ and $\gcd(72s,66)=6$. Among $R\ge R_0$ in that class take the first for which
$$
 p=\frac{12L_R-11u-N}{66}
$$
is nonnegative. At the initial eligible layer count it is nonpositive, and increasing $R$ by 11 increases it by $12s$. Thus $0\le p<12s$.

Leave the two $P_3$ paths on each of $p$ reserved bands, and match the remaining sites horizontally. This adds $6p$ sites and $2p$ suspensions to the residual graph. The matching to be spliced consists of
$$
 m=(L_R-u-6p)/2
$$
edges. By (2) the resulting graph has order $L_R+22m=12L_R-11u-66p=N$. Its highest chosen suspension is $a+2p+8m=D$, as follows from $u=n+3a+\epsilon$. This proves (1).

## 6. Width and scale

It is sufficient that the subcubic replacements of the inputs admit square-grid subdivisions of width at most a fixed $w$ and height at most $C_0(L+1)$, using at most $C_0(L+1)$ initial splits. In particular this holds for plane graphs assembled in a line from finitely many drawing templates with a bounded number of ordered attachment points on the upper and lower sides. Perform the splits within the templates, fix common boundary tracks and use a single sufficiently fine mesh for the finitely many pieces and joins. An abstract pathwidth bound by itself is not assumed to give this drawing.

The wall conversion has constant scale. Keep $s$ fixed. Then $\epsilon_0=O(L+1)$, all adjustment components take constant length apiece, and $R_0=O(1+L+|\epsilon|+b+c)$. This gives the threshold in the theorem. For pathwidth take bags for consecutive pairs of layers, including the relevant caps at the two ends. For every vertex in a bag that belongs to a spliced edge, put the entire constant-size piece in that bag. The bags of the two endpoints overlap, so the resulting bags for each new vertex form an interval. The width is $O(s)$.

In particular, for strip inputs of length $O(1+\log q)$ with a summand $M(q,d_0)$ where $d_0=O(1+\log q)$, the output has simultaneous Moore summands $M(q,d-j)$ for $0\le j\le b$ with the multiplicities in (1) as soon as $d=d_0+D\ge C'(1+\log q+|\epsilon|+b+c)$ and $n+3D+\epsilon$ is even. With a sufficiently large constant, $b,c$ and the allowed magnitude of $\epsilon$ can all be positive constant fractions of $d$.
