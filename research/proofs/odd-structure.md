# Odd matching number reduces to at most ten vertices

**[PROVED, internal review for the reduction, computer-assisted for the exponent]** This refines the [local presentation](odd-presentation.md). The resulting [certificate](odd-certificate.md) only needs paths, squares and a single smaller matching. The argument is integral and allows arbitrary abelian groups of labels. It uses no classification of torsion until the last, finite, step.

Let $G$ be a finite loopless graph, with parallel edges distinguished if present. Write $m=\nu(G)=2k+1$ and $H(G)=\widetilde H_k(M(G);\mathbb Z)$. Fix **any** maximum matching $F$. A group is an edge of $F$, and its two sites are its two graph vertices. A vertex not in a group is called external.

**Reduction theorem.** Suppose $G$ is connected after dropping isolated vertices, $k\ge1$. Apart from
$$
 (m, |V|)=(3,6),(3,7),(5,10),
$$
where vertices are counted after dropping isolates, there is a split injection
$$
 H(G)\longrightarrow
 \mathbb Z^{\mathcal A}\oplus
 \bigoplus_{e\notin F}\widetilde H_{k-1}(M(G-V(e));\mathbb Z).
 \tag{2}
$$
Here $\mathcal A$ consists of the covering anchors with at least one compatible attachment, defined below. Each individual coordinate map is onto. Thus nonvanishing is equivalent to at least one nonzero group in the target. The splitting need not be natural.

## 1. Ordered states and the maps

Collapse the union of closed stars of the members of $F$ in the matching complex. This subcomplex is contractible, since every nonempty intersection is the star of the corresponding face. The relative generators in the first possible size $k+1$ are matchings of non-$F$ edges meeting every group. We call these **states**, retaining the actual edges throughout, including all parallel copies. A label in an abelian group $L$ is an alternating function on ordered states satisfying the signed relations from cofaces of size $k+2$. These labels are exactly $\operatorname{Hom}(H(G),L)$, because there are no smaller relative generators.

Each state has ordinary pairs of groups with one transversal per pair and one exception. The exception is a single group with a single edge to an external vertex or a parallel copy of the group, or three groups with two disjoint edges on $AB,BC$. The leaves in this last case are $A,C$. As in the preceding note, adjoining a disjoint edge gives just four kinds of relation.

* A disjoint opposite edge within an ordinary pair replaces its representative in the same position, preserving the label. Call this a flip.
* At exactly one free leaf of the exception it replaces the incident exceptional edge in the same position, preserving the label. Call this a slide. For a single group use the same rule at its free site.
* At both free leaves it gives the three-term triangle relation.
* Without any replacement it forces the old label to vanish.

Indeed an old edge can be dropped precisely when the added edge meets all groups met uniquely by that old edge. In particular the three types of moves exchange disjoint actual graph edges. The ordinary component of an ordinary pair records the connected component of its transversal in the disjointness graph of all transversals on that pair. It is a singleton or the two opposite choices and all their parallel copies. A realization chooses one representative per component. All realizations are connected by flips.

For $e\notin F$ let $q_e$ delete the first entry of an ordered state starting with $e$, with the alternating convention, and be zero on states avoiding $e$. In $G'=G-V(e)$ use the matching $F'$ of groups avoided by $e$, of size at least $2k-1$. This matching need not be maximum. There are no relative generators below size $k$ downstairs, and the size-$k$ relative generators are exactly the images of states containing $e$. Boundaries of cofaces containing $e$ map to negatives of the corresponding boundaries downstairs, and every such boundary is obtained this way. Thus $q_e$ is the asserted surjection. Moreover **every label supported on states containing $e$ factors through $q_e$**, by restricting to lists starting with $e$ and checking those same boundaries.

An **anchor** $(A,P)$ consists of one group $A$ and an ordinary pairing of all other groups with a choice of one ordinary component per pair. Fix an order on the positions of $P$. Its units are the ordinary pairs, with all four of their sites, and each external vertex separately. A site of a unit is accessible if some representative leaves it free. An external vertex is always accessible. A singleton path component exposes the two sites outside its middle edge and a square exposes any prescribed one site.

A **conflict** for $P$ is an edge between accessible sites in distinct units. Absence of conflicts means precisely that $P$ is covering in $G-V(A)$ in the path and square sense. Indeed within one pair a disjoint alternative to a singleton would itself be an opposite edge, which is impossible. Within a square any compatible extra edge gives an ordinary flip. Thus for a covering anchor every edge avoiding $A$ and compatible with a realization is a flip.

An attachment $h\notin F$ meets $A$ and is disjoint from a chosen realization $P^*$ of $P$. It may be a parallel copy of $A$. The integral anchor label has value one on every list $(P^*,h)$, with alternating signs, and is zero elsewhere. For a covering anchor this is a valid label. In a coface through such a list, an edge avoiding $A$ gives a flip. An edge meeting $A$ gives another attachment in the same last position, with no other supported term since a supported state contains exactly one edge meeting $A$. The two supported terms cancel in both cases. If there is a compatible attachment this gives a surjection to $\mathbb Z$. These are the remaining coordinates of (2).

## 2. Normalization at all covering anchors

Fix an $L$-valued label. At $(A,P)$ consider placements of attachments **other than parallel copies of $A$**. A placement specifies one of the two sites of $A$, an attachment to an accessible site in a target unit, and a compatible representative in that unit if it is ordinary. Other representatives do not affect the value of $(P^*,h)$ by flips.

Join two placements whenever they use opposite sites of $A$ and distinct target units. They can then be realized with the same $P^*$, by independence of units. Their values agree by a slide. Conversely all slides at $A$ have this form. If two compatible attachments point to the same ordinary unit they must use the two free sites in its two different groups, producing a triangle relation instead. Two attachments to one external vertex cannot be compatible.

If $P$ has a conflict between units $D,E$, every placement with nonzero value must target $D$ or $E$. Otherwise choose representatives in $D,E$ exposing that conflict. The conflict edge could be adjoined with no replacement, forcing zero. Consequently for any nonzero slide between targets $D,E$ every conflict must join those two units. Also neither site of $A$ can have an accessible contact in a third unit, because such a placement would be adjacent to a nonzero placement at the opposite site.

For a covering anchor the placement graph has at most two components containing edges. If there are two, there are exactly two possible target units, each contacted by both sites of $A$. Indeed take an edge with targets $D,E$ in left-right order and one in another component. Absence of cross edges forces the latter targets to be $E,D$. Any third target joins the components. With just two targets each of the two edge-containing parts is complete bipartite.

At every covering anchor with at least one slide, subtract a multiple in $L$ of its integral anchor label to set the common value of one edge-containing component to zero. These normalizations can be performed simultaneously. A state on a slide at $A$ belongs to no other covering anchor. For a singleton exception the anchor group is unique. For a triple $A,B,C$ with arms $AB,BC$ the only other possibility is the leaf $C$. In its pairing the edge $AB$ is ordinary. The sliding edge from the free site of $A$ into a unit outside the triple is then an exposed conflict, so this other anchor is not covering. For a given leaf the remaining ordinary components are determined uniquely.

Henceforth the label is normalized. For a slide with nonzero label at $A$ with targets $D,E$ we have proved the following facts.

1. Every contact from either site of $A$ to an accessible site in a unit goes to $D$ or $E$.
2. Every conflict joins $D$ and $E$.
3. Either some conflict exists or both sites of $A$ have contacts to both $D,E$.

Only the first and third statements use normalization in the covering case.

## 3. Confinement of the moving exception

Start with a nonzero triple with arms
$$
 x=ab,\qquad y=b'c,\qquad z=c'a',
$$
where $a,a'$ are the sites of $A$, and likewise for $B,C$. Here $x,y$ are present. The third arm $z$ is formal if the corresponding edge is absent. Fix the ordinary components $R$ outside $A,B,C$. Consider all nonzero states with these same components and any two of the three indicated arms that exist, allowing arbitrary parallel copies. A contact in this paragraph means an actual edge from a site of the triple to an accessible vertex in an outside unit of $R$, including single external vertices.

Call $A$ active if some such state has $A$ as a leaf and its free site can slide to an outside unit $D$. The pair of targets at this anchor is the ordinary unit $BC$ represented by $y$, and $D$. By statements 1 and 2, **all contacts at the four sites**
$$
 Z_A=\{a,a',b,c'\}
$$
**go to $D$**. Indeed $b,c'$ are free in the representative $y$, so their contacts would be conflicts. If $y$ is flippable, the same holds at $b',c$ as well. Also either both $a,a'$ have contacts to $D$, or some accessible site of $BC$ has a contact to $D$, by statement 3. Apply the same assertions cyclically to the other two groups.

We claim that all active groups have the same outside target. Suppose instead that $A,B$ are active towards $D,E$ respectively, $D\ne E$. This choice of names loses no generality, by renaming the three groups and sites according to the common arm. Since $Z_B=\{b,b',a,c\}$, the common sites $a,b$ have no contacts. Thus the slides use $a'$ and $b'$ respectively. The corresponding nonzero states use $x,y$ and $x,z$, so all three indicated arms exist. Both anchors must have a conflict since neither has both of its own sites contacting its outside target.

At the first anchor $y$ cannot be flippable, as that would expose $b'$ which contacts $E$. Similarly $z$ cannot be flippable at the second. The conflict for the first anchor must therefore use $c'$ and go to $D$, and the second must use $c$ and go to $E$. In the nonzero state with $x,y$ the free site $c'$ can now slide, after compatible ordinary flips if needed. Hence $C$ is active with two different outside contacts at its own sites, a contradiction. This also covers the case when a formal third edge was missing, because two different active targets would force all three arms to exist.

Form a graph on nonzero states, forgetting order. Join two whenever they appear in a common coface relation. Restriction to any connected component and extension by zero is again a label. Within a component, ordinary flips keep all the ordinary components fixed. Triangle moves on the same triple keep the physical pairs of sites $x,y,z$ fixed, even when parallel copies are present.

If a triple slides at $A$ into an ordinary outside pair $D$, its new triple consists of $A$ and the two groups of $D$, with $BC$ now ordinary. The reverse slide is available and nonzero. The claim just proved then forces every subsequent slide before the next change of triple to target $BC$. Repeating proves confinement to the same five groups. The ordinary components outside them never change.

If a triple slides to an external vertex $v$ instead, the new exception is a singleton edge from $A$ to $v$. Its anchor has the reverse slide towards $BC$. By statement 1 any next slide must go to $BC$, since the same external vertex is occupied. A singleton cannot slide from one external vertex to another, since that would replace one member of the maximum matching by two disjoint edges. A parallel singleton has no free site. Thus any component with a slide is confined either to five groups or to three groups and one external vertex. A component without a slide stays on its original singleton or triple, with at most the external vertex of that singleton.

## 4. Splitting

Take one such nonzero component. If an actual edge occurs in every state of the component, its label factors through the corresponding $q_e$ as proved in §1. Otherwise **every graph vertex is free in at least one state of the component**. Indeed any two adjacent states exchange disjoint edges, so a vertex used in both retains its very same incident matching edge. Continuous occupancy along the component would give a common edge.

Consider an ordinary pair outside the confined set. It must be a square, since a singleton middle edge would occur throughout. Every one of its sites can be exposed by a flip independently of the confined part and of all other outside units. No edge can run between distinct outside units or from such a unit into the confined part. In the latter case choose a state leaving the specified site of the confined part free, then expose the other endpoint independently. An added edge across units cannot be an ordinary flip. It either kills the state or slides the exception outside its confined set. Both are impossible. The same argument applies to an external vertex outside the confined part, which is always unoccupied. A single group with a fixed parallel or external edge and no slide already has a common edge.

Thus every outside square forms a separate graph component, and other outside vertices are isolated. Connectedness after dropping isolates forces all groups and nonisolated vertices into the confined set. The only possibilities for $m\ge3$ are precisely among the three sizes excepted in (2).

Consequently outside these sizes every $L$-valued label is a sum of multiples of covering anchor labels and labels factored through $q_e$. Take $L=H(G)$ and the label corresponding to the identity map. This gives a left inverse to (2) over the integers. In particular this argument rules out extensions between successive torsion quotients.


## 5. The finite terminal cases

In the three exceptional **simple** sizes, the mere existence of a state, before any further tests, implies $H(G)\ne0$. Here is an elementary proof with a sign check.

At each group give its two sites opposite signs $+1,-1$. Work modulo three. In an ordered triple place the two exceptional arms first, writing them
$$
  x=A_\alpha B_\beta,\qquad y=B_{-\beta}C_\gamma.
$$
Use weight $\alpha\beta\gamma$. In the singleton case place the singleton edge first and use the sign of its site on the group. Multiply by the product of the two endpoint signs of each ordinary transversal. There is at most one ordinary pair. Extend by alternating signs. Interchanging the exceptional arms negates their weight, so this is well defined.

There is no killing edge. For ten vertices the free sites are the two free leaves and the two free sites of the sole ordinary pair. For six or seven vertices a triple has just the two free leaves and possibly one external vertex. A singleton in these simple sizes requires seven vertices and leaves one free site in the singleton and both free sites of its sole ordinary transversal. This list exhausts all cases. A flip reverses two signs. For a slide at $C$ with ordinary edge $D_\delta E_\epsilon$, replace $y$ by $z=C_{-\gamma}D_{-\delta}$. The ordered list $(x,z,D_\delta E_\epsilon)$ is an even reordering of $(z,D_\delta E_\epsilon,x)$, whose weight is
$$
 (-\gamma)(-\delta)\epsilon\alpha\beta.
$$
The same slide to an external vertex gives the order $(x,z)$, which is the negative of $(z,x)$ with weight $(-\gamma)\alpha\beta$. Slides at $A$ follow by interchanging the arms, as do the reverse slides. For a triangle completed by $z=C_{-\gamma}A_{-\alpha}$ the three cyclic orders $(x,y),(y,z),(z,x)$ all have the same weight, so their sum vanishes modulo three. Thus every state has a nonzero label if any state exists.

This sign argument detects nonvanishing. The separate integral facts needed to bound the exponent are the seven-vertex first homology computation in [the seven-point calculation](first-homotopy.md) or [the integral calculation](first-torsion.md), and the ten-vertex second homology computation in [the ten-vertex computation](second-ten.md). Each has only elementary three-torsion. The reduction to those computations did not assume that mod-three detection bounds the exponent.

## 6. The resulting decision rule and exponent

Delete isolated vertices and ignore loops. A parallel duplicate of an edge $e$ adds the suspension of $M(G-V(e))$ as a wedge summand, since its link already lies in the star of the original edge. Thus one can reduce to simple graphs. When $\nu(G)=2k+1\ge3$ the smaller matching number after removing both endpoints is $2k$ or $2k-1$.

Measure degrees by matching size, adding one to homological degree. For a nonempty graph the first possible size is $\lceil\nu/2\rceil$. At even matching number the first homology in this grading is free with a basis of covering path and square decompositions, relative to any maximum matching. For disconnected graphs the first possible sizes of edge-containing components add under joins. This follows from the reduced integral Künneth theorem, whose Tor terms have size one higher than the sum. In particular for odd total matching number, three or more odd components force vanishing at the degree in question. With precisely one odd component the group is the tensor product of the first groups of all components, with every even factor free.

For a connected simple graph of odd matching number use these tests.

* At matching number one check whether there is more than one edge.
* At one of the three exceptional sizes check for a state.
* Otherwise check for a covering anchor with an attachment, or for any $e\notin F$ with nonzero first possible homology of $G-V(e)$. These tests use (2).

This is a terminating criterion entirely in terms of path and square decompositions, local attachments and small matchings. It never requires solving a system of signed relations. A search for a positive certificate can stop at the first successful choice. The existence of a certificate is independent of the choices of maximum matchings.

Combining (2), the even result, the join and duplication rules, and the two finite integral checks by induction gives
$$
 \widetilde H_k(M(G);\mathbb Z)
 \cong \mathbb Z^b\oplus(\mathbb Z/3)^t
 \qquad (\nu(G)=2k+1).
$$
Indeed a subgroup of such a group also has torsion annihilated by three. Even without the two finite integral checks, nonvanishing over $\mathbb Z$ is detected by labels over $\mathbb F_3$, by the terminal sign rule, the individual surjections and induction. For $k\ge2$ Hurewicz now gives the corresponding criterion for equality in the connectivity bound, with the fundamental group result of [the small homotopy classification](first-homotopy.md) supplying the case $k=1$. Modulo two alone the criterion fails even on $K_{5,5}$, as in [the examples](odd-presentation.md#5-examples).
