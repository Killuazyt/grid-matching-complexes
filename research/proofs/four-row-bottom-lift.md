# Splitting the whole bottom group for length one modulo three

**[PROVED, computer-assisted]** Write $X_n=M(P_4\square P_n)$.
For every $q\ge1$ we have
$$
X_{3q+1}\simeq\left(\bigvee^{b_{3q+1}} S^{4q}\right)\vee B_q,\qquad
\widetilde H_{4q}(B_q;\mathbb Z)=0,
$$
where $b_4=6$ and $b_{3q+1}=2q^2+2q+3$ for $q\ge2$.
The case $q=0$ is $X_1\simeq S^0$.

The [bottom-rank proof](four-row-bottom.md) computes the rank by a
54-state integral transfer. We realize its projection onto the bottom
homology by a stable map. One space represents an entire direct sum
of chain states. This avoids requiring splittings of spaces realizing
the individual states. The proof also supplies the bottom spheres
beyond those constructed by the [explicit block maps](four-row-bottom-spheres.md).

Together with the [top splitting](four-row-top-spheres.md) and
[integral calculation](four-row-pairs.md), this proves that $X_{16}$
and $X_{19}$ are wedges of spheres.

## 1. Maps out of a labelled cube

Use the based labelled CW complexes of the [top splitting](four-row-top-spheres.md).
Each cell has a label contained in the row set, and $Y(L)$ consists
of the basepoint and all cells whose labels are contained in $L$.
Maps and homotopies preserve every such subcomplex. Put
$$
Q_M Y=Y(M)\Big/\bigcup_{L\subsetneq M}Y(L)
$$
with the basepoint included in the denominator. Its reduced cellular
chains keep exactly the cells of label $M$ and the differential between
them. Write $Q_M$ for this operation on labelled chains as well.

For a set $M$ let $B(M)$ be $[0,1]^M$ with the facets at coordinate
one collapsed to the basepoint. The other cells have labels $L\subseteq M$
given by their nonzero coordinates, one cell in degree $|L|$ at
each $L$. For $M=\varnothing$ take $S^0$ with its non-basepoint
labelled by the empty set. Orient cells for the alternating deletion
boundary. The quotient $Q_M B(M)$ is $S^{|M|}$.

Suspending gives the new cells their old labels. Stable classes of
maps are the direct limit after common reduced suspensions. A negative
shift in a source or target is interpreted after enough common
suspensions to make every exponent nonnegative. Write $[\, ,\,]_\ell^s$
for these classes with labels respected throughout.

**Cube lemma.** Taking $Q_M$ gives a natural isomorphism
$$
[\Sigma^a B(M),Y]_\ell^s
\ \cong\ \pi^s_{a+|M|}(Q_M Y).
\tag{1}
$$
The corresponding map from labelled chain maps
$\widetilde C(B(M))[a]\to C$ modulo labelled chain homotopies to
$H_{a+|M|}(Q_M C)$ is also an isomorphism.

For (1) it suffices to work inside $Y(M)$. Use induction on $|M|$,
starting with the definition of stable homotopy at the empty set.
Fix $b\in M$ and put $R=M\setminus\{b\}$. Use two $R$-labelled targets
$Y^0=Y(R)$ and $Y^1=Y(M)$ with $b$ forgotten. Thus $Y^1(L)=Y(L\cup\{b\})$
for $L\subseteq R$. The cube $B(M)$ is the reduced cone on $B(R)$.
Its base has no $b$, and its cone interiors acquire $b$. A map from
$\Sigma^a B(M)$ consists of a labelled map on the base into $Y^0$ and
a labelled nullhomotopy in $Y^1$. This describes the homotopy fiber of
the inclusion-induced map of based labelled mapping spaces. Its exact
sequence gives, writing $E_i^j=[\Sigma^j B(R),Y^i]_\ell^s$,
$$
E_0^{a+1}\longrightarrow E_1^{a+1}\longrightarrow
[\Sigma^a B(M),Y]_\ell^s\longrightarrow E_0^a\longrightarrow E_1^a .
$$
One can take this sequence at each sufficiently large common
suspension, then pass to the limit.

Applying $Q_R$ to the base map and nullhomotopy compares this
sequence with the relative homotopy sequence of the CW pair
$(Q_R Y^1,Q_R Y^0)$ after common suspensions. Indeed $Q_R Y^0$
embeds as a subcomplex of $Q_R Y^1$ since the lower-label union in
$Y^1$ intersects $Y^0$ in its own lower-label union. The pair's quotient
is $Q_M Y$. In the stable limit its relative homotopy group in degree
$a+|R|+1$ maps isomorphically to the homotopy group of this quotient,
by [Hatcher, Proposition 4.28](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=373).
Both connectivities in that proposition grow at least linearly in
the common suspension count, and their sum eventually exceeds the
degree. The middle comparison followed by this quotient is exactly
the map in (1). The other four comparisons are isomorphisms by
induction, proving (1) by exactness.

For chains use the complex of label-preserving homomorphisms from
$\widetilde C(B(M))[a]$ to $C(M)$, with differential
$\partial f=d f-(-1)^{\deg f}f d$. Its degree zero homology gives
the maps modulo homotopy. Filter the target by adding one label at
a time in any inclusion-compatible order. These short exact sequences
split on graded generators, so the Hom complexes form exact sequences
as well. At a proper label $L\subsetneq M$, the source cells eligible
to map to that graded piece have labels $T$ with $L\subseteq T\subseteq M$.
Their quotient differential deletes elements outside $L$. This is a
shifted cube on $M\setminus L$ up to orientation signs, contractible
by insertion of a fixed element of this nonempty set. Its Hom complex
is contractible too. The only remaining graded piece is $M$, with just
the top source cell. This proves the chain assertion, with the stated
quotient map.

**Lifting consequence.** If $Q_M Y$ has zero reduced integral homology
below degree $p-1$, where $p=a+|M|$, any labelled chain map from the
shifted cube to $\widetilde C(Y)$ is realized up to labelled chain
homotopy by a stable labelled map. Indeed after further common
suspensions the quotient is simply connected and the relevant
Hurewicz map is surjective. This is the bottom or one-above-bottom
Hurewicz assertion in §1 of the top splitting. Apply (1) and the
chain assertion to that homology class. The comparison is the
ordinary Hurewicz map on the quotient sphere by naturality of
cellular homology. Maps can be made cellular by cellular approximation
on each cell in its own target sublevel, relative to its already
treated boundary. The same applies to homotopies. A finite wedge
of shifted cubes can be treated one summand at a time and all maps
suspended to a common level.

## 2. Horizontal rotation on spaces

Use the horizontal operation $H$ and column operation $T$ on spaces by
the reduced-cone rule of §2 of the top splitting. They realize the
corresponding chain operations and commute with common suspension.
Distinct horizontal rows commute by permuting cone coordinates. We need
the geometric equivalence
$$
H^3Y\simeq\Sigma^4Y .
\tag{2}
$$

For one bit let $L$ be the subcomplex avoiding that bit. Write $C_i$
for reduced cones distinguished by coordinate. Three steps give
$$
A=Y\cup C_1L,\qquad F=A\cup C_2Y,\qquad E=F\cup C_3A,
$$
where the new bit occurs only in the cone interiors of $C_3A$.
Define $E\to\Sigma Y$ by collapsing $Y\cup C_2Y$, sending $C_1 L$
and $C_3Y$ to the corresponding suspended points with the same
cone coordinate, and sending $(l,u,v)$ in $C_3 C_1 L$ to the
suspension point $(l,\max(u,v))$. These formulas agree on the common
faces and respect all labels. The cellular map induces exactly the
one-bit chain projection in §2 of the bottom-rank proof, in the same
cone orientations. Thus it is a homology equivalence at every sublevel.

After a common suspension making the sublevels simply connected it is
a homotopy equivalence there by Whitehead. A labelled right inverse
up to labelled homotopy follows directly. In the mapping cylinder,
the pair with the source has zero relative homotopy groups at every
sublevel. Homotope the inclusion of the target into the source
subcomplex, inductively over its cells. On a cell of label $L'$ use
only the cylinder at level $L'$. The boundary homotopy has already
been chosen at this or smaller labels. Extend it over the cell by
the homotopy extension property, then deform the resulting disc into
the source relative to its boundary by the relative homotopy
vanishing. Equivalently, the homotopy extension property makes the
sublevel homotopy equivalence of this CW pair a strong deformation
retraction. Reparametrize with a stationary interval on the treated
skeleton at each stage. Composing with the cylinder projection gives
the required right inverse and homotopy. Its cellular chains are a
chain homotopy inverse since the projection already has one. Repeating
on the four bits gives (2) in the stable sense required here.

## 3. Realizing a lower truncation

Write $D$ for the algebraic dual of the bottom-rank proof, negating
sizes, transposing the differential and complementing labels. Suppose
a labelled chain complex $C$ is represented up to labelled chain
homotopy equivalence by the cellular chains of a based labelled
space $Y$, allowing an overall shift. A truncation starts with
$Z=D(H^2 C)[4]$. Its dual $U=DZ$ is represented by
$\Sigma^{-4}H^2Y$. Equation (2) provides the forward map
$Y\to\Sigma^{-4}H^3Y$ inducing the required equivalence $C\to H(U)$.

At mask $S$ the algebraic step uses a map $f:Z\to K$ into a direct
sum of $K_S[d]$, replacing $Z$ by its mapping fiber. Dualizing gives
the **ordinary mapping cone** of
$$
Df:DK\longrightarrow U.
$$
Indeed the transpose of the fiber differential on $Z\oplus K[-1]$
has diagonal blocks $d_U,-d_{DK}$ and upper right block $Df$.
The forward map $U\to U'$ is the inclusion into this cone.

For $M=S^c$ the source $D(K_S[d])$ is the chain complex of
$B(M)[-d-|M|]$. A cell originally indexed by $V\subseteq M$ now has
label $L=M\setminus V$ and degree $-d-|V|$. On deleting $b\in L$
the transpose coefficient is $(-1)^{|\{c\in V:c<b\}|}$.
Multiplying each dual cell at $L$ by
$$
\prod_{b\in L}(-1)^{|\{c\in M:c<b\}|}
$$
changes this to the alternating deletion coefficient on $L$.
The top degree of the source cube is therefore $-d$.

Suppose that immediately before this step $Q_M U$ has no homology
below $-d-1$ for each selected $d$. Transport the chain map $Df$
to the current space model and use the lifting consequence of §1.
Attach its reduced mapping cone, giving each cone cell the label of
its source cell. The resulting space models $U'$ and the inclusion
models the required forward map. To see the compatibility under
changing chain models, homotopic maps have isomorphic cones by
adding the signed homotopy in the off-diagonal block. Composing the
map with a labelled target equivalence gives a cone equivalence.
Indeed applying labelled Hom from any fixed complex to the two
cones gives a homology isomorphism by their graded-split exact
sequences and the target equivalence. In degree zero, testing with
the two cones themselves gives a labelled homotopy inverse.
These comparisons agree with the maps from the targets. Unit
cancellations in the algebraic calculation also preserve the labelled
chain equivalence.

After all masks apply $H$ to these inclusions, obtaining the map from
$H(U)$ to the model of the truncated complex. Together with (2) this
realizes the whole forward truncation, and therefore the isomorphisms
on the required line after any remaining number of columns, by §4 of
the bottom-rank proof. Only the dual chain complexes $U$ were modeled
by spaces. No topological duality functor is required.

## 4. A finite simultaneous dimension check

After $n$ columns the global target weight is $t_n=1-4n$. The state
graph of the bottom-rank check stores states $(C_i,t_i)$ normalized
by translating the minimum size to zero. Every occurrence of state
$i$ at step $n$ therefore has shift
$$
s_i=(t_i-t_n)/3.
$$
The shift is determined even if the state occurs with multiplicity.
All states present at this step are treated together. In particular
we apply the operations of §3 to their direct sum, using the direct
sum of the prescribed maps at each mask. The preceding algebraic
splittings and normalizations supply chain identifications only.

For each state, start the next transition with
$Z_i=D(H^2(T C_i))[4]$. Immediately before mask $S$, inspect the
sizes $j$ of **all** cells of label $S$ in the current $Z_i$, and
the sizes $d$ of those selected for the fiber operation with target
$t_i-4$. At the global shift these become $j-s_i$ and $d-s_i$.
Thus the dual quotient $Q_{S^c}U$ has an algebraic model with
generator degrees $s_i-j$, and the source cubes have top degrees
$s_i-d$. It suffices that
$$
\max_{i,j}(3j-t_i)\ \le\ \min_{i,d}(3d-t_i)+3
\tag{3}
$$
whenever some cell is selected. Here both extrema range over
**all** states at this step, even if a state contributing to the
maximum has no selected cells. In fact (3) makes the lowest model
degree at least the highest source top degree minus one.
The labelled equivalences preserve quotient homology, which is all
the lifting consequence requires.

The [checker](../../experiments/verification/check_four_row_bottom_lift.py)
iterates the set of present states by taking the union of their
successors, starting with just the initial state. It also records
$n\bmod 3$ and checks the integrality of each $s_i$. This pair of
residue and set first repeats at $n=28$, repeating $n=22$.
Over the 28 transitions there are 217 masks with some selection.
The difference of the extrema in (3) is zero in 35 cases and three
in 182 cases. The same check verifies that whenever $n\equiv1\bmod3$,
all terminal homology of every current state is at sizes $k$
satisfying $3k+t_i=0$. The terminal calculation forgets the labels
and checks zero differential after integral unit cancellations.
All these tests are independent of the multiplicities.

~~~sh
python3 experiments/verification/check_four_row_bottom.py
python3 experiments/verification/check_four_row_bottom_lift.py
~~~

## 5. Projection and splitting

Fix $n=3q+1$. Start with the sphere of label $15$ and size zero
interpreted with a common suspension. Build each of the $n$ columns
by $T$, following each by the truncation of §3. At stage $j$ this
gives a stable map from the untruncated $j$-column model to the
current space, by applying $T$ to the previous map and composing
with the new truncation. After any remaining $n-j$ columns the maps
induce isomorphisms on the desired size by the bottom-rank proof.
Each construction is finite for fixed $n$, so all maps can be taken
at a sufficiently large common suspension.

At the last step the target has free homology concentrated at
unshifted size $4q+1$, by §4 and the rank proof. After common
suspensions the target is simply connected, hence equivalent to
a wedge of spheres by Hurewicz and Whitehead. The untruncated model
before the common suspension represents the suspension of $X_n$
as explained in §2 of the top splitting. We obtain a stable map
$$
X_n\longrightarrow W=\bigvee^{b_n} S^{d},\qquad d=4q,
$$
inducing an integral isomorphism in degree $d$.

For $q\ge1$ this map desuspends to a map $g:X_n\to W$. Indeed
$\dim X_n\le 6q+1\le 2d-1$, whereas $W\to\Omega\Sigma W$
is $(2d-1)$-connected by
[Freudenthal, Hatcher Corollary 4.24](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369).
Thus any map from $X_n$ to $\Omega\Sigma W$ lifts up to homotopy
through $W$, by deforming one cell at a time in the mapping cylinder.
The inequality persists under further suspensions, giving the
asserted desuspension by adjunction.

By the [connectivity bound](four-row-support.md), $X_n$ is
$(d-1)$-connected. Choose $f:W\to X_n$ representing the inverse on
$H_d$ by Hurewicz. Its homotopy cofiber $B_q$ is $(d-1)$-connected
with zero degree $d$ homology. Take a CW model of $B_q$ with a point
as its $(d-1)$-skeleton. Combining $g$ with the cofiber map gives
a map into $W\times B_q$. Every cell outside the wedge has dimension
at least $2d>\dim X_n$. Cellular approximation deforms the map into
the wedge, where it induces an integral homology isomorphism by the
cofiber sequence. Whitehead now proves the splitting.

At $n=16,19$ first split off the top spheres. Take their complement
in the cofiber model of §5 of the top splitting. This has dimension
at most $2n-1$, since the top cells coned off have dimension
$\lfloor3n/2\rfloor-1$. The map $g$ restricted along its wedge
inclusion still induces an isomorphism at the bottom. Apply the
preceding product argument to this complement. The remaining
homology is free in two adjacent degrees by the integral table.
The [two-degree argument](four-row-short.md) gives the remaining
sphere wedge. $\square$
