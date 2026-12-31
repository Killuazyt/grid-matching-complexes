# Moore spaces for every four-row permutation seam with bottom torsion

**[PROVED, computer-assisted]** Use the notation and
[bottom group table](four-row-cyclic-bottom.md) for four rows with
$n=3q+1$ columns, $q\ge1$, and an arbitrary permutation $\sigma$
joining the right end to the left. Set $X=X_n^\sigma$ and $d=4q$.
Write $M(a,d)$ for the based space obtained by attaching a
$(d+1)$-cell to $S^d$ by a map of degree $a$.

**Theorem.** Whenever the table has torsion, there is a homotopy
equivalence
$$
 X\simeq M(3,d)\vee\left(\bigvee^{b}S^d\right)\vee B,
 \qquad \widetilde H_d(B;\mathbb Z)=0 ,
 \tag{1}
$$
where $b=1$ if $\sigma$ exchanges the inner and outer pairs of
rows and $b=0$ otherwise. Thus in particular every half-twisted strip
of this length has a Moore space as a wedge summand.

Moreover the order-three class in these cases survives **every**
addition of edges on the same vertices, as a direct summand in
integral homology. Section 5 gives a specific representative.
This persistence assertion concerns the group, with no assertion
about a wedge splitting after arbitrary additions.

## 1. A lifting bound away from two

We use the stable maps of labelled based spaces and the cube $B(M)$
in the [bottom projection](four-row-bottom-lift.md), with labels given by
all subsets of an eight-element set. The quotient $Q_M U$ keeps only cells
labelled exactly $M$. Use $R=\mathbb Z[1/2]$ for cellular chains.

For a finite based CW complex $V$, if $\widetilde H_i(V;R)=0$
for $i<p-3$, then
$$
 \pi^s_p(V)\otimes R\longrightarrow\widetilde H_p(V;R)
 \quad\text{is onto}.
 \tag{2}
$$
Indeed, in the reduced homological Atiyah–Hirzebruch spectral
sequence the entry $(p,0)$ on page two is this homology group.
The sphere spectrum is connective, so nothing enters it. Differentials
of lengths two and three land in zero rows, since
$\pi_1^S=\pi_2^S=\mathbb Z/2$. For $r\ge4$ the target has column
$p-r$, where the homology with coefficients $\pi^S_{r-1}\otimes R$
vanishes by universal coefficients over $R$. The edge map is
Hurewicz, by comparison with ordinary homology. The finite skeletal
filtration gives convergence. These assertions also apply with a
common shift of degrees.

For the spectral sequence see [Cohen, Theorem 10.23 and the
homology version](https://math.stanford.edu/~ralph/bookR4.pdf#page=309).
Equivalently, filtering a finite CW complex by skeleta gives on
page one one copy of the coefficient groups per cell, with cellular
boundary, or coboundary for cohomology. See also [Hatcher, p. 384](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=393)
for the first stable stems.

The cube lemma in §1 of the bottom projection identifies a stable
labelled map from $B(M)[p-|M|]$ to $U$ with a stable class in
$\pi^s_p(Q_M U)$. On $R$-chains the same quotient identifies the
labelled chain homotopy classes with $\widetilde H_p(Q_M U;R)$,
by the identical cube contraction over $R$. Taking chains is the
Hurewicz map under these identifications. Thus under the vanishing
condition of (2) on $Q_M U$, a given labelled chain map out of
the shifted cube is realizable up to labelled $R$-chain homotopy
after multiplication by a power of two. Precomposing a map by
such a scalar gives an isomorphic $R$-chain cone, compatibly with
the inclusion of the target. Different source cubes may use different
powers. This will let us work with actual maps of spaces throughout.

## 2. A simultaneous bound for the truncations

Use $Z$ for the dual chain state and $U$ for a space modelling $DZ$
over $R$, up to labelled chain homotopy equivalence. We allow common
suspensions and negative shifts as in the bottom projection.
The space modelling the current physical strip after truncation is
$H_LH_R U$. At two columns use initially
$\Sigma^{-8}H_R^2H_L^2 C_2$, writing $C_2$ also for the actual
two-column space in the size grading. At an extension by one column
use, before truncation,
$$
 U'=\Sigma^{-4}H_R^2 T_R H_R U .
$$
The labelled inverse to the horizontal rotation $H^3\simeq\Sigma^4$
in §2 of the bottom projection provides the forward comparison maps
$$
 C_2\longrightarrow H_LH_R U_{\rm initial},\qquad
 T_R H_LH_R U\longrightarrow H_LH_R U'.
$$
Here operations on opposite ends commute by permuting cone coordinates.

At a truncation the algebraic map $Z\to\bigoplus K_S[j]$ is used
to take a mapping fiber. Its dual prescribes adjoining a mapping
cone to $U$ with sources
$$
 B(S^c)[-j-|S^c|].
$$
This is the sign calculation of §3 of the bottom projection.
The comparison under homotopy and change of chain model there
also holds over $R$. We need (2) at the top degree of **each**
of these cubes. A chain splitting into individual states need never
be lifted to a splitting of spaces.

At $m$ columns let $t_*=1-4m$. In an occurrence $Z_i[r]$ the local
target is $t_i=t_*-3r$. At intermediate steps use the decreased
target $t_i-4$ for each further column, before taking any fibers.
A generator of size $j$ and label $S$ in the local dual model gives
a generator of $Q_{S^c}U$ in model degree
$$
 -j-r=(t_i-3j-t_*)/3 .
$$
For each label at the instant its cardinality is treated, record
$$
 w=\frac{\max_{\rm selected}(t_i-3j)-\min_{\rm all}(t_i-3j)}3
$$
if at least one generator of this label is selected. The minimum
includes the other states even when they supply no selected cells.
The [width check](../../experiments/verification/check_four_row_moore.py)
replays the actual six initial truncations from two through seven
columns. It then takes the union over all 53 states at each of the
three phases of their transitions. All these states start with targets
divisible by three. Including extra states can only enlarge a width
when a selection occurs. Multiplicity does not change the extrema.
The numbers of tests are

| Width $w$ | 0 | 1 | 2 | 3 | Larger |
|---:|---:|---:|---:|---:|---:|
| Count | 132 | 407 | 450 | 51 | 0 |

Thus even for the highest cube top $p$ the corresponding quotient
has a chain model with no cells below $p-3$. This proves the
hypothesis of (2). Use the lifted maps, attach the cones and apply
the horizontal operations to their inclusions. This constructs the
whole forward map stage by stage.

For $n\ge7$ close by the four actual seam cones, then forget the
labels. By the [truncation lemma](four-row-cyclic-bottom.md#3-truncation-and-the-period-three-calculation)
every preceding forward map induces an isomorphism over $R$ on
bottom homology after the remaining columns and closure. The
physical construction in the size grading models a suspension
of the matching complex. Accounting for this shift we have a stable
map $X\to Y$ inducing an isomorphism in degree $d$ over $R$.
Here $Y$ is a shifted finite complex. For fixed $n$ one finite
common suspension suffices for all the maps.

## 3. The terminal complex

Write $P_\sigma$ for the quotient of the bottom group calculation,
keeping $R_{\rm end}\cup\sigma^{-1}(L_{\rm end})$ full, and
$^\vee$ for ordinary size-reversing integral duality without labels.
There is a chain equivalence
$$
 P_\sigma H_L H_R D Z \ \simeq\ (P_\sigma Z)^\vee[4].
 \tag{3}
$$
To see this, before taking the seam quotient on the left use the
equivalent complex with the seam edges actually added. For each
original generator of $DZ$ the new edges form four independent
three-edge paths, one per paired row. Each middle edge is available,
and each outer edge is available exactly when its old endpoint is
unused. For one path send either available outer singleton to $1$ in
size one and all other faces, including the middle singleton, to
zero. This is a chain map since the two outer faces of a size-two
matching cancel. If at least one outer edge is present, it is a
homology isomorphism onto a single generator in size one, as the
matching complex has two contractible components. If neither is
present the source is acyclic and we take zero target.

These maps commute with enlargements of the available sets. Tensor
them in a fixed row order and keep the original differential with
the tensor signs. The surviving original generators have no pair
of old endpoints both occupied. They form the subcomplex dual to
$P_\sigma Z$ by complementation of the labels. Filtering by original
degree proves a homology isomorphism, hence a chain equivalence
for bounded free integral complexes. This proves (3).

The width checker also computes integral invariant factors in (3)
directly on $P_\sigma Z_i$, independently of the terminal horizontal
operations. If a generator there has size $j$, it has offset
$4+t_i/3-j$ above the bottom in the translated physical model.
Over all $53\cdot24$ quotients the nonzero homology lists by offset
are as follows. A blank means zero.

| Offset 0 | Offset 1 | Offset 2 | Count |
|---|---|---|---:|
| | | | 912 |
| | $\mathbb Z$ | | 288 |
| | | $\mathbb Z$ | 36 |
| | $\mathbb Z^2$ | | 8 |
| $\mathbb Z$ | | | 4 |
| $\mathbb Z^2$ | $\mathbb Z^{20}$ | | 1 |
| $\mathbb Z/3$ | $\mathbb Z^{18}$ | | 23 |

In particular state 36 before dualizing has 64, 48 and 2 generators
in sizes 3, 4 and 5. The boundary from size 5 has two unit factors.
From size 4 it has 44 unit factors for the identity, and 45 units
and a single 3 for any other permutation. Thus $Y$ has reduced
$R$-homology only in degrees $d,d+1,d+2$, free above $d$.
The table concerns the truncated target. Higher groups in the
original complex can be different.

## 4. Projecting onto a Moore space

Put $W=M(3,d)$. In the cohomological Atiyah–Hirzebruch spectral
sequence for stable maps $Y\to W$ use the coefficient spectrum
$E=\Sigma^{-d}\Sigma^\infty W$. The second page is
$E_2^{i,j}=\widetilde H^i(Y;\pi_{-j} E)$ and the required total
degree is $d$.
The spectrum is connective and has
$$
 \pi_0 E=\mathbb Z/3,\qquad \pi_1 E=\pi_2 E=0 .
$$
Indeed it is the cofiber of multiplication by three on the sphere
spectrum. Use the first two stable stems and injectivity of
multiplication by three on $\mathbb Z$. All coefficients are
annihilated by nine, since each is an extension of a kernel by a
cokernel for multiplication by three. In particular they are
$R$-modules.

In $\widetilde H^d(Y;\mathbb Z/3)$ choose a class nonzero on the
summand of order three, by universal coefficients and the bottom
isomorphism. Nothing enters position $(d,0)$. The outgoing targets
are subquotients of
$\widetilde H^{d+r}(Y;\pi_{r-1}E)$ for $r\ge2$.
They vanish by the low stems and §3 with universal coefficients
over $R$. In fact the first possible nonzero stem here needs
only vanishing of homology in degrees at least $d+3$. Thus this class lifts to a
stable map to $W$. The edge map is composition with the zeroth
Postnikov projection $E\to H\mathbb F_3$, which induces the identity
on $\pi_0$. For $n=4$ take $Y=X$ directly instead. Then
$\dim X\le7=d+3$, so the same targets vanish by the low stems and
dimension alone.

Composition gives a stable map $X\to W$ inducing an isomorphism
on bottom torsion. It desuspends by Freudenthal, since $W$ is
$(d-1)$-connected and $\dim X\le6q+1\le2d-1$.
An incoming map $W\to X$ exists too. Hurewicz represents the
bottom torsion generator in $\pi_d X$ and its triple is null,
so the map extends over the attaching cell.

When $b=1$ we also have a pair of sphere maps. Put the central
column of the [block construction](four-row-bottom-spheres.md)
at column one and use $q$ blocks of type $0$ to its right.
The final block accepts crossings in rows 2 and 3, and the central
column accepts crossings at rows 2 and 3 on its left. Since
$\sigma$ exchanges inner and outer pairs, these assignments cover
all four closing edges. Give each assigned edge a separate pendant.
The same local maps and cycles give a unit pairing, hence a
projection onto the free summand and a sphere representing a lift
of its generator.

Combine the incoming maps on $W\vee\bigvee^b S^d$ and let $B$ be
their homotopy cofiber. They induce an isomorphism on bottom homology,
and the source has no other reduced integral homology. Thus $B$ is
$(d-1)$-connected with zero degree $d$ homology. Use a CW model
with a point as its $(d-1)$-skeleton. Take the product of the
outgoing maps and the cofiber map. Since all product cells off
the wedge have dimension at least $2d>\dim X$, cellular approximation
gives a map into the wedge. Its bottom map is invertible by the
torsion and free pairings. In all other positive degrees it induces
an isomorphism by the cofiber sequence. Whitehead proves (1).

## 5. A representative surviving completion

Traverse the open grid along its rows in alternating directions,
starting in row one at column $n$. This spanning path never uses
the middle vertical edge in column one. Divide its first $12q+3$
vertices into consecutive triples and take the join of the two-edge
differences. This gives a spherical class of dimension $d$ mapping
nontrivially to $\widetilde H_d(M(K_{12q+4});\mathbb Z)=\mathbb Z/3$
by the [detection criterion](detection.md).

In the cases of (1) the class has order three. This is immediate
when $b=0$. When $b=1$ it pairs to zero with the sphere projection
of §4 since every face misses the middle vertical edge of the central
column and the image in its $S^0$ is a point. It is therefore in
the torsion subgroup. Its cyclic group maps isomorphically to the
bottom group of the complete graph, so the inclusion into any
intermediate graph splits on this summand.

The argument also permits adjoining $p$ disjoint triples as new
vertices with a path on each, then adding arbitrary edges on this
enlarged set. Join with the $p$ further edge differences. The new
class is killed by three by bilinearity of joins and is nonzero in
the complete graph by the same criterion. It splits off in degree
$d+p$. $\square$

## Reproduction

~~~sh
python3 experiments/verification/check_four_row_cyclic_bottom.py
python3 experiments/verification/check_four_row_moore.py
~~~

An [optional second calculation](../reviews/four_moore.py) with
SymPy 1.14.0 forms the transposed matrices in physical degrees and
recomputes the widths using explicit shifts. It shares the elementary
chain operations. The same terminal groups and all four width counts
were obtained. The 51 tests with width three occur at columns 6, 7 and
the phase represented by 10, in counts 2, 33 and 16 respectively.
