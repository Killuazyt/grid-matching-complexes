# Audit of the proposed equivariant homotopy classification

## Verdict

The proposed classification survives the following checks. It is a statement about each specified involution separately. The proof needs the based level equivalences in the realization section of the first paper, including their compatibility with all eight sublevels. Homology data from an arbitrary space with the same Betti numbers would not suffice for the geometric gluing step.

I give details about the CW models, the quotient by the two basepoint pieces, the integral lifting of the fixed spheres and the small lengths. Throughout this report $d,f$ denote ordinary topological dimensions. Sizes for augmented chains are one larger. Write $G=C_2=\{1,g\}$ and let $\sigma$ denote the real sign representation. A representation sphere is a one-point compactification based at infinity.

## 1. An equivariant realization lemma

Let $X$ be a based finite $G$-CW complex, or a space of that based equivariant homotopy type. Assume that the underlying space is a wedge of spheres of dimensions at least $d\ge2$, and that all integral homology groups above $d$ are regular $G$-lattices. Suppose that $X^G$ is based homotopy equivalent to a wedge of $r$ spheres of one dimension $0\le f<d$. The case of a contractible fixed space means $r=0$.

Then $X$ is based $G$-homotopy equivalent to
$$
 \bigvee^r S^{f+(d-f)\sigma}\ \vee\
 \bigvee_{j\ge d}\ \bigvee^{w_j}(G_+\wedge S^j),
$$
where $w_j$ is the number of regular summands in ordinary integral reduced homology of dimension $j$. In dimension $d$ every remaining rank-one summand has sign $\eta=(-1)^{d-f}$. This includes the pure case in which all higher homology vanishes.

### Extending the fixed equivalence

Let $Y=\bigvee^r S^{f+(d-f)\sigma}$. Start with a based homotopy equivalence $Y^G\to X^G$. If $f=0$, choose a point in each corresponding contractible component, respecting the basepoint. This step only needs a bijection of components. The sphere can be constructed by starting with $S^f$ and iteratively suspending with the two suspension poles exchanged at every step. Equivalently use the unit sphere in $\mathbb R^{f+1}\oplus (d-f)\sigma$. Its fixed equator is $S^f$, and it has one free pair of cells in each dimension $f+1,\ldots,d$. At the last step the two hemispheres have a common invariant equator.

Extend the chosen fixed map across one representative of each free cell orbit and translate the extension across the other. This requires only path connectivity for one-cells and vanishing of $\pi_{k-1}(X)$ for $2\le k\le d$, which holds by the ordinary wedge hypothesis. The map can be taken cellular by relative cellular approximation on orbit representatives. Denote it by $h:Y\to X$.

### What the binary argument actually detects

For any bounded binary complex with a chain involution, write $\mathcal T(K)$ for the homology of the square-zero operator $d+1+g$ on $\bigoplus K_i$. This is one total degree of the complete horizontal resolution. Exact sequences give the usual exact sequence on this periodic homology. An ordinary acyclic complex has zero $\mathcal T$, by eliminating the lowest nonzero component of a cycle using $d$ and proceeding upwards. A complex whose chain groups are free binary group modules has zero $\mathcal T$, by eliminating the highest component using $1+g$ and proceeding downwards.

On based cellular chains the quotient by the fixed subcomplex has free orbits in every degree. Thus inclusion from the fixed subcomplex induces an isomorphism on $\mathcal T$. Applied to $h$ and its fixed equivalence this proves that $h$ induces an isomorphism on $\mathcal T$. For a based simplicial action one can first remove inversions by barycentric subdivision. In a $G$-CW model all fixed cells have trivial isotropy action on their disks by definition.

There is also a natural identification
$$
 \mathcal T(C_*(X,*;\mathbb F_2))
   \ \simeq\ H(1+g\mid \widetilde H_d(X;\mathbb F_2)).
$$
Indeed replace the chains by the good truncation with cycles in dimension $d$ and the original groups above. The inclusion is an ordinary equivariant quasi-isomorphism, hence a $\mathcal T$-isomorphism by its cone. The projection to $H_d[d]$ has kernel whose nonzero ordinary homology groups are all regular. Repeating the truncation and projection at the successive lowest homology groups proves that this kernel has zero $\mathcal T$. This finite induction also handles a vanishing bottom group. The same identification holds for $Y$, and naturality identifies the induced map with the one on ordinary bottom homology modulo norms. This argument is important in the application to $R$, where higher ordinary homology can occur.

### Recovering a primitive integral basis

Set $M=\widetilde H_d(X;\mathbb Z)$. For a free integral involution lattice one has a decomposition into trivial lines, sign lines and exchanged pairs. A short proof uses the sublattices $M^\pm$. The quotient $M/(M^++M^-)$ injects via $1\pm g$ into each $M^\pm/2M^\pm$. Lift matched binary bases of the images to integral bases $e_i,f_i$ of the eigensublattices, then adjoin $(e_i+f_i)/2$ for the matched coordinates. Each new generator and its translate are a regular pair. The remaining coordinates are lines.

This decomposition shows that the natural reduction map
$$
 M^\eta/(1+\eta g)M
 \longrightarrow H(1+g\mid M/2M)
$$
is injective and its image consists of the coordinates on lines with sign $\eta$. In a regular pair the eigengenerator is already a signed norm. In a line of sign $\eta$ the signed norm is multiplication by two. A line of the other sign contributes on the right and has no nonzero integral vector on the left.

Each of the $r$ fundamental classes of $Y$ maps into $M^\eta$, since $g$ has degree $\eta$ on the underlying representation sphere. The preceding natural binary isomorphism shows that their reductions form a basis of the whole right side. Consequently there are exactly $r$ rank-one summands, all with sign $\eta$, and the matrix of the images on these lines is invertible modulo two.

An odd determinant by itself does not prove integral unimodularity. Instead lift this binary matrix to an element of $\mathrm{GL}_r(\mathbb Z)$, possible by lifting elementary additions and permutations. Use its columns $m_i$ in the chosen integral line summand, with zero coordinates in the regular part. If $v_i$ is the original image of the $i$-th fundamental class, then
$$
 m_i-v_i=(1+\eta g)x_i,\qquad x_i\in M.
$$
This use of a target basis leaves the chosen map on $Y^G$ untouched, even for $f=0$.

Represent $x_i$ by a sphere map using Hurewicz. In one open top hemisphere pinch off a small $d$-sphere carrying that class, relative to the boundary of the hemisphere. A path to the chosen basepoint supplies the basepoint change if needed. Apply its translate on the other hemisphere. The two degree changes add to $x_i+\eta g x_i$, since the translate has domain orientation sign $\eta$. The modification is disjoint from the fixed equator. Thus the new integral images are exactly $m_i$. This explains why a single modification per sphere suffices.

For each remaining regular pair choose a sphere representing one generator, with the other map its translate. Above dimension $d$ the existence of these representatives follows from the ordinary wedge equivalence, by pinching and summing the relevant sphere inclusions. It does not require a higher-degree Hurewicz isomorphism. The resulting map from the stated wedge is a homology equivalence on underlying simply connected spaces and a homotopy equivalence on fixed spaces. Ordinary homological Whitehead followed by equivariant Whitehead gives the asserted equivalence. These are the only two subgroups to check.

## 2. Gluing the diagram of halves

Consider column reversal or the half-turn and put $n=2m+\epsilon$, $m\ge4$. Use the first paper's simultaneous based model $W$ for the left half. Give the right half the transported copy. Write $r$ for the physical row operation, the identity or the interchange of the outside rows.

For a central matching $Z$, let $U_Z$ be the rows still available on the left and $V_Z$ the rows still available on the right in transported coordinates. Use the union of the pieces
$$
 |\Delta Z|*W(U_Z)*W(V_Z)
$$
in the join of the central matching complex with the two full half spaces. An absent join factor means weight zero. In particular $Z=\varnothing$ gives the full two-factor join with no central vertex. The union is glued along faces by the original sublevel inclusions. For the genuine half-grid spaces this is exactly the matching complex of the whole grid. The involution acts on the central matching and exchanges the two transported halves.

A single labelled based map in the half variable acts on both factors and is equivariant. Filter by $|Z|$. The attaching part for a nonempty $Z$ is
$$
 |\partial\Delta Z|*W(U_Z)*W(V_Z).
$$
This includes the two-half join when $Z$ is a singleton. Intersections of two pieces added at the same stage are already in the preceding stage. These are CW pairs, so ordinary gluing shows invariance under a level equivalence of the halves.

For fixed points, a positive central support necessarily satisfies $gZ=Z$. A fixed point with positive half weights has equal weights and equal points in the two transported halves. Thus the fixed part of an invariant piece is the join of the simplex on central edge orbits with the single half $W(U_Z)$, where $V_Z=U_Z$. At zero half weight there is only the central simplex. The boundary meets this fixed piece in the boundary of the orbit simplex joined with the same half. A noninvariant piece adds no new fixed points. The same gluing argument applies at the fixed level. Each map in the simultaneous zigzag therefore gives an equivalence on both underlying and fixed spaces.

### A CW technical point

A bare assertion that a product of CW spaces with exchange is a $G$-CW complex would leave a gap for general nonregular characteristic maps. Here there is a direct relative construction. A join cell has central support $Z$ and one open cell in each positive-weight half. A present basepoint is a zero-cell and an absent half is omitted. Take the characteristic disks of the two half cells to be simplices. The characteristic domain is their join with the central simplex, hence a simplex. For a cell orbit of size two take the translates of one such characteristic map. A setwise invariant cell has equal half cells under transport, and the action on its characteristic domain is a permutation of vertices. Its boundary map is equivariant. After barycentric subdivision of this domain the disk-boundary pair is a relative $G$-CW pair.

Attach these pairs by cell orbits, following the original dimensions. A union of cells closed under the boundary maps can be put first. These constructions give equivariant cofibrations and spaces of finite $G$-CW type. For the type assertion one may inductively replace the old target by a $G$-CW model and cellularly approximate the attaching map on the subdivided boundary. Homotopic attachments along the disk-boundary cofibration have equivalent pushouts. This avoids any need for the original attaching maps to be simplicial. It also applies to the collapsed spaces below. Equivariant Whitehead can consequently be used on the zigzag.

### Collapsing the two basepoint pieces

Let $D_L$ be the locus where the left weight is zero or the left point is the basepoint, and define $D_R$ symmetrically. Each is a cone at its own basepoint because this point is available in every sublevel. Their intersection consists of the central complex joined with the interval between the two basepoints and is contractible. The two pieces are subcomplexes, hence $D=D_L\cup D_R$ is contractible. Its fixed part is the cone on the fixed central space with apex the midpoint between the two basepoints. If the central fixed part is empty, only the apex remains. In particular $D^G$ is nonempty and contractible.

Collapsing $D$ gives an equivariant homotopy equivalence. Indeed the ordinary collapse and the fixed collapse are equivalences along cofibrations, and the fixed space of the quotient is the quotient by $D^G$. Outside the collapsed set the quotient is injective. The midpoint is a convenient common fixed basepoint.

Now $W$ is a based wedge over actual path copies. Outside $D$ both weights are positive and each point belongs to a unique nonbasepoint summand in its half. Distinct ordered pairs of summands therefore intersect only in the collapsed point. The wedge is finite, so the quotient is the actual wedge of these pair blocks. Exchange takes the $(i,j)$ block to the $(j,i)$ block, even for separate copies of the same labelled state.

## 3. Homology and connectivity of an individual block

In a block the surviving cells have two nonbasepoint half cells $e,e'$ and a central matching $Z$. Their dimensions are
$$
 |Z|+\dim e+\dim e'+1.
$$
The half cells have dimensions at least two by the based model in the first paper. In particular there is a single base vertex and no one-cells. Ordering the characteristic simplex factors as $Z,e,e'$ gives the augmented seam differential, with half signs $(-1)^{|Z|}$ and $(-1)^{|Z|+\dim e+1}$. Faces dropping one of the two half factors land in the collapsed set. These signs follow by ordering the vertices of the joined characteristic simplices, and the same incidence numbers follow for nonregular characteristic maps by their cellular degrees.

The labelled purity lemma therefore gives integral free homology in one ordinary dimension, allowing zero. Simple connectivity and successive Hurewicz isomorphisms give a wedge of spheres in that dimension, or a contractible block. A pair of exchanged blocks gives a wedge of exchanged sphere pairs by choosing an ordinary based equivalence on one and transporting it.

For a diagonal path ending at $W$ after $j$ returns, the ordinary dimension is
$$
 d=n+2j+s-1,\qquad s=[\operatorname{type}(W)\ge4+\epsilon].
$$
A surviving fixed cell has a central orbit set and one half cell on the midpoint. Its dimension is the number of those central orbits plus the ordinary dimension of the half cell. There are no fixed one-cells in these models. We may thus determine the homotopy type of each fixed block by an integral calculation of its reduced cellular chains.

For clarity, the following entries are signed integers. A zero means contractible fixed block. A nonzero entry $u$ gives $|u|$ fixed spheres of dimension
$$
 f=m+j+[u<0]-1.
$$
Use $p=\lfloor(2k+1)/3\rfloor,\ s_k=\lfloor(2k+2)/3\rfloor,\ b_k=s_k+1,\ c_k=\lfloor2k/3\rfloor$.

| State | even $C$ | even $H$ | odd $C$ | odd $H$ |
|---|---:|---:|---:|---:|
| $J_7$ | 1 | 1 | $-1$ | 1 |
| $A_k$ | $-p$ | $p+2$ | $-b_k$ | $b_k$ |
| $J_3$ | 0 | 1 | $-1$ | 0 |
| $D$ | $-1$ | 0 | 0 | 0 |
| $E$ | $-1$ | 0 | $-1$ | 0 |
| $G$ | $-1$ | 0 | $-1$ | $-1$ |
| $B_k$ | $-p-2$ | $-p$ | $-b_k$ | $-b_k$ |
| $C_k$ | $-1$ | $-s_k$ | 0 | $-c_k-1$ |

For even length the centre permits every subset of the available edge orbits. Project to the half cells with no orbit available. The kernel is acyclic over the integers by filtering by the half-cell dimension, since there is an augmented simplex on a nonempty orbit set on each associated piece. The qualifying labels are $7$ for $C$ and $3,6,7$ for $H$. In the first case only the full-mask cells remain. In the second the $A$ relations have independent unit pivots at the $\alpha_i$. The $B$ end relations hit the two lower cells independently. The $D,E,G,C_0$ complexes each leave a unit pair. The path $C_k$ for $k>0$ leaves the full cell and the edges of masks $3,6$, giving $s_k$ cells in degree one. These calculations give the two even columns including their dimension shifts.

For odd $C$ the two vertical choices give a suspension of the half. For odd $H$ the two possible horizontal orbit pairs give the cone of the signed sum of inclusions from the two half levels $6,3$. The map on homology has only cokernel for $J_7,A_k$, is an isomorphism for $J_3,E$, and is between zero groups for $D$. For $G,B_k$ it is a sum of two isomorphisms, and for $C_k$ it has target zero and total source rank $c_k+1$ by counting the two types of runs. This is integral, since the isomorphisms here are unimodular. Kernel contributions are shifted up once and cokernel contributions retain their degree. These observations yield the two odd columns.

Since $m\ge4$, every nonzero entry satisfies $f<d$. The lemma in Section 1 applies to each diagonal block. It also explains the character sign directly,
$$
 (-1)^{d-f}=(-1)^{m+j+\epsilon+s}\operatorname{sgn}(u).
$$
After taking the wedge over actual copies, the number of exchanged pairs in each dimension is the remaining ordinary rank divided by two. Different fixed dimensions can occur at one ordinary dimension, so retaining the path information is useful.

## 4. The row involution

An invariant matching cannot contain a vertical. The middle horizontals and the paired outer horizontals give two independent path matching complexes. The fixed space is their join. For $n\ge3$, the path matching complex is contractible when $n\equiv2\bmod3$ and otherwise has the homotopy type of $S^{\lfloor n/3\rfloor-1}$. This follows by splitting the independence complex of the path line graph into the deletion of the penultimate vertex and its closed star. Both are cones and their intersection is the independence complex on three fewer vertices. The short paths supply the initial values.

Thus the fixed space is contractible or a sphere of dimension $2\lfloor n/3\rfloor-1<n-1$. The first paper gives the underlying wedge of spheres, with bottom dimension $n-1$. The row calculation proves integral regularity of every higher degree. The general lemma now applies to the whole row space at once. A fixed basepoint exists, for instance a middle horizontal edge.

## 5. The short grids

One cannot simply apply the simultaneous based diagram theorem to a half of length less than four. The following direct arguments fill that gap. The full grid at $3\le n\le7$ is a simply connected wedge in the single dimension $n-1$ by the first paper. Only the fixed *homotopy types* still need verification.

### Fixed spaces for lengths three through seven

Write $M_m$ for the half-grid complex, and use the final-column labels on that half. Fixed points of a simplicial permutation have the following elementary model. A fixed point has equal barycentric coordinates within each orbit in its support. Summing within each orbit identifies the fixed set with the simplicial complex on admissible edge orbits. In these small cases this gives the next descriptions.

* Odd $C$ has fixed space $S^0*M_m=\Sigma M_m$.
* Odd $H$ has fixed space $M_m$ with two cones attached over $M_m(3)$ and $M_m(6)$.
* Even $C,H$ with $m\ge2$ have fixed space homotopy equivalent to $M_m/B$, where $B$ is the nonqualifying subcomplex. For $C$, $B$ is the union of levels $3,5,6$. For $H$, it is the union of levels $5,2$. Indeed the union of the closed stars of the central orbit vertices is contractible. Every nonempty intersection is the star of their joint face, since those central orbits are mutually compatible and compatibility is pairwise. This union meets the half in $B$. Collapsing it proves the claim.

For $m=1$, the two proper levels in the odd $H$ formula are distinct singletons. The two cones give two intervals, hence $S^0$.

For $m=2$, call the top, middle and bottom horizontal edges $x,y,z$. Call the upper and lower verticals in the left column $a,b$, and in the right column $c,d$. The triangles of $M_2$ are $xyz,acz,bdx$. The only remaining maximal edges are $ad,bc$. The level $3$ is the path $y-x-b-c-a$, and the level $6$ is its row reflection. Thus the odd $H$ attachments are along contractible spaces and leave the ordinary type of $M_2$. For even $C$, the quotient retains only the edges $cz,dx$ and the three triangles besides the basepoint. The two side triangles collapse with their respective retained edges, leaving the central sphere. For even $H$, the triangles still have free edges $xy,ac,bd$ respectively. Collapse these pairs relative to $B$. The quotient graph is connected, with three vertices and five edges, giving three circles.

For $m=3$, every proper half level contains the connected $M_2$, and each extra edge as a matching-complex vertex is compatible with a vertical in the first column. Every such level and every nonempty union used here is connected. Since $M_3$ is simply connected, both the even quotients and the odd $H$ cone attachment are simply connected. Their integral ranks and degrees can be read from the preceding orbit-chain computation using the ordinary labelled equivalence
$$
 T^3J_7\simeq A_2[2]\oplus(J_3\oplus J_6)[3].
$$
This uses only the chain equivalence, since the kernels or cones in the orbit calculation respect the labelled homotopies. Simple connectivity now gives the required sphere wedges.

The resulting fixed types are recorded below.

| $n$ | $X^C$ | $X^H$ |
|---:|---|---|
| 3 | $S^1$ | $S^0$ |
| 4 | $S^2$ | $\bigvee^3 S^1$ |
| 5 | $\bigvee^2 S^2$ | $\bigvee^2 S^1$ |
| 6 | $S^3$ | $\bigvee^5 S^2$ |
| 7 | $\bigvee^5 S^3$ | $\bigvee^3 S^2$ |

The general lemma applies in each case, including the disconnected fixed space at $n=3$.

### Length two

With the labels just used, collapse the three triangles along $xz,ac,bd$ respectively. These choices are invariant as a set under both generators. If the endpoints of a free edge are interchanged, the collapse is still equivariant. In barycentric coordinates subtract the minimum of their two weights from both and add twice that amount to the opposite vertex, interpolating linearly to the new coordinates. The restrictions to the two retained sides are the identity.

The result is a theta graph with three routes
$$
 x-y-z,\qquad x-b-c-z,\qquad x-d-a-z.
$$
The first route is invariant and contracts equivariantly to $y$. Collapsing it leaves two circles. Each of $R,C$ exchanges the two circles, with a possible reversal absorbed by reparametrizing one of them. The half-turn reverses each circle separately. This proves the separate types $G_+\wedge S^1$ for $R,C$ and $S^\sigma\vee S^\sigma$ for $H$, without a simply connected Whitehead argument.

### Length one

There are two points. Column reversal fixes both, while row interchange and half-turn exchange them. The latter actions have no fixed basepoint and should be stated as unbased actions on a two-point set.

## 6. Quotients and limitations

The orbit space of an exchanged sphere pair is $S^d$. For $k=d-f\ge1$ the orbit space of a representation sphere has homotopy type
$$
 S^{f+k\sigma}/G\simeq\Sigma^{f+1}\mathbb{RP}^{k-1}.
$$
Indeed the sign factor first gives the radial compactification of $\mathbb R^k/\{\pm1\}$, an unreduced suspension of projective space. Collapse one suspension interval to pass to a based reduced suspension and smash with the trivial $S^f$. At $k=1$ the unreduced factor is an interval, so the assertion with a reduced suspension is a homotopy equivalence. The quotient contributes a free top class for even $k$, and one $\mathbb Z/2$ in every dimension $f+2,f+4,\ldots$ strictly below $d$. These counts give the independently audited quotient formulas.

The proof does not construct a simultaneous equivariant wedge for the four-group. In fact such a conclusion with a common signed permutation basis would contradict the length-four lattice test. The use of one transported decomposition for each column-type involution is essential.
