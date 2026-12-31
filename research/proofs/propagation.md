# A ten-column summand and the exact threshold

**[PROVED, computer-assisted finite input]** Let $M_n$ be the ordinary
matching complex of $P_3\square P_n$ and let $E_n$ have the three extra
pendant edges in the [finite lemma](../lemmas/strip-chains.md).
The single-dimension assertion of
[Chauhan, Sharma and Shukla](https://arxiv.org/pdf/2609.27366v1#page=22)
holds **exactly for $1\leq n\leq9$**.

There is a stronger uniform conclusion. For each $m\geq1$, $M_{10+m}$
has a wedge summand homotopy equivalent to

$$
\Sigma^{11} M_m \ \vee\ \Sigma^{11} M_m.
$$

Here wedge summand means that the space is homotopy equivalent to a wedge
of the displayed space and some CW complex. In particular for each
$0\le j\le\lfloor n/10\rfloor$ the group
$\widetilde H_{n+j-1}(M_n;\mathbb Z)$ contains a direct summand
$\mathbb Z^{2^j}$. The lower bound here combines with a separate
[vanishing theorem](support.md) to determine the exact interval.

## 1. The splitting on ten columns

From the exact sequence of $(E_{10},M_{10})$ and the finite lemma,

$$
0\longrightarrow\mathbb Z^2 \xrightarrow{i_*}\mathbb Z^{320}
\longrightarrow \mathbb Z^{591}
\longrightarrow \mathbb Z^{273}\longrightarrow0 .
$$

In particular $i_*$ on degree 10 splits over $\mathbb Z$, since its
cokernel embeds in a free abelian group and is therefore free.
The map $i$ is the natural inclusion.

There is an elementary proof of the claimed homology summands that does
not use any simple connectivity result. Choose a basis of the two classes
in $M_{10}$ and an integral left inverse to $i_*$. Extend the two coordinate
functions of that inverse to degree-10 cocycles of $E_{10}$ by the
universal coefficient theorem. Orient the edges in successive blocks from
left to right. The natural simplicial inclusions

$$
M_{10}*M_m\ \longrightarrow\ M_{10+m}\
\longrightarrow\ E_{10}*M_m
$$

compose to $i*\mathrm{id}$. The second inclusion sends the three edges
across the cut to the corresponding pendant edges of the left block.
This relaxes the endpoint restrictions at the right block. It sends every
matching to a matching in the join.

On augmented chains in the size grading, the join is the tensor product.
Tensor representatives of the two cycles with the chains on the right
and include them in the long strip. In the opposite direction include
the long strip in the larger join and evaluate on the left by the two
cocycles. This is a map to two copies of the degree-11 shift of the right
chain complex, with the shifted differential $(-1)^{11}d$. The composite
is the identity by the chosen pairings. Thus even torsion in the right
block, if present, would propagate as a direct summand.

For the initial degree in any length $m\geq1$, take the join of the
differences of the two vertical edges in each column. This cycle pairs
by $\pm1$ with the cochain of the vertical matching that uses the upper
and lower edges alternately. The matching is maximal: all unused vertices
are isolated after the occupied vertices are removed. Its cochain is
therefore closed. This gives a split copy of $\mathbb Z$ in dimension
$m-1$ without any external homology theorem.

Iterate the retraction $j$ times and use this bottom class on the remaining
$n-10j$ columns. The dimension is $(n-10j)-1+11j=n+j-1$. When $n=10j$
use $j-1$ iterations followed by the two degree-10 classes in $M_{10}$.
This proves the asserted integral lower bound and rules out the conjectured
wedge for every $n\ge10$.

## 2. Connectivity and spherical generators

For completeness we give a self-contained connectivity estimate. A graph
with a matching of size $q\geq1$ has matching complex at least
$c(q)=\lfloor(q-1)/2\rfloor-1$ connected, where $-1$ means nonempty.
For $q=1,2$ this is immediate. For larger $q$ start with the simplex on
the matching and add the other edges one by one as complex vertices. Each
new cone is attached along the matching complex of the previous graph
with the two endpoints of the new edge removed. At least $q-2$ of the
fixed matching edges survive. The link is thus $(c(q)-1)$-connected by
induction. Attaching such a cone preserves $c(q)$-connectivity. This follows
from connectedness, van Kampen and the homology sequence followed by
Hurewicz in the respective ranges.

Here a snake path through the grid supplies a matching of maximum size
$q=\lfloor3n/2\rfloor$. Thus $M_n$ is simply connected for $n\ge4$,
as is $E_{10}$. For $n=3$ number the nine vertices in row-major order
from 1 to 9. Start with the simplex $47,89,12,56$ (each pair denotes a
grid edge) and add the edges in the order

$$
14,\ 23,\ 25,\ 36,\ 45,\ 58,\ 69,\ 78 .
$$

The previously added edges disjoint from each successive edge form the
following lists. The graph on each list joining disjoint edges is connected,
so van Kampen applies at every step.

~~~text
14   89 56
23   47 89 56 14
25   47 89 14
36   47 89 12 14 25
45   89 12 23 36
58   47 12 14 23 36
69   47 12 14 23 25 45 58
78   12 56 14 23 25 36 45 69
~~~

We use the following standard consequence of Hurewicz. Suppose $X$ is a
simply connected CW complex whose reduced integral homology is free and
concentrated in degrees $d,d+1$, $d\ge2$. By successive Hurewicz
isomorphisms, $X$ is $(d-1)$-connected. Choose a map from a wedge $A$ of
$d$-spheres representing a basis of $H_d(X)$, and replace it by a mapping
cylinder inclusion. The pair $(X,A)$ is $d$-connected since the map on
$\pi_d$ is an isomorphism. Relative Hurewicz identifies
$\pi_{d+1}(X,A)$ with $H_{d+1}(X,A)$. The homotopy exact sequence gives a
surjection from $\pi_{d+1}(X)$ onto the relative group, while the map from
$H_{d+1}(X)$ to relative homology is an isomorphism. Naturality therefore
gives spherical representatives of all degree-$(d+1)$ classes. The map
from the wedge on these two bases is a homology equivalence of simply
connected CW complexes and hence a homotopy equivalence. See
[Hatcher, Theorem 4.32 and Corollary 4.33](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375).

This applies to the finite lemma. The first two lengths need separate
treatment: $M_1$ is two points, and in $M_2$ the only three-edge matchings
are the three domino tilings. Each triangle has a free edge since a
two-edge matching leaves two vertices and has at most one completion.
Collapsing the triangles leaves a connected graph of first Betti number
two. This proves the affirmative part through 9. It also proves

$$
M_{10}\simeq\bigvee_{273}S^9\vee\bigvee_2 S^{10},
\qquad E_{10}\simeq\bigvee_{320}S^{10}.
$$

## 3. From the homology splitting to a wedge summand

Write $W=S^{10}\vee S^{10}$. Choose $u:W\to M_{10}$ realizing the two
degree-10 generators. The integral left inverse above is realized by a
map $v:E_{10}\to W$ by using the sphere decomposition and specifying
degrees. Thus $viu$ is a homotopy equivalence of $W$. Postcompose $v$
with an inverse to make $viu\simeq\mathrm{id}_W$. Joining with $M_m$
and using the two inclusions of §1 yields a homotopy retraction

$$
A=W*M_m\ \xrightarrow{s}\ X=M_{10+m}\ \xrightarrow{r}\ A.
$$

For nonempty based CW complexes the join is homotopy equivalent to the
reduced suspension of the smash product, by collapsing the contractible
union of the two basepoint cones. Hence $A$ is the claimed double wedge.

A retraction by itself need not split as a wedge. Here is the dimension
argument. Let $C$ be the mapping cone of $s$, and let $p:X\to C$ be the
cofiber map. Put $q=\lfloor3(m+10)/2\rfloor$ and $c=c(q)$. Then
$\dim X=q-1$, $X$ is $c$-connected and $A$ is at least
$a=c(q-15)+11$ connected. The cofiber $C$ is simply connected by van Kampen
and its reduced homology is a quotient of that of $X$ because $s_*$ splits.
Thus $C$ is $c$-connected by Hurewicz.

Use based CW models of $A,C$ with no positive cells below $a+1,c+1$
respectively, as provided by CW approximation. The product relative to the
wedge has no cells below

$$
(a+1)+(c+1)=\lfloor q/2\rfloor+3+\lfloor(q-1)/2\rfloor=q+2.
$$

By cellular approximation the map $(r,p):X\to A\times C$ factors up to
homotopy through $A\vee C$ (one may use the CW product topology).
The factor induces an integral homology isomorphism by the split cofiber
sequence. All spaces are simply connected, so the factor is a homotopy
equivalence. This proves the wedge summand. $\square$
