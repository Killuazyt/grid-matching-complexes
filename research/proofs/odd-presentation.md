# The odd matching-number case by paths, squares and one exceptional piece

**[PROVED, internal review]** This note treats the last question of Haxell, Narins and Szabó, [§5 of arXiv:1401.0169v3](https://arxiv.org/pdf/1401.0169v3#page=24). The answer here uses ordinary path and square decompositions together with local relations on one exceptional piece. In particular the test can involve a system of three-term relations. A test over $\mathbb F_2$ alone does not suffice even for a simple bipartite graph. See also the [graph-only certificate](odd-certificate.md) and [split injection](odd-structure.md). The latter proves that $\mathbb F_3$ always suffices.

Let $G$ be a finite loopless multigraph, with repeated edges distinguished. Fix **any** maximum matching $F$ of size $2k+1$. The desired equality is
$$
             \operatorname{conn}M(G)=k-1 .
$$
We describe a finite graph criterion. It also presents $\widetilde H_k(M(G);\mathbb Z)$ and hence gives additional information when equality holds.

## 1. The objects to be labelled

Call the edges of $F$ groups. To keep the labels unambiguous use a fixed order on the groups. A transversal for a pair of groups joins one endpoint from each group. The components of the **disjointness graph** on these transversals have two forms.

* An isolated transversal is a single choice. It is the middle edge of a $P_4$ with the two groups as outer edges.
* If a transversal and its disjoint opposite both exist, they and all their parallel copies form one component. This is a $C_4$ with the two groups as opposite edges. There are two possible directions of the other pair of opposite edges on a fixed set of four vertices, so record the component, not just its vertex set in $G$.

For an even set of groups, an ordinary decomposition pairs them and chooses one such component per pair. It is **covering** in a specified residual graph when every residual edge meets an interior vertex of a chosen path or has both ends on the same chosen square. This is precisely the full-line-graph [criterion](line-graph-equality.md). A realization selects one transversal from each chosen component. Any two realizations are joined by successive replacements by disjoint opposite edges within single pairs.

A state consists of one exceptional piece and an ordinary decomposition on all other groups. There are exactly two types of exceptional piece.

* **One group $i$.** Choose a graph edge $x\notin F$ meeting this group and no other group. This includes a parallel copy of the group itself. The exceptional matching is $x$.
* **Three groups $i,j,l$.** Choose two disjoint transversals $x,y$ on $ij,jl$ respectively. After contracting the groups this is a path of length two. Its two ends $i,l$ are distinguished from its centre $j$. The exceptional matching is $x,y$.

To test the ordinary part, delete the graph vertices of the exceptional groups and any other vertices used by the exceptional matching. Require the ordinary decomposition to be covering in the remaining graph. A state failing this requirement is assigned zero. In particular one may generate states only from covering ordinary decompositions of these smaller graphs.

In a realization of a state, put the chosen transversals and the exceptional matching together. This gives a matching of size $k+1$. Its value changes by the sign of a permutation when its entries are reordered. One may use any consistent representatives for the ordering, for example ordinary positions by the first group in each pair, followed by the exceptional matching with its two arms ordered by their end groups. Choosing another representative transversal in the same component without changing its position does not change the value.

## 2. Local rules

A label takes values in an abelian group. The rules are additive.

1. Use label zero for a state failing the covering test.
2. For a state passing the test, consider any graph edge $z$ disjoint from its realization. If it is disjoint from the exceptional groups as well, it can only replace an ordinary edge in the same component. Such flips are already taken into account.
3. Otherwise $z$ touches one or two **end groups** of the exception. For a one-group piece its only group is the end. For a three-group piece the centre has both endpoints occupied and cannot meet $z$.
   * With one end touched, replace the exceptional edge at that end by $z$, keeping its position in the ordered list. The labels of the old and new lists must be equal. Determine the exceptional piece and ordinary pairs of the new list afresh. If its covering test fails, its label is zero.
   * With both ends touched, the two exceptional arms and $z$ make a triangle on the three contracted groups. Writing $P$ for the ordinary list, require
$$
        w(P,x,y)+w(P,y,z)+w(P,z,x)=0.                   \tag{1}
$$

The second bullet can only apply to a three-group piece. The one-end replacement can move the exception to another group or triple. It can also change its type. All signs are determined by the positions in the displayed lists, even during a change of type.

**Criterion.** Equality holds if and only if the rules admit a nonzero labelling over some prime field. Equivalently one may allow labels in $\mathbb Q/\mathbb Z$. An integral presentation of the reduced homology group in degree $k$ has one generator for each oriented state with precisely the relations above.

### Practical details

No enumeration of the product of all choices inside the square components is necessary. For a fixed exceptional piece and an edge $z$ meeting one of its end groups, $z$ can involve at most one additional ordinary pair. Only the representatives of that pair disjoint from $z$ have to be tried. All other ordinary pairs can keep arbitrary fixed representatives. The updated component of any unaffected pair is unchanged. In (1) no ordinary representative needs to vary at all.

Contract the two-term identifications, recording the signs. A negative closed walk gives a relation $2x=0$, and any forced zero propagates along the entire component. The remaining rows are the triangular relations, with possible repeated signed entries. One can explore a component of this system from a single candidate state using the local rules. An assignment on a closed component extends by zero elsewhere. In the absence of any three-term rows a surviving component suffices, even with a negative walk, by working over $\mathbb F_2$. In general the integral Smith form of the remaining sparse presentation supplies a finite decision procedure. Equivalently, for $s$ initial oriented generators, it is enough to test primes at most $3^s$ when $s>0$. A rank deficiency in characteristic zero persists modulo every prime, and in full rank each row has Euclidean norm at most three, so a nontrivial cokernel has order at most $3^s$ by Hadamard's bound.

## 3. Proof of the criterion

As in the even case collapse the contractible union $U$ of the closed stars of the matching vertices corresponding to the groups. This is a union with simplex nerve and contractible intersections. A matching outside $U$ contains no group of $F$ and must meet every group. Thus it has size at least $k+1$. The quotient $M(G)/U$ has no positive cells below dimension $k$ and gives the usual $(k-1)$-connectivity bound for $k\ge1$.

For a matching of size $k+1$ outside $U$ the $2k+2$ graph endpoints must account for $2k+1$ groups. Either exactly one edge meets just one group and the other edges meet disjoint pairs of groups, or every edge meets two groups and precisely one group is met twice. These are the indicated states before the covering test. In particular the ordinary choices on distinct pairs are independent. For the exceptional piece of three groups the two contacts with the centre must use its two distinct endpoints.

Take a relative generator and adjoin a disjoint edge $z$. To preserve a relative generator upon deleting an old edge one must replace every group that was uniquely met by that old edge. For an ordinary pair both groups are needed, so the only option is an ordinary flip. The two relative terms of its boundary give equality when the position is kept. All such flips occur, since the new edge avoids the other blocks entirely.

If the covering condition fails in the residual graph, there is a residual edge outside the chosen components compatible with some realization of all the ordinary pairs. For a path it suffices that the edge avoid its two internal vertices. For a square an edge with at most one endpoint on the square can avoid one of the two opposite transversals. These choices can be made independently and the new edge also avoids the exception. There is no relative replacement, so this generator is killed. Conversely the covering condition precludes any killing of this form. For an exceptional arm only its end group is uniquely met. One touched end gives a replacement, with equal signs for the ordered labels after moving the new edge into the old position. Two touched ends give exactly (1) by the boundary of the list $(P,x,y,z)$. These relations suffice even if the state containing the original list had failed its covering test. Any relation involving a surviving state can instead be generated starting with that state.

Thus the first relative chain quotient is exactly the asserted integral presentation. A nonzero finitely generated abelian group admits a nonzero map to a prime field and to $\mathbb Q/\mathbb Z$. For $k\ge2$ Hurewicz identifies the first possible homotopy group with this homology. For $k=1$ the fundamental group [classification](first-homotopy.md) implies that a nontrivial fundamental group always has nontrivial abelianization. Only this implication in matching number three is needed, and it also has a [computer-free proof](odd-fundamental.md). For $k=0$ the matching complex is a discrete set, and the presentation has one free generator for each edge other than the chosen group. This completes the proof.

### The bipartite case $k=1$ without a finite check

Here the implication about abelianization also has a direct proof. Parallel copies add only suspensions of links. A leaf gives a wedge of suspensions by the leaf-star rule. A disconnected graph with at least two nontrivial components gives a join. All these operations give free fundamental groups or free factors. Thus assume $G$ is simple and connected with minimum degree at least two. By König's theorem a vertex cover of size three exists. It must lie in one shore. Otherwise vertices outside the cover in one shore can only have one neighbour, or that whole shore consists of at most two vertices, contradicting the matching number. There are therefore three rows and $m\ge3$ columns, each of degree at least two.

Delete a row $v$ of maximum degree. The remaining matching complex $B$ is a graph, with vertices on the two remaining rows and with adjacency exactly across the rows at distinct columns. Restoring $v$ attaches a cone over $B$ with column $h$ removed for each neighbour $h$ of $v$. On fundamental groups this kills the corresponding subgraph cycles normally and can add free factors when a base is disconnected. This follows by first attaching a cone on each nonempty connected component separately and then identifying the cone tips of the same base.

For $m\ge5$, the degree at $v$ is at least four. An induced cycle in $B$ uses at most four columns. Indeed a vertex has at most one opposite non-neighbour. Hence a chordless cycle has length four or six, and on a six-cycle the column sets on its two sides agree. If a four-cycle uses all four neighbours of $v$, a fifth column is present on both other rows. Replacing one of the two vertices in a fixed row by the vertex in that fifth column splits the cycle into two four-cycles, each omitting a neighbour of $v$. More explicitly the two cycles use opposite traversals of the same new two-edge path between the other row's vertices. Since cutting at chords also gives products up to conjugation, these cone bases normally generate every component's cycle group. Only free factors remain.

For $m\le4$, after omitting any one column a cycle must be the six-cycle on three common columns. If the two remaining rows have at most three common columns, at most one different cycle is killed. A simple cycle in a graph represents a primitive generator, by extending that cycle minus one edge to a spanning tree of its component. Otherwise the graph is $K_{3,4}$ because $v$ has maximum degree. Its matching complex has 12 vertices, 36 edges and 24 triangles. It is connected and has Euler characteristic zero, so its first homology is nonzero. This proves the implication in all bipartite cases.

## 4. Short sufficient certificates

Two shortcuts can bypass most of the search. Both are statements about the full graph and the fixed matching.

**A fixed selected edge.** For $k\ge1$ let $e\notin F$ and let $G'=G-V(e)$. If $\widetilde H_{k-1}(M(G'))\ne0$, equality holds in $G$. Conversely this smaller test is necessary for a nonzero labelling supported only on realizations containing $e$.

Indeed let $F'$ consist of the groups avoided by $e$. It has at least $2k-1$ members. In the relative presentation before the ordinary flips, the generators containing $e$, written with $e$ first, correspond exactly to the first relative generators for $(G',F')$. A cochain on the latter extends by zero on realizations without $e$. The extra term deleting $e$ has zero label, so every required cocycle relation holds. Conversely restriction of a label with that support gives a cocycle downstairs. Neither complex has a preceding relative cochain group in the relevant size. The smaller test is an even or odd equality test because $\nu(G')$ is $2k$ or $2k-1$.

**One designated group.** Remove both endpoints of one group $f\in F$. Suppose the remaining groups admit a covering ordinary decomposition there. Suppose also that some edge $z\ne f$ incident with $f$ can be used together with a realization $P$ of that decomposition. Equality then holds in $G$. Give value one to every ordered realization $(P,z)$ of this kind, using the same ordinary components but allowing all choices of representatives and all possible such $z$. Extend by alternating signs and by zero elsewhere. Every extra edge meeting $f$ interchanges with $z$, giving a second supported term. Every extra edge avoiding $f$ must be an ordinary flip, again giving a second supported term. The two cases are disjoint and the induced signs cancel. This is a nonzero integral cocycle.

## 5. Examples

* For $C_{10}$ take alternating edges as the groups. Contracting them gives a directed 5-cycle if the remaining edges are oriented from the left shore to the right. The five states have the same value and there are no triangle relations, giving $\widetilde H_2=\mathbb Z$.
* For $K_{5,5}$ use the diagonal matching with groups indexed by $1,\ldots,5$. Denote the cross-edge from row $a$ to column $b$ by $ab$. Every ordered generator can, up to sign, be written $(ab,bc,de)$ where $(a,b,c,d,e)$ is a permutation of the five indices. The ordinary flip interchanges $d,e$. The slide adjoining $cd$ and dropping $bc$ gives $(cd,de,ab)$ with positive sign. These two permutations generate the symmetric group, since the second is rotation by two and the first interchanges two consecutive entries. The other possible slide is the inverse one. The only other extension completes the directed triangle by $ca$. Its relation is three times the common generator. All possibilities are exhausted by the two unused rows and the two unused columns of each generator. Hence $\widetilde H_2=\mathbb Z/3$. The graph is tight but the mod-two test vanishes. The five-state calculation for $C_{10}$ above uses precisely the cyclic slide without the extra edges.
* For $K_{3,3}$ the six ordered directed paths on three indices yield two disjoint triangle relations. The first homology is free of rank four.
* The test by a designated group allows unbounded size in connected graphs. Start with a single group $f$ and $k$ disjoint squares, using two opposite edges of each in the matching. Join either endpoint of $f$ to arbitrary vertices of different squares, respecting the bipartition if desired. If at least one such edge is present the designated-group certificate applies. In particular the moving exceptional piece can range over an arbitrarily large number of squares even though the certificate only uses one ordinary decomposition.
