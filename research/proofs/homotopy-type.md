# From labelled chains to the homotopy type

This note preserves the suspended argument of the
[earlier manuscript](https://github.com/Killuazyt/grid-matching-complexes/tree/d8f3c691700a150c89e9e93c5b793abe48cbf57b/paper).
The [current proof](../../paper/geometry.tex) realizes the entire
boundary diagram directly from length four. See the
[independent checks](../reviews/three-direct).

**[PROVED, internal review]** For every $n\ge1$ the matching complex of
$P_3\square P_n$ is homotopy equivalent to

$$
\bigvee_{j=0}^{\lfloor n/10\rfloor}
\ \bigvee^{[x^n]\,P(x)R(x)^j/Q_0(x)^{j+1}} S^{n+j-1},
$$

with $P,Q_0,R$ given in the [integral calculation](graded-series.md).
A wedge of zero copies is a point. The coefficient notation applies to
the entire rational function. See the [internal checklist](../reviews/first-review.md),
[manuscript audit](../reviews/manuscript-review.md)
and [background on realization](../../docs/realization-background.md).
No finite homology computation is needed
for this argument.

We use the labelled **chain equivalences** in (2) of that calculation.
The diagram of a single transition has a restriction on the labels of
its highest cells and a vanishing property one can check directly.
This is essential. An integral homology table alone would leave room for
nontrivial attaching maps.

## 1. A realization lemma

Let the labels belong to a finite poset. A labelled based CW complex has
one basepoint and a label on each other cell. All other cells have
dimension at least two. The attaching map of a cell with label $s$ lands
in the subcomplex $X(s)$ of cells with labels $\le s$ together with the
basepoint. All sublevels are simply connected. Use reduced cellular
chains, with the cells other than the basepoint as a basis. A labelled map
preserves the basepoint and all sublevels. Call it a level equivalence if its restriction to
each sublevel is a homotopy equivalence.

Let $C$ be a finite based free chain complex with label-nonincreasing
differential. Suppose for an integer $d\ge2$ that

* its degrees lie in $[d,d+2]$,
* for every label $s$ of a generator in degree $d+2$, we have
  $H_d(C(s))=0$.

**Lemma.** Such a complex has a labelled CW realization $W$ with cells
in the given degrees and with the specified cellular chain complex.
If $Y$ is any labelled based CW complex as above, every labelled chain
map

$$
f:C\longrightarrow \widetilde C_*^{\mathrm{cell}}(Y)
$$

that induces homology isomorphisms on all sublevels is realized by a
labelled cellular level equivalence $W\to Y$. We may use a prescribed
realization $W$ of the stated kind with based attaching maps.

**Construction of $W$.** Start with a wedge of $d$-spheres. For a generator
of degree $d+1$ and label $s$, use its differential as a vector of degrees
to the allowed spheres. This realizes the first differential. For a
generator of degree $d+2$ and label $s$, the $(d+1)$-skeleton at $s$
is $(d-1)$-connected and has zero $H_d$ by the hypothesis. It is therefore
$d$-connected by Hurewicz. In this skeleton the desired differential is an
integral $(d+1)$-cycle, hence a homology class with no top boundaries.
Hurewicz realizes it by a sphere map, which serves as the attachment.
Take all attaching maps based.

**Realizing $f$.** Write $Y_s^i=Y(s)^{(i)}$. For every $s$ the homology
groups of $Y(s)$ vanish in positive degrees below $d$. The same holds in
$Y_s^d$, since higher cells cannot affect these groups. Simple connectivity
and Hurewicz imply that $Y_s^d$ is $(d-1)$-connected. On each bottom
sphere with label $s$, realize the cycle specified by $f$ in $Y_s^d$.
There are no $(d+1)$-boundaries in this skeleton, so the cellular chains
agree exactly.

Now extend the map over cells of dimensions $i=d+1$ and then $i=d+2$.
For a cell $e$ of label $s$, the space $Y_s^{i-1}$ is $(i-2)$-connected.
In the second step this uses $H_d(Y(s))=H_d(C(s))=0$. The pair
$(Y_s^i,Y_s^{i-1})$ is $(i-1)$-connected by cellular approximation.
The absolute and relative Hurewicz maps in the diagram

$$
\begin{array}{ccc}
\pi_i(Y_s^i,Y_s^{i-1})&\xrightarrow{\partial}&\pi_{i-1}(Y_s^{i-1})\\
\downarrow\cong&&\downarrow\cong\\
H_i(Y_s^i,Y_s^{i-1})&\xrightarrow{\partial}&H_{i-1}(Y_s^{i-1})
\end{array}
$$

are isomorphisms. In the relative version the fundamental group of
the lower skeleton is trivial, so no action quotient is needed. The
diagram commutes by sending the relative fundamental class of a disk
to the fundamental class of its oriented boundary. Regard $f(e)$ as an element of the lower left group.
Its boundary equals the class of the attaching sphere followed by the
map already defined. Indeed both have the same cellular chain $f(de)$,
and top cycles of $Y_s^{i-1}$ inject into its top cellular chains.
The diagram gives a relative map with the desired class and boundary
homotopic to the required one. Use that boundary homotopy on a collar
to make the boundary agree exactly. This extends the labelled cellular
map with the prescribed chain in degree $i$. The construction applies
independently to every cell.

The resulting map is a homology isomorphism between simply connected
CW complexes on each sublevel. It is a level equivalence by the
homological Whitehead theorem. This proves the lemma. See
[Hatcher, Theorem 4.32 and Corollary 4.33](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375)
and [Theorem 4.37](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=380)
for the Hurewicz maps and the homological Whitehead statement.

## 2. A topological column operation

Start with a finite based CW complex labelled by subsets of the active
vertices, ordered by inclusion. For a new edge with endpoint set $e$,
attach the **reduced cone** on the subcomplex of cells whose labels
avoid $e$, using the inclusion. Each new cone cell over an old cell
labelled $S$ receives label $S\cup e$. Old labels stay unchanged.
A bit may be forgotten by removing it from every label.

This construction gives a functor on continuous labelled maps.
It takes labelled cellular maps to cellular maps. At a level
$U$ not containing $e$ the space is unchanged. At $U\supseteq e$ it is
the reduced mapping cone of
$Y(U\setminus e)\hookrightarrow Y(U)$. A level equivalence induces a
level equivalence on the cones, by the relative homology sequences
and simple connectivity. Forgetting a bit replaces each sublevel with
the old one allowing that bit, hence also preserves level equivalences.
Introducing fresh bits without occupying them has the same property.
All operations commute with based wedges.

The reduced cellular differential on a cone cell over $z$ can be
oriented as $d(ez)=z-e\,dz$. This follows by orienting the cone
coordinate first. Install the three horizontals in order $4,2,1$,
forget the previous column and install the two verticals. Denote this
operation by $\mathcal T$. Its chain version is $T$ in
[the calculation](graded-series.md). Indeed, for a set $H$ of chosen
horizontals the new cone coordinates come first in increasing order.
Moving them after $z$ changes the sign by $(-1)^{|H|\deg z}$ and gives
exactly the horizontal differential used there. Keep a vertical
coordinate first. A uniform degree translation is allowed with the
sign convention of §1 of the integral calculation.

**Comparison with matchings.** For an abstract simplicial complex $K$
containing the empty face, use the based space

$$
\mathcal S K = \Sigma^2 |S^0*K|,
$$

where the join is simplicial, one pole is the basepoint, and the two
outer suspensions are reduced. In particular $\mathcal S\{\varnothing\}$
is $S^2$. There is a cell of dimension $k+2$ for each face of size $k$.
Before the two reduced suspensions the empty face gives the other pole,
and a nonempty face gives its open simplex times the open suspension
interval. A subcomplex gives the corresponding based CW subcomplex.
For matching complexes label faces by the occupied active vertices.

When $K$ is enlarged to $K\cup(e*D)$ by adding an allowed matching edge
over its compatible subcomplex $D$, the suspended complex before the two
outer suspensions is

$$
|S^0*K|\ \cup_{|S^0*D|}\ |e*(S^0*D)|.
$$

Collapsing the arc from the cone vertex $e$ to the basepoint turns this
into the reduced mapping cone. The arc is a contractible subcomplex of the
simplicial join triangulation at each level containing the edge. Its
collapse is a homotopy equivalence there, and changes nothing at the
other levels. In the coarser CW structure described above the arc is
only half the cell for the face $\{e\}$. The quotient map is still
cellular, since the cell for $\{e\}\cup\sigma$ maps into the cone
on the closed suspended face of $\sigma$, of dimension at most that
of the original cell.
The quotient is a level equivalence, including when $D$ consists only
of the empty face. The two outer reduced suspensions commute with this
reduced cone construction. These comparisons are compatible with the
sublevels, so they can be iterated.

For the first column put a single two-sphere in label $7$, forbidding
all horizontals from a fictitious preceding column. Forgetting those bits
leaves precisely the empty-face sphere, now with label $0$. Adding the
two verticals gives the first genuine column. Thus
$\mathcal T^n(S^2_{\,7})$ and $\mathcal S M_n$ are related by a zigzag
of level equivalences for $n\ge1$. The comparison here concerns the
augmented empty face as well as nonempty faces.

## 3. Why each transition lifts

Use the names from (2) of the [chain proof](graded-series.md).
Realize every individual state, shifted up by at least two degrees, as
in §1. The states have degrees in $[0,2]$ before shifting. Those with
a degree-two generator have its label equal to $7$ and have zero
homology in degree zero on the whole complex. The others have width at
most one.

We must check the **entire right side** of each transition, before
splitting it into summands. The table records unshifted bounds, independent
of the common suspension. It includes each exceptional transition.

| Input | Bounds for output degrees | Additional check if width two |
|---|---|---|
| $J_7$ | $[0,1]$ | |
| $A_k$ | $[1,3]$ | all degree-three labels $7$, $H_1=0$ |
| $J_3$ | $[0,2]$ | all degree-two labels $7$, $H_0=0$ |
| $D$ | $[2,3]$ | |
| $E$ | $[0,2]$ | all degree-two labels $7$, $H_0=0$ |
| $G$ | $[1,3]$ | all degree-three labels $7$, $H_1=0$ |
| $B_k$ | $[1,3]$ | all degree-three labels $7$, $H_1=0$ |
| $C_k$ | $[1,2]$ | |

Reflection preserves every check. In each width-two row the homology
entry refers to the full mask. It follows directly from the individual
state homologies. For example the output on $B_k$ contains
$B_{k+1}[1]$ and shifted two-term complexes $C_0[2]$ and
$\overline C_0[2]$. The former has homology only in degree two and the
latter are acyclic. All their degree-three generators have the full
label, including the generators of the shifted two-term complexes.

Take the wedge $W$ of the indicated shifted output realizations, with
the common degree shift restored. Its chain complex is the right side
of (2). Let $Y$ be $\mathcal T$ applied to the input realization.
The chain calculation supplies a labelled chain homotopy equivalence
from $\widetilde C_*(W)$ to $\widetilde C_*(Y)$. In particular it gives
a homology isomorphism on each sublevel. By the table the realization
lemma applies with $d$ equal to the left endpoint plus the common shift.
It supplies a labelled level equivalence $W\to Y$. The potentially much
larger range of cell dimensions of $Y$ is allowed in that lemma.

Apply this argument to one state at a time. The column operation
preserves wedges and level equivalences, so by induction it yields a
wedge of state realizations for the suspended matching complex. We never
need a width bound for the total direct sum after many columns.

On forgetting labels, every state realization is a simply connected
finite complex whose reduced homology is either zero or free in a
single degree. Hurewicz followed by homological Whitehead identifies
each with a point or a wedge of spheres. For $n\ge1$ the space
$|S^0*M_n|$ is homotopy equivalent to the reduced suspension of $|M_n|$
by collapsing the interval over a chosen basepoint. Thus
$\Sigma^3|M_n|$ is a wedge of spheres with the shifted multiplicities of
the rank series.

## 4. Removing the suspensions

Lengths one and two give $S^0$ and $S^1\vee S^1$ by
[direct inspection](propagation.md#2-connectivity-and-spherical-generators).
For $n\ge3$, $M_n$ is simply connected by the elementary proof on the
same page. The rank series gives free homology and vanishing below
$n-1$. Successive Hurewicz isomorphisms therefore make $M_n$
$(n-2)$-connected.

A matching has at most $\lfloor 3n/2\rfloor$ edges. For every nonzero
reduced homology degree $i$ we have

$$
i\le\dim M_n\le \lfloor 3n/2\rfloor-1\le 2n-3.
$$

[Freudenthal suspension, Hatcher, Corollary 4.24](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369)
makes $\pi_i(M_n)\to\pi_{i+1}(\Sigma M_n)$ surjective in this range.
The next two suspensions are surjective in the shifted degrees since
connectivity rises by one at each suspension. Represent a homology basis
of the suspended space by its sphere summands and lift each map through
these surjections. By naturality of homology suspension the lifted spheres
give a homology basis of $M_n$. Their wedge map is a homotopy equivalence
by simple connectivity and homological Whitehead.

Finally, expanding $1/(Q_0-tR)$ in $t$ gives the stated multiplicities.
The factor $x^{10}$ of $R$ excludes $j>\lfloor n/10\rfloor$. Every
allowed $j$ occurs. In fact $P/Q_0$ has strictly positive coefficients
by $F(x,0)=1+xb+2x^2sU(x,0)$ and the nonnegative transition equations.
The series $R/Q_0$ has nonnegative coefficients and begins with
$2x^{10}$. Their product $(P/Q_0)(R/Q_0)^j$ has positive coefficient in
every degree at least $10j$, with leading coefficient $2^j$.
This also recovers the [support](support.md) and [top ranks](top-rank.md)
by a second proof. $\square$
