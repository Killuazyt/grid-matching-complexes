# All top classes of the four-row grids split off as spheres

**[PROOF-CANDIDATE, finite certificate]** Let $X_n=M(P_4\square P_n)$,
$d_n=\lfloor3n/2\rfloor-1$ and $r_n=\operatorname{rank}\widetilde
H_{d_n}(X_n;\mathbb Z)$. For every $n\ge1$,

$$
X_n\simeq \left(\bigvee^{r_n}S^{d_n}\right)\vee B_n,
\qquad \widetilde H_{d_n}(B_n;\mathbb Z)=0 .
$$

The ranks are given in the [even](four-row-top.md) and
[odd](four-row-odd.md) calculations. The even case has the explicit
[pattern spheres](four-row-splitting.md). For odd lengths two
small labelled discs supply the top generators left after the
two end splittings. We only realize maps **from** the indicated
summands. Their complementary chain complexes require no geometric
realization theorem.

As a consequence, using the [pair calculation](four-row-pairs.md),
$X_n$ is a wedge of spheres for every $1\le n\le15$ and also for
$n=17$, with ranks in the
[table](../../experiments/results/four-row-pair-ranks.csv). This
argument at $n=13$ is independent of the
[Steenrod-square calculation](four-row-sq2.md).

## 1. A disc with two labels

Use based CW complexes labelled by subsets of the four rows. The
basepoint lies in every sublevel. Write $Y(S)$ for the subcomplex of
cells whose labels are contained in $S$, with the basepoint. Maps
respect all sublevels. A chain map or homotopy respects labels if it
sends each generator to terms with labels contained in its own. Use
reduced cellular chains, and take all non-basepoint cells in dimensions
at least two.

Let $D_S[p]$ be a based $(p+1)$-disc with a point on its boundary as
basepoint, one $p$-cell of label $S$ on the boundary and the interior
cell of label $15$ (all rows). Orient these cells $x,y$ so that $dy=x$.
Write $J[p]$ for a single $p$-sphere of label $15$.

**Disc lemma.** Let $p\ge3$. If
$\widetilde H_i(Y)=0$ for $i<p$ and
$\widetilde H_i(Y(S))=0$ for $i<p-1$, every labelled chain map
from the chains of $D_S[p]$ to the cellular chains of $Y$ is induced
up to labelled chain homotopy by a based labelled cellular map.

First recall that for a simply connected CW complex with reduced
homology zero below degree $b\ge2$, Hurewicz is an isomorphism at $b$
and surjective at $b+1$. For the latter take a wedge of $b$-spheres
mapping onto $H_b$. When $H_b$ is free, use a basis to obtain an
isomorphism on $H_b$ and on $\pi_b$. Relative Hurewicz for the
mapping cylinder pair then lifts all degree $b+1$ classes. In general,
the same proof uses surjectivity on $\pi_b$ to obtain $b$-connectivity
of the pair. A relative homotopy class lifting an absolute homology
class has zero boundary since its boundary in $\pi_b$ of the wedge
has zero Hurewicz image. The map from degree $b+1$ homology to relative
homology is injective since the wedge has no homology in that degree.
See [Hatcher, Theorem 4.32](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375).

Let the prescribed images of $x,y$ be $a,b$ with $db=a$.
Represent the class of $a$ by a sphere in $Y(S)$ using this surjectivity
and cellular approximation. Its cellular image $a'$ satisfies
$a'-a=dh$ for a chain $h$ in $Y(S)$. The sphere is null in $Y$ since
its homology class vanishes there and Hurewicz is injective at $p$.
Extend over the disc and make the extension cellular relative to the
boundary. For its cellular image $b'$ the chain $b'-b-h$ is a cycle
in $Y$. Its negative homology class is represented by a sphere in
$Y$ by surjectivity at $p+1$. Add this sphere to the extension by a
pinch in the disc interior. The adjusted image $b''$ satisfies
$b''-b-h=dt$ in $Y$. The homotopy on chains sending $x$ to $h$ and
$y$ to $t$ respects the labels and gives the desired identity. $\square$

## 2. Operations on spaces and chains

Apply the [reduced-cone construction](homotopy-type.md) for each added
edge. Its domain is the subcomplex avoiding both endpoints. Each new
cell has its label enlarged by the new edge, and a forgotten bit is
erased. Denote by $T$ a whole four-row column, first the four horizontal
edges and then the three vertical ones. On chains the differential on
a cone generator is $d(ez)=z-e\,dz$. Chain homotopies lift by using
their negatives on the cone copies. Thus the chain operation preserves
labelled chain homotopy equivalences and direct sums. Translations are
understood up to the ordinary degree signs.

For two labelled objects $A,B$ let $G_h(A,B)$ insert $h$ ordinary
columns between their ends. Start with the smash product $A\wedge B$
with the two sets of label bits kept distinct. Add the new edges by
the same cone rule, including the edges from both ends into the gap.
For $h=0$ simply add the four direct crossings. Forget the final labels.
On chains this is the [pair construction](four-row-pairs.md) applied
to $T^h A$ and $B$. Indeed ordering the gap and seam edges, then the
left cells, then the right cells gives exactly the disjoint-label
tensor differential there. The operation preserves labelled chain
homotopies in both arguments.

For clarity, the result before any contractions is independent of the
order in which the new edges are introduced. For each matching $F$ of
these new edges take its cube $[0,1]^F$ times the part of the initial
space avoiding the old endpoints used by $F$. Identify a face at
coordinate zero with the corresponding part of the smaller cube for
$F$ minus that edge. Collapse each face at coordinate one and each
copy of the basepoint to the basepoint. These are precisely the
successive reduced cones, in any order, provided a bit is retained
until its last incidence. This description also shows that adding
columns to either factor first has the same effect as building those
columns in the gap. The identifications are natural for labelled maps
and correspond to the usual permutation signs on chains.

In particular $T^n J[2]$ models $\Sigma^3 X_n$ for $n\ge1$, and
$G_h(T^u J[2],T^v J[2])$ models $\Sigma^5 X_{u+h+v}$ when the length
is positive. Indeed the new-edge cubes with initial generator a point
apart from the basepoint model the unreduced suspension of the matching
complex. Normalize a nonzero coordinate vector by the sum of its
entries to obtain barycentric coordinates, and use the maximum entry
as suspension parameter. At parameter zero every cube meets the empty
face, and at parameter one the outer boundary is collapsed. Smashing
with the initial sphere or spheres gives the stated shifts. The blocked
initial endpoints forbid any fictitious exterior edges.

## 3. The short labelled summands

Write $J$ and $D_S$ for the unshifted chain models, with low
generator in size zero. In the [certificate](../../experiments/certificates/four-row-pairs.json)
these are state $0$ and the two states

$$
D_+=D_{12}=C_{10},\qquad D_-=D_3=C_{11},
$$

up to an orientation sign on the second generator. The labels $12$
and $3$ mean the lower and upper two rows respectively. A path of
length $u$ starts at a state and successively chooses summands in the
certified decompositions of $T$. Count repeated choices as distinct.
Its shift is the sum of the translations. The basis matrices and
the unit cancellations provide labelled chain maps in both directions
with composite homotopic to the identity on each chosen summand.
Distinct paths of the same length give separate direct summands
up to labelled chain equivalence.

The [short verifier](../../experiments/verification/check_four_row_top_spheres.py)
checks the following data, including the basis identities used to
produce them.

* Starting at $J$, one path returns first to $J$ after two steps
  with shift three, and one after four steps with shift six.
* At four steps, avoiding those returns, there are five copies of
  $D_+[5]$ and five of $D_-[5]$.
* At six steps, avoiding the two- and four-step returns and all
  branches just selected at step four, there are four copies each
  of $D_+[8]$ and $D_-[8]$.
* There is a summand $D_\pm[6]$ in $T^4 D_\pm$. Choose the paths
  $(10,24,41,19,10)$ and $(11,25,43,21,11)$ respectively.

The following table lists the nonzero integral homology sizes and
ranks before any common suspension. The last column restricts to
the low label of the source disc for the chosen sign. Superscripts
stand for ranks.

| Target | Source low size | Whole target | At low label |
|---|---:|---|---|
| $T^4J$ | 5 | $5^6,6^2$ | $5^6$ |
| $T^6J$ | 8 | $8^{82},9^3$ | $7^3,8^{11}$ |
| $T^4D_\pm$ | 6 | $6^{18}$ | $5^2,6^1$ |

In the first two rows the whole target is given by the integral
grid table. The remaining entries are computed by the same verifier
using the actual complexes and equal-label contractions. Each
sublevel is preserved by those contractions. After any common
shift of at least two, the disc lemma applies in all three rows.
Consequently the maps **into** each target from its indicated discs
are realized up to labelled chain homotopy. Only the source and
target of the composite path need a space model.

Similarly the two maps from translated $J$ into $T^2J,T^4J$ are
spherical by the [short-strip argument](four-row-short.md) at lengths
two and four. Their source label is full, so an ordinary sphere map
suffices. Finally the calculation for either sign gives

$$
H_k\bigl(G_3(D_\pm,D_\mp)\bigr)=
\begin{cases}
\mathbb Z^2&k=5,\\
\mathbb Z&k=6,\\
0&\text{otherwise}.
\end{cases}
$$

After shifting both input discs up by at least two, the corresponding
space is simply connected with its top one degree above its first
homology. The generator in shifted size six is therefore spherical
by §1.

~~~sh
python3 experiments/verification/check_four_row_top_spheres.py
~~~

## 4. The odd-length induction

Let $n=2m+1$, $a_m=r_n$. By the short-strip argument all top classes
are spherical for odd $n\le11$. Assume $n\ge13$ and the assertion for
smaller odd lengths. We first work in the fivefold suspension of $X_n$,
suppressing the common shift of four on size-graded chains.

Separate four columns at each end, and use the two first-return
summands from §3. At either end these give $T^2J[3]$ and $J[6]$ inside
$T^4J$. Thus the portion of top homology from the left returns has rank
$a_{m-1}+a_{m-2}$. The same is true on the right. These groups have
sphere representatives, since their sources are suspensions of smaller
odd strips and their maps are obtained by applying cone operations
and smash products to the realized return maps. The two end choices
are independent chain splittings on disjoint blocks. Their intersection
is the direct sum of the four combinations of returns at both ends,
of rank $a_{m-2}+2a_{m-3}+a_{m-4}$. The sum is therefore a direct
summand, leaving precisely

$$
a_m-2a_{m-1}-a_{m-2}+2a_{m-3}+a_{m-4}
=81-(-1)^m
\tag{1}
$$

top generators by the [odd-rank theorem](four-row-odd.md).

For the other generators take a left start of width $u\in\{4,6\}$,
a right start of width $v\in\{4,6\}$, and an integer $j\ge0$ with

$$
n=u+4j+3+v .
$$

Choose a left disc of either sign and a right disc of opposite sign.
Extend the left disc $j$ times by the four-step path of §3.
In detail, from an inclusion $D_\pm[s]\to T^w J$ use the composite

$$
D_\pm[s+6]\longrightarrow T^4D_\pm[s]
\longrightarrow T^{w+4}J,
$$

where the second map is $T^4$ of the previous inclusion. All required
maps are realized after restoring the common shift of two on each end.
Pair these two discs with a gap of three columns. For
$s(4)=5,s(6)=8$, the top class of this pairing is spherical and has
unshifted size

$$
s(u)+6j+s(v)+6=3m+1 .
$$

Its image is a primitive generator of a direct summand on chains
up to homotopy.

Here is a simultaneous directness check. In all these constructions
reserve the rightmost six columns. A right start of width four then
appears as the whole $T^2D_\mp[5]$ branch at width six, since two of
the gap columns can be built from the right. It has one remaining
gap column. A right start of width six appears as $D_\mp[8]$ and
still has three gap columns. These are disjoint choices in the
width-six chain decomposition by the exclusion in §3. For a fixed
right choice the equation for $n$ determines $u$ and $j$ uniquely
by reduction modulo four. The chosen left paths then have equal
length and are distinct summands. The gap operation preserves the
direct sums. All the selected branches avoid the two- and four-step
returns at both ends, so they also lie in the complement counted
in (1).

If $n\equiv1\pmod4$ the ordered pairs $(u,v)$ are $(4,6),(6,4)$,
giving $2(5\cdot4+4\cdot5)=80$ classes. If $n\equiv3\pmod4$, then
$n\ge15$ and the pairs $(4,4),(6,6)$ give $2(5^2+4^2)=82$.
These counts agree with (1). The top group is free, and the counted
classes give a full-rank direct summand. Thus they and the return
classes span the entire top group integrally.

To desuspend, put $l_n=\lfloor(4n+1)/3\rfloor$. The support proof gives
$(l_n-2)$-connectivity. Since $d_n\le2(l_n-2)$ for $n\ge13$, successive
suspensions are isomorphisms on the homotopy groups in question by
[Freudenthal, Hatcher Corollary 4.24](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369).
Hurewicz commutes with suspension. Therefore the original top classes
are spherical as well, completing the induction.

## 5. Splitting the spheres

For $n\ge13$ choose sphere representatives for a basis and write
$f:W\to X_n$ for their wedge. Put $d=d_n$ and let $D_f$ be the
mapping cylinder. The pair $(D_f,W)$ has zero integral homology in
degrees at least $d$ by the homology sequence, so its cohomology with
any coefficient group is zero in degrees above $d$. Since $W$ is
$(d-1)$-connected, the obstruction groups
$H^{i+1}(D_f,W;\pi_i W)$ vanish for all $i$. Thus the identity of
$W$ extends to $D_f$ by
[Hatcher, Corollary 4.73](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=426).
This provides a homotopy retraction $X_n\to W$.

Let $B_n$ be the homotopy cofiber. It has no top homology and is
$(l_n-2)$-connected, hence has a CW model with a point as its
$(l_n-2)$-skeleton. Combine the retraction with the cofiber map into
$W\times B_n$. All cells outside the wedge have dimension at least
$d+l_n-1>2n-1\ge\dim X_n$. By cellular approximation the map deforms
into $W\vee B_n$. It is a homology equivalence by the homology sequence
and the retraction, and therefore a homotopy equivalence between simply
connected CW complexes. The short lengths and even lengths already
have the required splittings.

At $n=13,14,15,17$ the complementary summand has free homology in
two consecutive dimensions by the integral table. The two-degree
argument in the short-strip proof applies to it, giving the stated
additional wedge decompositions. $\square$
