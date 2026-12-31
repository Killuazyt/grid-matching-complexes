# Suspended matching complexes as links in boxes

**[PROVED, internal review]** All boxes use only nearest-neighbour edges. These are statements about simplicial links in the full ordinary matching complex. They leave the torsion of the full complex undecided. The last section removes the degree constraints on the first two statements.

**Theorem.** Let $G$ be a finite simple graph. In each case below, for some integer $s\ge0$ and a matching $F$ of the indicated box $B$,
$$
 \operatorname{lk}_{M(B)}F\simeq \Sigma^s M(G).
$$

* If $G$ is planar and $\Delta(G)\le4$, take $B$ to be a rectangle.
* If $\Delta(G)\le4$, take $B=P_3\square P_m\square P_n$.
* In dimension $d\ge3$, if $\Delta(G)\le2d$, take $B$ to be a $d$-dimensional box.

One can take every sufficiently large choice of the variable side lengths, with $s$ fixed. In the second case the thickness can also be increased arbitrarily. The key construction realizes an induced subdivision of $G$, with arbitrarily prescribed individual edge-length residues modulo three. The complement of the subdivision has a matching leaving only isolated vertices in the induced graph on all uncovered vertices, apart from the desired subdivision.

## Routing

Ignore isolated vertices of $G$, which do not change its matching complex. For the first and third cases use a subdivision drawn by internally disjoint lattice paths meeting only at common endpoints. This is initially a subgraph of the lattice. No induced condition is needed at this stage.

For completeness, in dimension two take a polygonal plane drawing. In small disjoint discs about the vertices start the incident arcs on distinct cardinal rays, preserving their cyclic order. Connect the ends of the short initial segments to the original outgoing arcs inside the discs in the same order. In dimensions at least three one can similarly assign the $2d$ axial directions, then join the appropriate ends of the short initial segments by pairwise disjoint polygonal arcs avoiding all other segments and vertices. For example each connection can use a generic intermediate point. Forbidden intersections with the finitely many previous segments lie in a finite union of proper affine subspaces for that choice. In both constructions choose rational centres and short initial segments. Use narrow disjoint open corridors for the remaining arcs, then a sufficiently fine common square or cubical lattice meeting the prescribed rational points. A lattice walk in each corridor is obtained by following the small cells met by its arc along their edges. Erase loops and rescale to integer coordinates. At each end reserve a short part of the initial segment to ensure the prescribed departure direction. Multiplying all coordinates by three and filling each segment with unit steps supplies at least two private straight-through positions on every original edge.

## A disjoint array at every lattice point

Replace each lattice point in a bounding box by a disjoint $9^d$ array of grid vertices with local coordinates $0,\ldots,8$. Retain its centre and the corresponding four-step axial rays to face centres for precisely the directions used by the drawing. At an unused position keep the centre alone as an isolated vertex. Two adjacent arrays are connected among their retained vertices precisely when their facing rays occur, by a single unit edge between the facing ports.

The rest of each array is tiled by dominoes. Classify each coordinate as central, in $\{0,1,2,3\}$, or in $\{5,6,7,8\}$. Every class with at least two noncentral coordinates is a product of intervals of length four, up to fixed coordinates, and can be tiled in any free direction. Each unused ray is itself a four-vertex interval. This argument works even at degree $2d$.

At a private straight-through position, use a coordinate plane through the centre. In that plane replace the straight row $y=4$ by the path through
$$
 (0,4),\ (1,4),\ (1,3),\ (4,3),\ (4,4),\ (8,4)
$$
in the indicated order, filling the intervening segments. It is induced, has the same two ports and adds two edges. Its complement in the plane is tiled as follows. Pair $(2,4)$ with $(3,4)$. Tile rows $5,\ldots,8$ vertically. In rows $0,\ldots,3$, columns $1,\ldots,4$ have three rows left, tiled horizontally, and each other column has four vertices, tiled vertically. The off-plane classes remain tiled as before. On each original edge choose zero, one or two such detours on its private positions. The increments $0,2,4$ achieve all three residues modulo three.

Use residue one for every edge and denote its length by $1+3s_e$. By the three-vertex subdivision identity the resulting graph $G'$ has $M(G')\simeq\Sigma^{\sum_e s_e}M(G)$. Take $F$ to consist of all the chosen dominoes. The link is $M(B-V(F))$, and its graph consists of $G'$ together with isolated vertices. Hence it is precisely $M(G')$ as a simplicial complex.

## Thickness three

For maximum degree at most four in the absence of planarity a three-level construction suffices. Put vertices at $(4i+1,0)$ in the plane. Route the incidences at a vertex into distinct columns among $4i,\ldots,4i+3$. The first three columns are reached by a step left, no step, or a step right, followed by travel towards increasing $y$. For the fourth incidence go first to $(4i+1,-1)$, then $(4i+3,-1)$ and $(4i+3,0)$. Again continue towards increasing $y$. Give each original edge its own positive row and join the two columns there. The only intersections away from vertices are transverse crossings of a horizontal and a vertical section. Multiply coordinates by ten before filling lattice steps.

Use $9\times9$ arrays in levels $z=0,1,2$. Work at level zero near the original vertices, along the vertical planar sections and at the bends into the assigned positive rows. On each assigned horizontal section go up twice in its first two interior arrays and down twice in its last two. These arrays are away from crossings. At every crossing there is a straight-through path in each of levels zero and two, with no edge between them. For a single change of level use just the ray to the entering side in one level and the ray to the opposite side in the adjacent level, retaining both centres. The centres coincide in projection and give exactly one vertical edge. There are no other overlaps between the two rays. Every used array in each level is therefore one of the previously tiled arrays. Make the length-adjusting detours at private straight positions on the incidence columns.

For each unused level of an array leave one isolated point at local $(1,1)$ on even levels and $(7,7)$ on odd levels. A $3\times3$ corner with its centre missing is tiled by four dominoes, and its complement consists of two tileable rectangles. Neither position coincides in projection with a retained path point in an adjacent level, even for the displayed detour in any reflected or rotated orientation. These points are interior to their own arrays and do not meet each other across levels. This proves the thickness-three case.

## Padding and subdivision

In any of the three constructions one may first surround the drawing by unused arrays. For each additional exposed face layer of the eventual box, tile it by dominoes except possibly one corner. Such a tiling of any product of intervals follows by pairing complete parallel slices and continuing inside the last slice if necessary. The leftover vertices meet no point of $G'$ because of the unused border. Take an arbitrary maximal matching on the surplus vertices, including any extra formerly isolated vertices of unused arrays if required. Its remainder is independent. This proves the assertion for all sufficiently large boxes with fixed suspension count.

Here is the subdivision identity directly. This is the matching specialization of [Lozin's transformation for independence complexes](../../docs/universality.md#independence-complexes). In the line graph the substitution of a length-four path for an edge replaces one vertex by a path $a,b,c,d$ and divides its old neighbours between $a$ and $d$. To move a neighbour $x$ from $d$ to $a$, first add $xa$ and then erase $xd$. The first step preserves the homotopy type of the independence complex, since the link of the independent pair $\{x,a\}$ before adding the edge is coned by $c$. Indeed $b,d$ are both excluded. For the second step use the reverse comparison with cone point $b$ in the link of $\{x,d\}$. Deleting all faces containing a pair with contractible link is a homotopy equivalence by gluing its closed star along the join of the pair's boundary with its link. After moving every neighbour to $a$, deleting $c$ gives a cone with apex $d$, and the link of $c$ is the original independence complex. The resulting union gives exactly one suspension. $\square$


## Vertex splitting removes the maximum-degree restriction

Let $v$ be a vertex of a finite simple graph $G$, and partition its incident edges into two parts. Replace $v$ by a four-vertex path $a,b,c,d$ and reattach each edge in the first part to $a$ and each in the second to $d$. Denote the resulting graph by $G^*$. Then
$$
 M(G^*)\simeq \Sigma M(G). \tag{1}
$$

Call the reattached edges external. Let $Z$ consist of the faces of $M(G^*)$ that use at most one external edge. Renaming external edges after their originals gives an inclusion $Z\hookrightarrow M(G)*M(P_4)$. Both complexes contain the same subcomplex $M(G-v)*M(P_4)$. To build the left side from it, for each old edge $vu$ attach a cone whose base is
$$
 M(G-\{v,u\})*M(P_4-\{p\}),
$$
where $p$ is the assigned endpoint $a$ or $d$. To build the right side replace $M(P_4-\{p\})$ by $M(P_4)$. The inclusion of these factors is a homotopy equivalence. The target consists of one isolated point and one interval, and the source has the isolated point and a single endpoint of that interval. The maps on cone bases and cones are therefore homotopy equivalences. Successive CW gluing proves that $Z\hookrightarrow M(G)*M(P_4)$ is a homotopy equivalence.

A matching can use at most two external edges. For each compatible pair $T$ of them, attach the closed star $\Delta(T)*\operatorname{lk}(T)$ to $Z$. The attaching intersection with the part built so far is $\partial\Delta(T)*\operatorname{lk}(T)$, since different pairs cannot occur in the same matching. The link has the cone point $bc$, as both $a,d$ are occupied. Thus both the star and its attaching intersection are contractible. None of these attachments changes the homotopy type. Since $M(P_4)\simeq S^0$, this proves (1).

If $\deg(v)\ge4$, choose two incident edges for the first part and all others for the second. The new degrees are $3,2,2,\deg(v)-1$. In a plane drawing take two consecutive edges at $v$ to preserve planarity. After exactly
$$
 e(G)=\sum_{v\in V(G)}\max(0,\deg(v)-3)
$$
steps one obtains a subcubic graph $J$ with $M(J)\simeq\Sigma^{e(G)}M(G)$. Every step adds three vertices and shifts reduced homology up by one degree. Thus $3k-|V|$ for a homology class in degree $k-1$ is unchanged. The maximum matching size can increase by two, for instance if the two edges of $P_3$ are assigned to different ends. Ordinary replacement of a single edge by a path of length four follows from (1) by taking one part to consist only of that edge.

The rectangle conclusion therefore holds for all finite planar graphs. The thickness-three conclusion holds for all finite graphs. Neither implication requires the more general high-dimensional routing statement.


## One link with large torsion

Use the planar graph $J_t$ of the
[simultaneous theorem](simultaneous.md) in the rectangular construction.
Its square-grid subdivision drawing has constant width and length
$O(t)$. The array construction increases those dimensions by constant
factors. The subdivision uses $O(t)$ vertices and hence $O(t)$
suspensions. Thus **one face** in the matching complex of a rectangle
of fixed width and length $O(t)$ has a link with all the summands of
(1) of that theorem, with the same extra shift. In particular the
link has an element of order at least $2^{2^t-1}$ in one degree.
Taking the width fixed and then padding to all sufficiently large
lengths as above gives a double exponential lower bound in the
length. The boundary-minor bound in that proof gives the reverse
order of growth.

The [general transfer](universality.md) likewise realizes each
nonempty finite complex, after suspension, as a homotopy wedge
summand of a link in a rectangle, with the width now depending on
the complex. These observations say nothing about whether the
classes survive inclusion in a full grid. In fact the inclusion of
a link of a nonempty face into the original complex factors through
its contractible star.
