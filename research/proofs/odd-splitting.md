# Splitting off the first allowed homology

**[PROVED, computer-assisted for the small inputs]** Let $G$ be a finite graph with parallel edges
allowed. Ignore loops. Use ordinary matchings and integer coefficients.
Let $P(a,j)=S^j\cup_a D^{j+1}$, $a>1$.

**Theorem.** Suppose $\nu(G)=2k+1$, $k\ge2$. With
$H_k(M(G))=\mathbb Z^b\oplus(\mathbb Z/3)^t$ we have a homotopy equivalence
$$
 M(G)\simeq \bigvee_b S^k \vee\bigvee_t P(3,k)\vee Y,
 \qquad Y\ \text{is } k\text{-connected}.
$$
In particular the entire first allowed homology, including every
torsion factor, splits off in the original space. The corresponding
statement for $\nu(G)=3$ holds after one suspension, and already
before suspension except for the torus cases. The corresponding
statement at even matching number with first allowed degree at
least two has only spheres in that degree.

The proof combines the [integral structure theorem](odd-structure.md)
with actual quotient maps and the [suspension theorem](suspension.md).
The small groups use computer-assisted calculations.

## 1. Maps realizing the coordinates

Put $X=M(G)$, with matching number $2k+1$. Fix a maximum matching $F$.
Work first at $k\ge2$. For an edge $e\notin F$ collapse the deletion
of the complex vertex $e$. The resulting map is
$$
 X\longrightarrow X/(X-e)\cong
 \Sigma M(G-V(e)).
$$
Indeed the only simplices remaining are those in the cone on the
link, with its base collapsed. The target is an unreduced suspension.
It is equivalent to a reduced suspension after choosing a basepoint
of the nonempty link. This map on $H_k$ is the map $q_e$ of
[the reduction](odd-structure.md#1-ordered-states-and-the-maps),
up to the choice of suspension orientation. To see this in relative
chains, the union of the closed stars of $F$ maps into the suspension
of the union for the surviving members of $F$. A simplex containing
$e$ can belong only to stars of members disjoint from it. These
unions are contractible and the surviving matching is nonempty.
On collapsing them the quotient deletes the first entry of a list
beginning with $e$ and vanishes on other lists missing $e$.

For a covering anchor $(A,P)$ give the $k$ chosen ordinary components
the colours $1,\ldots,k$ in the prescribed order, colouring all their
representatives. Give colour $k+1$ to every non-$F$ edge meeting $A$.
Leave other edges uncoloured. A simplex carrying every colour
contains a supported list $(P^*,h)$. It cannot contain an uncoloured
edge. An extra edge avoiding $A$ and compatible with $P^*$ must be
an ordinary flip by covering, and the group $A$ itself meets $h$.

On a simplex carrying every colour, sum barycentric coordinates
within each colour and take the resulting point in
$\Delta^k/\partial\Delta^k=S^k$. Send all other simplices to the
basepoint. The formulas agree on all faces. The map is constant
on the union of the closed stars of $F$, since a supported list
meets every group and contains no group. It has degree $+1$ on
every cell $(P^*,h)$ with this order and vanishes on the other
relative $k$-cells. Thus the induced homomorphism is the integral
anchor label.

## 2. Producing a split map

For matching number $m\ge1$ put $d(m)=\lceil m/2\rceil-1$. A map to
a wedge of spheres and Moore spaces in degree $d(m)$ inducing an
isomorphism on reduced homology in that degree will suffice when
$d(m)\ge2$. Here and below the empty wedge is a point.

For $m=2p$ use the [even decomposition](line-graph-equality.md).
Each class contributes one copy of $\mathbb Z$. For $p\ge2$ its
quotient factor is $S^{p-1}\wedge (Y_c)_+$ for a nonempty connected
$Y_c$, and mapping $Y_c$ to a point gives the required projection.
For $p=1$ map the components to the discrete set of components,
a based wedge of zero-spheres. This also proves the assertion about
even matching number, since $Y_c$ with a disjoint basepoint splits
in the indicated suspension as a sphere and a suspended connected
space, and the remaining summand is at least $(p-1)$-connected
when $p\ge3$.

For $m=1$ the complex is discrete. For $m=3$ use the
[small classification](first-homotopy.md). After suspension the
torus splits as two two-spheres and a three-sphere. For instance,
pinch the suspension and use the two suspended projections and
the suspended quotient collapsing the two circles. The resulting
homology isomorphism is a homotopy equivalence by simple connectivity.
For $m=5$ the [four-dimensional argument](second-homotopy.md)
gives the desired map on the original complex. Its only input
about second homology is the [exponent bound](second-torsion.md)
which is proved algebraically, without the present splitting.

Proceed by induction for larger odd $m$. If $G$ has several
components with edges, three or more odd components give zero in
degree $k$ by the integral join formula. With one odd component,
each even component has free first allowed homology. Use the
equivalence of a join with the suspension of the based smash
product, obtained by collapsing the contractible subjoin where
at least one of two entries is the basepoint and iterating for
more factors. Apply the preceding maps for the even components.
In the first allowed degree this gives an isomorphism by the
join formula. The target is a wedge of suspensions of the odd
component complex, with at least one suspension. The assertion
now follows from the small cases or induction. The same conclusion
holds with isolated vertices since they do not affect matchings.

Assume $G$ connected after discarding isolated vertices. In §1
each deletion leaves matching number $2k$ or $2k-1$. Thus each
suspended target has a map to a wedge of copies of $S^k$ and
$P(3,k)$ giving an isomorphism on $H_k$, by the even case or
induction. Use these maps after the deletions, as well as every
anchor map. We may combine the maps to a **wedge** $D$ by an
iterated comultiplication of $X$, since $X$ is a suspension.
Choose based representatives, or first homotope each map at the
single basepoint and extend that change. Each projection of the
comultiplication is homotopic to the identity. By the
[split injection](odd-structure.md#4-splitting), the resulting map
$$
                  f:X\longrightarrow D
$$
is split injective on $H_k$. The small exceptional orders in that
theorem were covered by the initial cases.

Put $W=\bigvee_b S^k\vee\bigvee_t P(3,k)$. The abstract left inverse
$H_k(D)\to H_k(W)$ can be realized by a map $D\to W$.
Indeed a sphere can be sent to a representative of any prescribed
class by Hurewicz. For a Moore summand the prescribed class is killed
by three, so the chosen sphere map composed with a degree-three
map is nullhomotopic, and the map extends over the attached disk.
Thus we have constructed $r:X\to W$ inducing an isomorphism on $H_k$.

## 3. Completing the wedge equivalence

Both $X$ and $W$ are $(k-1)$-connected. By the same Hurewicz and
extension argument realize the inverse on $H_k$ by $i:W\to X$.
Let $Y$ be the homotopy cofiber of $i$. It is simply connected by
van Kampen and has no reduced homology through degree $k$, so it
is $k$-connected. The quotient $X\to Y$ is a homology isomorphism
in every degree above $k$ by the cofiber sequence.

Use the comultiplication of $X$ one last time, followed by $r$ on
one factor and $X\to Y$ on the other. The map $X\to W\vee Y$ is an
integral homology isomorphism between simply connected CW complexes,
hence a homotopy equivalence. This step does not require any
uniqueness assertion about the extensions across Moore cells. $\square$

## 4. A geometric test for torsion

There is a stronger statement about the second test in the
[certificate](odd-certificate.md). Fix **any** maximum matching
$F$. For every matching $W$ satisfying the small graph and squares
test, with $w=|W|$ and $R=G-V(W)$, the whole space $\Sigma^w M(R)$
is a homotopy wedge summand of $M(G)$. **Every nonzero torsion
element** in the first allowed degree has nonzero image under one
of these projections. In particular torsion is present precisely
when one of these certificates has torsion in the first allowed
group of its small graph. The possible orders of that graph then
reduce to seven and ten. This statement also covers $k=1$.

For the splitting, the case $w=0$ is immediate. Otherwise $R$ has
matching number $2k+1-2w$ by counting in its components. Thus $W$
meets exactly $2w$ different edges of $F$. Each member $e$ meets
two and leaves their other endpoints unmatched by the surviving
members of $F$. Among all nonisolated vertices of $R$ at most one
is unmatched, since the residual components consist of squares
and one small graph with at most one unmatched vertex. For each
$e$ choose an edge $f_e\in F$ meeting it with the other endpoint
isolated in $R$.

Let $X_0$ consist of all matchings missing at least one member of
$W$. Then
$$
 M(G)=X_0\cup(\Delta(W)*M(R)),\qquad
 X_0\cap(\Delta(W)*M(R))=\partial\Delta(W)*M(R).
$$
The join of the discrete pairs $\{e,f_e\}$ is a cross-polytope
boundary. It can be joined to $M(R)$ inside $M(G)$. Removing its
open facet $W$ gives a closed ball whose join with $M(R)$ lies in
$X_0$ and contains the entire intersection above. Thus the
attaching inclusion into $X_0$ is nullhomotopic and the wedge
splitting follows. For $w=1$ the ball is one vertex and the
intersection is $M(R)$. The projection collapsing $X_0$ induces
the homomorphism $q_W$ of the certificate proof up to orientation.

For detection, induct on the number of nonisolated vertices.
In a connected graph outside the small orders the split injection
detects a given nonzero torsion element on some $q_e$. Its target
has odd matching number $2k-1$ since the even group is free. The
surviving matching is maximum. Apply induction and adjoin $e$ to
the resulting matching. Successive restrictions give $q_W$ up to
sign. There is no first allowed torsion at matching number one
or on six vertices. In the seven- and ten-vertex exceptions there
must be a state without an exceptional parallel copy. If all states
had such a copy they would admit only ordinary flips and killing
relations, with no sign reversal for fixed order of their ordinary
pairs. The group would be free. A state without such a copy gives
the required paths, so take $W$ empty.

For a disconnected graph there is exactly one odd component
when this torsion is nonzero. Use the tensor decomposition and
choose in each even component a covering family so the joint
basis coefficient is nonzero in the torsion of the odd component.
Put the chosen path middles in $W$. Restricting to them still
detects that coefficient. Indeed on ordered first-size relative
generators the desired coordinate is read by requiring the chosen
path middles and then the chosen square components. The middles
are singleton components. After removing them only the squares
remain, apart from isolates, and their prescribed coordinate can
still be read. When none remain take the empty matching in
augmented size zero. Apply induction on the odd component and
combine the chosen edges. This proves detection. Conversely the
squares have nonzero free first groups, so by the join formula
any first allowed torsion on the small graph survives on $R$,
hence on $G$ by the splitting. $\square$
