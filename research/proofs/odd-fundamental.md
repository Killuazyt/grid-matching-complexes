# The fundamental group step without enumeration

**[PROVED, internal review]** Let $G$ be a loopless multigraph with
matching number three. Then
$$
  \pi_1 M(G)=1\quad\Longleftrightarrow\quad H_1(M(G);\mathbb Z)=0.
$$
Consequently the [odd connectivity criterion](odd-certificate.md)
does not depend on the small graph enumerations, even for
nonbipartite graphs. This proof uses the support argument in
[the integral reduction](odd-structure.md#3-confinement-of-the-moving-exception),
before any exponent calculations.

**Proof.** The complex is connected by the star cluster bound.
Assume its first homology vanishes. If there is more than one graph
component with edges then at least one has matching number one.
The matching complex is the join of a nonempty discrete set with
a nonempty complex. Collapsing one cone gives a wedge of
suspensions. Its fundamental group is free, hence trivial by the
assumption. Discard isolated graph vertices.

Fix a maximum matching $F$ of three groups. Collapse the union of
their closed stars and label each oriented relative edge $(x,y)$
by the element it represents in the fundamental group of the
quotient. Every other edge has label one. Reversing an orientation
inverts the element and the cyclic product around each triangle
is one. Thus in any triangle there cannot be exactly one side
with nonidentity label. In a two-term relation one edge has
nonidentity label exactly when the other does. These are the only
consequences of the product relations we will use.

Call a state **active** if its edge has nonidentity label. Join
active states occurring together in a triangle. Suppose this graph
has a component $C$. We first show that no actual graph edge $e$
can occur in every state of $C$. Such an $e$ is outside $F$.
By the surjection $q_e$ of [§1](odd-structure.md#1-ordered-states-and-the-maps),
$M(G-V(e))$ is connected. It has a vertex in $F$ since $e$ meets
at most two groups. In that complex consider all $x$ for which
$(e,x)$ is in $C$. The set is nonempty. For any neighbour $y$ of
$x$, consider the triangle on $e,x,y$. Its side $(x,y)$ cannot
be active, since then it would belong to $C$ and lack $e$.
So $(e,y)$ is active and belongs to $C$. The set is closed under
neighbours, contradicting its failure to contain the vertex in
$F$. In particular every graph vertex is unused somewhere in $C$,
since moves exchange disjoint edges and cannot change the edge
at a continuously occupied vertex.

There is no covering anchor with an attachment, since it would
give a surjection of first homology onto $\mathbb Z$. The
confinement argument of [§§2–3](odd-structure.md#2-normalization-at-all-covering-anchors)
therefore applies directly with “nonzero” interpreted as “active”.
Here are the support details. At a slide between targets $D,E$
of some anchor a conflict must exist. Every conflict must join
$D$ and $E$, since any active placement targeting neither end of
a conflict could expose it by flips and give a one-term relation.
Neither site can contact an accessible vertex in a third unit,
as the placement at that site would slide from the opposite
active placement and itself be active. These are exactly the
three conditions used in the proof that a moving triple has at
most one outside target. They require no addition of labels.
In particular the proof using $Z_A,Z_B$ there applies unchanged.
Triangle moves leave the three physical pairs of sites fixed.
After a slide out to an external vertex the only possible reverse
or further slide returns to the same ordinary pair. A slide to
another external vertex would augment $F$. Thus across $C$ at
most one external vertex is ever used. A component consisting
only of singleton states has a common exceptional edge, already
excluded.

Every further external vertex is isolated. Indeed such a vertex
cannot have an external neighbour by maximality of $F$. If it
has a neighbour in a group, take a state of $C$ leaving this
neighbour free and adjoin the edge. The resulting triangle has
a second active side, which belongs to $C$ and uses the further
external vertex, a contradiction. Thus $G$ has six or seven
vertices. There is an active triple in $C$. This state survives
as a relative edge upon identifying parallel copies, since it
joins different groups. The [terminal sign rule](odd-structure.md#5-the-finite-terminal-cases)
on the simple graph gives a nonzero first homology class modulo
three, and that matching complex is a retract of $M(G)$. This
contradicts integral vanishing by universal coefficients.

Hence there are no active states. Since the edge loops of the
one-vertex quotient generate its fundamental group, this proves
the claim. The converse follows by abelianization. $\square$

There is no assertion that arbitrary homomorphisms into a
nonabelian group are sums of coordinate maps. Vanishing of first
homology excludes every covering anchor that could need a
normalization. This is what permits the argument on supports.
