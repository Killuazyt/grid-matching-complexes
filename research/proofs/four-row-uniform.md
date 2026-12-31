# Rationality and bounded torsion at every fixed four-row deficit

**[PROVED, computer-assisted]** Let
$X_n=M(P_4\square P_n)$, and use size $k$ for simplicial dimension
$k-1$. Fix an integer $d\ge0$. At length $n$ take
$$
 k=(3n-d)/2
$$
and set all multiplicities to zero if $k$ is nonintegral.

**Theorem.** Each of the following sequences in $n\ge1$ has a rational
ordinary generating function.

* The dimension of $\widetilde H_{k-1}(X_n;F)$ for any fixed field $F$.
* The free rank of $\widetilde H_{k-1}(X_n;\mathbb Z)$ and the
  multiplicity of each primary cyclic group $\mathbb Z/p^a$ in it.

For fixed $d$ only finitely many primary cyclic groups occur over
**all** lengths. In particular there is an integer $N_d\ge1$
annihilating the torsion in all these groups. The same assertions
apply with any two fixed finite labelled chain complexes at the ends,
allowing also negative fixed deficits. The proof gives finite
algorithms. Their size bounds are large and we do not claim
torsion-freeness at arbitrary deficit.

We separate some direct summands in a block with both ends labelled.
Each such summand is an exterior tensor product, so a cut through
it separates the chain calculation into two independent factors.
The main issue is to bound a long string of the complementary
summands. A weighted graph of 298 chain complexes, and four short
calculations with two labelled ends, give this bound.

## 1. Labels, blocks and series

Use finite free integral chain complexes on homogeneous labelled
bases as in the [pair calculation](four-row-pairs.md). Labels are
subsets of four rows at each exposed end, written as bit masks.
Differentials, maps and homotopies may only decrease each label.
Write $A[s]$ for an upward shift by $s$. We leave the differential
unchanged, which amounts to a choice of orientations. Write
$\boxtimes$ for the tensor product with separate labels, using the
usual sign in its differential. All displayed chain splittings are
up to labelled chain homotopy equivalence.

Write $*$ for gluing two facing ends by the four horizontal edges.
Other labels stay in force. This operation preserves direct sums,
homotopies, equivalences and mapping cones. Indeed install the edges
one by one by coning on the subcomplex avoiding the two required
bits, then forget the used end labels. A labelled map or homotopy
respects each such subcomplex. Alternatively one can take the
[full-union quotient](../lemmas/union-seam.md) on the facing labels.
The operations on separate seams associate up to the standard
permutation signs. A gluing with $U\boxtimes V$ gives the identity
$$
 A*(U\boxtimes V)*B=(A*U)\otimes(V*B).
 \tag{1}
$$

For $m\ge2$ let $B_m$ be the chains of an ordinary block with both
outer columns labelled by occupied rows. The block has width $m$. Thus
$B_a*B_b\simeq B_{a+b}$ for $a,b\ge2$. Write $T$ for adjoining one
ordinary column, so $T^mA=A*B_m$ for $m\ge2$. A factor of length
zero is simply omitted. A one-column ordinary gap, including the
notation $A*B_1*B$, always means using the actual column operation
$T$ on an adjacent end and then gluing. Both sides of that single
column must use the same physical vertices. Let $G_h(A,B)=(T^h A)*B$, with $G_0(A,B)=A*B$.
The full-label generator $J$ of size zero gives the ordinary
augmented chain complex of $X_n$ as $G_n(J,J)$. Work first over an
arbitrary field and use size-graded homology dimensions, ordered
coefficientwise. An inequality of such series with one end exposed
will always be used after gluing **any** continuation on that end.
No positivity of Euler characteristics is assumed.

Use the five roots $J,D_+,D_-,E_+,E_-$ of
[the even calculation, §1](four-row-even-second.md), with identifiers
$0,10,11,34,35$. In the present proof give them weights
$$
 t(J)=-1,\qquad t(D_\pm)=1,\qquad t(E_\pm)=0.
 \tag{2}
$$
Write $C=C_2$ for the 18-generator state of the pair calculation.
Its basic identities and one pairing are
$$
 T^2J\simeq J[3]\oplus C[1],\qquad
 T^2 C\simeq J[5]\oplus C',\qquad
 \dim H_5(G_2(J,C))\ge1.
 \tag{3}
$$
The last inequality follows from $\dim H_4(C*C)=1$ on applying the
first identity. The verifier checks these facts in the integral
pair certificate.

## 2. An integral comparison for recognizing exterior tensor products

For a labelled model $U$ with a distinguished size-zero generator
$u_0$, suppose its differential strictly decreases labels and all
its labelled chain endomorphisms are scalars. We use this for
$J,D_\pm,E_\pm$ and their exterior products. In each case all basis
elements of a given size have mutually incomparable labels.
Consequently a chain endomorphism is diagonal, and the connected
differential graph forces all diagonal coefficients equal. For an
exterior product the same assertions hold since comparability in
each factor requires weakly ordered sizes there and the total sizes
are equal. Take the first generator in the certificate for each
marker, and the product marker for a product.

For another labelled complex $A$, use the graded dual $U^\vee$
with sizes negated and differential the transpose. In
$U^\vee\otimes A$ with basis $(u^\vee,x)$ take

* the subcomplex $I$ with $\lambda(x)\subseteq\lambda(u)$,
* the quotient $O$ retaining $\lambda(x)\supseteq\lambda(u)$.

All these tests apply separately to both labels if there are two.
There is a chain map $f:I\to O$ retaining just the coordinates
$u=u_0$, $\lambda(x)=\lambda(u_0)$ and setting all others to zero.
The differential in the first factor strictly increases the original
label of $u$, and the differential in the second only decreases
the label of $x$. Thus the equality-label part is affected only by
the differential preserving that second label.

Cycles of $I$ of size $a$ give labelled chain maps $U[a]\to A$.
Cocycles of $O$ of size $a$ give labelled chain maps $A\to U[a]$.
Here are the signs. For a cycle with components $z_u$ in $A$,
the equation at $u$ of size $r$ is
$$
 dz_u=(-1)^{r+1}\sum_v (d_U)_{v,u}z_v.
$$
Thus send $u$ to $(-1)^{r(r-1)/2}z_u$.
For a cocycle with coefficients $w_{ux}$ the equation is
$$
 w_{u,dx}=(-1)^{r+1}\sum_v(d_U)_{u,v}w_{vx}.
$$
Thus the coefficient of $u$ in the image of $x$ is
$(-1)^{r(r+1)/2}w_{ux}$. The cycle compares sizes $r$ and $r-1$,
and the cocycle compares $r$ and $r+1$. Both signs at the marker
are positive. The scalar of their
composite on $U[a]$ is the cocycle evaluated on $f(z)$ by taking
the marker coordinate.

Consequently if the comparison $H_a(I)\to H_a(O)$ admits a block
of $q$ integral unit pivots, with both homology groups free, then
$U[a]^q$ splits off $A$. Choose $q$ cycles and $q$ cocycles with
matrix of evaluations the identity. The corresponding maps split
the indicated copies simultaneously. The cone on the inclusion
gives a finite labelled complement. For clarity, a strict section
and retraction split a complex into the section and the kernel,
and projection from the cone onto the kernel is a homotopy
equivalence. One may retain the cone itself to have a free
labelled basis for the complement.

### Computing the comparison on short blocks

For $A=B_m$ and $U=U_1\boxtimes U_2$, one may perform the two
comparisons separately. The tensor signs agree by the ordinary
graded permutations, and the composite keeps exactly the product
marker. At each outer end form the cone $O\oplus I[1]$, with the
negative differential on the shifted input and off-diagonal $f$.
Keep a bit indicating the input. Both bits may only decrease.
A comparison at the first end commutes with all subsequent column
operations at the other end. To begin it, use two columns, so that
future crossings never change the tested label. Thus one may form
two halves, compare at the two outside ends, then glue the halves
at their inside ends.

Use unit cancellation preserving both remaining bits. At termination
the verifier checks that the differential within each corner of the
square is zero. Therefore the four corners are free homology groups
of the original corners. The differential parts dropping just one
bit induce the original edge maps on this homology, up to the cone
signs. Indeed, restrict to a two-corner interval by a subquotient.
The edge map is the connecting map of the resulting two-step
filtration. Labelled cancellation induces equivalences on the
subquotient and on its two pieces. Composing along one path from
the double input to the double output now gives the desired map.
Use source size $a+2$, since both cones shift the inputs. Reordering
the tensor factors and cone suspensions can only change the overall
degree sign or basis orientations. The possible differential dropping
both bits does not enter either edge map.

The [verifier](../../experiments/verification/check_four_row_uniform.py)
checks these four rows. The two right columns give the shift $a$ and
the number $q$ of integral pivots.

| Width | Left | Right | Shift | Copies |
|---:|---|---|---:|---:|
| 8 | $J$ | $J$ | 12 | 5 |
| 10 | $J$ | $J$ | 15 | 8 |
| 9 | $D_+$ | $D_-$ | 12 | 1 |
| 10 | $E_+$ | $E_-$ | 14 | 1 |

Reflection exchanging columns gives the reversed ordered pairs as
well. For each of the last two widths both orders of its indicated
pair can be taken simultaneously. A map between the two orders is
zero. This follows for all cells except the top cell by the
incomparable low labels on the two sides. The nonzero differential
of the top cell then forces its image to vanish.

## 3. Three complementary blocks

For $D,E$ remove the summands
$$
 \Pi_D=(D_+\boxtimes D_-\oplus D_-\boxtimes D_+)[12]
 \quad\text{from } B_9,\qquad
 \Pi_E=(E_+\boxtimes E_-\oplus E_-\boxtimes E_+)[14]
 \quad\text{from } B_{10}.
$$
For $J$ we remove the following from $B_{12}$.
$$
\begin{aligned}
 \Pi_J={}&(J\boxtimes J)[18]^{\oplus13}
 \oplus(J\boxtimes C)[16]^{\oplus8}\\
 &{}\oplus(C\boxtimes J)[16]^{\oplus8}
 \oplus(C\boxtimes C)[14]^{\oplus5}.
\end{aligned}
\tag{4}
$$
Here and below the superscript applies to the whole shifted term.

To check simultaneous splitting, two split families can be combined
when all maps from the second to the first vanish. The matrix of
the combined projections after the combined sections is then
triangular with identity diagonal and is invertible. This works also
in the labelled chain homotopy category. The cone of a split
inclusion supplies a complement there, by the split triangle
identity. Explicitly the retraction and quotient map together
give an equivalence onto the summand plus the cone, as follows
by applying the exact sequence of maps from any test object.

At width ten take $(J\boxtimes J)[15]^{\oplus8}$ from the table and
$(J\boxtimes C)[13]^{\oplus5}$ from width eight by applying $T^2$
on the right and using (3). The latter has no maps to the former,
since the only full-label cell of $C$ has size three. Extend these
two families two more columns on the right. By (3) this gives the
first line of (4). Instead extending on the left gives its second
line, along with other terms.

There are no maps from the second line of (4) to the first. The
left input must be the full-label cell of $C$, of size three.
For target $J\boxtimes J$ the right label must also be full, and
the sizes do not match. For target $(J\boxtimes C)[16]$ the
$C\boxtimes C$ input would require a label-decreasing map increasing
the second size by one. There is no such basis pair. For the
$C\boxtimes J$ input only the size-three cell can occur on the right
in the target. Its nonzero differential rules this out, since all
lower cells of the input map to zero. These elementary properties
of $C$ are checked in the verifier.

Write $R_J,R_D,R_E$ for the respective complements. Thus
$B_{\ell}\simeq R_i\oplus\Pi_i$ at lengths $\ell=12,9,10$,
respectively. The three decompositions are used in separate blocks.

## 4. A finite upper bound with four recurrent components

We now describe an upper bound for the ordinary column operation.
It uses a directed graph. Each vertex $i$ has a finite labelled
chain complex $A_i$ and an integer weight $t_i$. An edge to $j$
has length $h$, multiplicity, and shift $s$. Its loss is
$$
 e=t_i+3h-2s-t_j.
 \tag{5}
$$
For any continuation $Y$ and $m\ge10$ the homology dimensions of
$A_i*B_m*Y$ are bounded above by the sum, with multiplicities, for
$$
 (A_j*B_{m-h}*Y)[s]
 \tag{6}
$$
over the outgoing edges. A term can be absent if its complex is
contractible. The weights (2) apply at the five roots.

### The cube operations

Let $K_M$ be the Koszul cube with one generator of size $|U|$ and
label $M\cup U$ for each $U$ disjoint from $M$. Use the alternating
deletion differential. Give this state weight
$$
 t_M=B(W_M)+2(4-|M|),
$$
using the fixed integer table $B$ of the [odd top calculation](four-row-odd.md).
Here $W_M$ keeps the bits of $M$ and deletes the others. Only
the numerical values of the table are needed for the present graph.

To process an object $A$ with weight $t$, visit the masks $M$ in
increasing order. At a mask take all basis elements $x$ of that
label with
$$
 2|x|+t_M<t.
$$
Project to the corresponding copies $K_M[|x|]$ and continue with
the mapping fiber. Use the explicit construction of
[the bottom calculation](four-row-bottom.md). Its chain map sends
each selected element to its cube bottom. On strict superlabels
one fills the already determined image of a boundary in that cube,
using the least extra bit. The verifier checks the map by checking
that the fiber differential squares to zero. In particular any
unhandled same-label incidence that invalidated the map would fail
this test. The fiber is reduced by integral unit cancellations.
For each selected element record the cube with its shift. It has
strictly positive loss relative to $t$. The homology exact sequence
bounds the original object by the fiber plus these shifted cubes
after any continuation. No discarded term is assumed acyclic.

After the final mask, split into connected components of the
differential graph. A component shifted down by $s$ receives weight
$t-2s$. The verifier also tries seven explicit section-retraction
pairs on these components to split off roots of the matching
weight. For a proposed root $A_j$ the required shift is
$(t-t_j)/2$ using the component weight. Check both chain maps,
both labellings and their composite before each use. Use the
cone of the section for the complement. Keep the remaining
components with their adjusted weights. All these terms have
zero further loss.

### Edges and finite checks

Start with the five roots and sixteen cubes. For each nonroot use
one column, then the operations above at weight $t_i+3$. For a root
use the exact first returns and remaining branches of
[the even calculation, §2](four-row-even-second.md). These consume
at most ten columns. A visit to state 1 after at least two steps
is charged one column less, since state 1 already models $T J$.
Include the extra disc return there, and keep the other disc
branches at their actual lengths. A return goes directly to a root.
On a branch of length $h$ and shift $s$ that has not returned,
apply the cube operations to its residual object at weight
$t_i+3h-2s$. This proves (6) with the specified shifts via (5).
It is harmless if two states represent isomorphic complexes.

The finite checks give the following facts.

1. There are 298 states with at most 1,161 generators per state.
   Each edge has $1\le h\le10$ and $e\ge0$.
2. Among the edges with zero loss, the only edges internal to a
   recurrent component are
   $$
   \begin{array}{c|c|c}
   \text{source}&\text{destination}&h\\ \hline
   J&J&2,\ 4\\
   D_\pm&D_\pm&4\\
   E_\pm&E_\mp&2.
   \end{array}
   \tag{7}
   $$
   Each has multiplicity one and shift $3h/2$. They are genuine
   first returns, already present with just $h$ columns available.
   We call them the pure edges.
3. Contract the two $E$ states into one vertex and remove (7).
   The remaining zero-loss graph is acyclic, with maximum total
   path length 43, counting lengths $h$.

The verifier checks (7) both in the graph and in the actual
first-return lists, so that no residual estimate supplies any
of its copies. In particular the two pure edges from $J$ can
be taken simultaneously before an arbitrary continuation when
four columns are available. The same holds for the single pure
edge at each other root once its length is available. The exact
root cut then bounds the complementary branch by all the other
edges when at least ten ordinary columns are available. These
assertions follow directly by taking the stated first returns in
the certified decomposition. Equivalently, use the full cut and
subtract the homology dimensions of just those exact summands.

## 5. A uniform drop for a string of complements

Set
$$
 W=R_J*B_{10}*R_D*B_{10}*R_E*B_{10}.
 \tag{8}
$$
The length is $61$. We claim that for **any fixed** finite
labelled ends $A,B$ there are $\epsilon>0$ and a finite constant
$C_{A,B}$ such that over every field,
$$
 H_k(A*W^{*r}*B)\ne0
 \quad\Longrightarrow\quad
 2k\le 183r-\epsilon r+C_{A,B}.
 \tag{9}
$$
Positive powers mean repeated gluing. All constants can be taken
independent of the field.

First suppose $A$ is a graph state. In (8) a complementary block
can always be replaced by its entire ordinary block in an upper
bound. On encountering the appropriate pure edges we can do
better by subtracting the split terms (1). We give the precise
rule, keeping all later complementary blocks intact.

### Passing one complementary block

Mark the start and end of an occurrence of $R_i$. Distances count
columns. Suppose the current state is in the corresponding
component (7), and the distance $b$ to the start is one of
$$
 (i,b)=(J,0),\ (J,2),\ (D,3),\ (E,2).
 \tag{10}
$$
Ordinary columns precede the block from the current state and at
least ten ordinary columns follow it. Temporarily use the entire
ordinary block. Expand (6), taking each branch only until either
it first uses a nonpure edge, or it reaches or passes the block end
via pure edges. The final expansion on each branch is legitimate
since it starts strictly before the block end. For all terms retain
the unused part of the ordinary columns and the same later
continuation.

For $D$ the distance to the end is twelve and there is exactly
one all-pure path, with shift eighteen to the same root. The
summand $\Pi_D$ already supplies this term since
$H_6(G_3(D_\pm,D_\mp))$ has rank one, and $6+12=18$.
For $E$ the distance is also twelve and the sign changes six
times. Use the rank one of $H_4(G_2(E_\pm,E_\mp))$ and
$4+14=18$.

For $J$, let $m=b+12$ and denote by $f_a$ the number of
compositions of $a$ into ones and twos. The numbers of all-pure
paths ending exactly at $m$ and crossing it to $m+2$ are
$f_{m/2}$ and $f_{m/2-1}$. To cross the end, the final edge of
length four starts at $m-2$. The corresponding root terms have
shifts $3m/2$ and $3m/2+3$ respectively, with the crossing terms
using two additional ordinary columns.

At $b=0$, the first line of (4) supplies 13 copies of $J[18]$
and eight of $C[16]$. At $b=2$, the contributions of the first
and second lines, using $H_3(G_2(J,J))$ and (3), supply $13+8=21$
copies of $J[21]$ and $8+5=13$ of $C[19]$. In both cases these are
$$
 J[3m/2]^{\oplus f_{m/2}}\quad\text{and}\quad
 C[3m/2-2]^{\oplus f_{m/2-1}}.
$$
The first covers all exact endings. Applying $T^2$ to each $C$
term supplies $J[3m/2+3]$ by (3), covering all crossings.

Thus in all cases (10) the homology dimensions from $\Pi_i$
dominate **the sum of the pure-path terms** in the ordinary upper
bound, for every subsequent continuation. Subtract these terms.
For $R_i$ the bound consisting of just the other paths is valid,
since the decomposition $B_\ell\simeq R_i\oplus\Pi_i$ is exact.
In particular every retained path leaves its pure run strictly
before the block end. This argument uses only dimensions over
the field. It needs no identification of the maps of the two
decompositions.

### Applying the rule along a path

Here are details ensuring the finite horizon of a root cut never
causes a missed subtraction. Keep the next complementary block
marked until reaching it, replacing an earlier block by ordinary
columns once its upper bound has been taken. At distance at least
ten use (6) for one step. When closer than ten, apply (10) if
possible. If the state is in the matching component and $b$ is
larger, follow the pure edges separately whenever they all fit
in the $b$ preceding columns. This requires $b\ge4$ for $J,D$
or $b\ge2$ for $E$. Their exact summands retain $R_i$ as part of
the continuation. For the complement of these summands, bound
$R_i$ by its ordinary block and apply just the other edges of (6).
This is legitimate by the last paragraph of §4. In all remaining
cases one may replace $R_i$ by ordinary columns and proceed. Each
such replacement is on the branch then under consideration.
Stop with at most ten ordinary columns at the very end.

Suppose a path has a contiguous run of pure edges of total length
at least 400. Its component is fixed. For $J$ or $E$, take an
occurrence of the corresponding block whose start has the same
parity as the vertices of the run. For $D$ take a start congruent
to their positions plus three modulo four. Such a start can be
chosen at distance at least 40 from either boundary of the run,
since the starts are 61 columns apart and $61\equiv1\bmod4$.
The block cannot have been replaced before the run. Ordinary
replacement is considered only within ten columns of it, and
a preceding complementary block has a ten-column buffer.
For $J$, the pure steps of lengths two and four must first reach
distance two or zero. For $D$ the steps of length four reach
distance three. For $E$ the steps of length two reach distance
two. In each case the rule (10) applies, contradicting the pure
run through this block.

By (7) and acyclicity a zero-loss path visits at most four
recurrent components, each at most once. Hence its length is
bounded by $4\cdot400+43$. Every edge of positive loss has
length at most ten and costs at least one. Formula (5) now
telescopes. The final weights and the sizes of the terminal
complexes with at most ten ordinary columns and fixed end $B$
are bounded. This proves (9) for graph states, for example with
$\epsilon=61/1653$.

Finally, every fixed $A$ is bounded by a finite sum of shifted
cube states after any continuation. One can first filter by
generators in increasing size, reducing the assertion to single
generators of label $M$. Such a generator is the bottom subcomplex
of the corresponding shifted $K_M$. Its quotient consists of
generators with labels strictly larger than $M$. The long exact
sequence bounds the bottom subcomplex by the cube and the
desuspension of the quotient. Induct by reverse inclusion of labels.
All these filtrations are split on graded labelled groups, and
gluing preserves their exact sequences. This proves (9) in general.

## 6. Rational series and integer multiplicities

Expand a 61-column block according to the **first** occurrence of a
summand $\Pi_i$ in (8), with entire ordinary blocks thereafter.
Use (1). We obtain a finite integral splitting
$$
 B_{61}\simeq W\oplus\bigoplus_{\alpha}
                  (U_\alpha\boxtimes V_\alpha)[s_\alpha].
 \tag{11}
$$
For example, for an occurrence at the disc block the part on its
left is $R_J*B_{10}$ glued to the left end of the selected disc
pair. On its right all later columns are ordinary. Multiplicities
in the finite list are retained.

Fix a residue $0\le b<61$ and take $n=61m+b$, with $b$ ordinary
columns put at the right, giving a fixed terminal end $B'$.
We first compute over a field. A sequence of choices in (11) can
be read from left to right. By (1) each chosen exterior product
closes one tensor factor and starts the next. The starting state
is $A$, subsequent states are $V_\alpha$, and there is a final
sink. The edges have the following data, with $r\ge0$.

| From $S$ to | Complex for the edge | Length $l$ |
|---|---|---:|
| $V_\alpha$ | $(S*W^{*r}*U_\alpha)[s_\alpha]$ | $61(r+1)$ |
| sink | $S*W^{*r}*B'$ | $61r+b$ |

Use one edge of weight $w=3l-2j$ for each nonzero homology size
$j$ of the indicated complex, with multiplicity the Betti number.
A path to the sink contributes the product of multiplicities.
The length and weight add along the path, by the Künneth formula
over the field. This counts every summand exactly, including the
choice with no exterior product.

By (9), for all these edges
$$
 w\ge\epsilon r-c
 \tag{12}
$$
for one fixed nonnegative integer $c$. Also the ordinary calculation
(6), without the subtraction in §5, bounds all homology of
$G_n(A,B)$ by $2k\le3n+C$ uniformly in $n$. Indeed all losses
are nonnegative and the same reduction to cube states applies.
Delete vertices off paths from the start to the sink. There is
no negative-weight cycle in the remaining graph. Otherwise a
fixed path to such a cycle followed by arbitrarily many traversals
and a fixed exit would give nonzero homology of unbounded negative
deficit, contradicting this ordinary bound.

If the number of vertices is at most $N$, every path segment on
a contributing path has weight at least $-Nc$, by deleting cycles.
In particular every edge on a path of total weight $d$ has weight
at most $d+2Nc$. By (12) only finitely many values of $r$ are
required, uniformly over all fields. Partial weights along the
path are confined to
$$
 -Nc\le w_{\rm partial}\le d+Nc.
$$
Keep them as part of the state, and end at weight $d$. This is now
a finite weighted graph in the ordinary length variable $x$.
All nonsink edges have positive length. The geometric matrix
series, or the inverse of identity minus its polynomial transition
matrix, gives a rational series. Sum over the 61 residues and
omit length zero.

### The torsion assertion

For any size-graded homology of a finite free integral complex let
$f_j$ denote its free rank and $m_j(p^a)$ the number of primary
cyclic summands of order exactly $p^a$. Fix $p,a$ and define
$$
 b_j^{[p^a]}=f_j+\sum_{e\ge a}
       \big(m_j(p^e)+m_{j-1}(p^e)\big).
 \tag{13}
$$
These dimensions are additive on direct sums and multiplicative
by convolution on tensor products. To see this it suffices by
integral Künneth to test single cyclic factors. Two finite primary
cyclic groups for the same prime give their smaller order in the
tensor degree and in the next size from $\operatorname{Tor}$.
For different primes both terms vanish. A free generator just
shifts sizes. These are exactly the multiplication rules for (13).
For $a=1$ these are the dimensions over $\mathbb F_p$, and for
larger $a$ they are bounded by them.

Thus (11) and the finite-graph argument apply unchanged to (13).
In fact the same bound in (12) and the same finite list of edge
complexes work for every $p,a$, by domination by the field counts.
Only finitely many primary cyclic types occur in this finite list.
If $p$ does not occur there, or $a$ exceeds every exponent there
for $p$, the edge values (13) coincide with the free ranks.
Consequently the corresponding output (13) also equals the free
rank. This bounds the possible torsion primes and exponents
independently of $n$.

For a given prime power take the difference of the rational series
for $[p^a]$ and $[p^{a+1}]$. At size $k$ this counts
$m_k(p^a)+m_{k-1}(p^a)$. To isolate $m_k(p^a)$ use the difference
at size $k+1$, giving $m_{k+1}(p^a)+m_k(p^a)$, then continue
upward with alternating signs. This uses deficits $d-2,d-4,\ldots$
and terminates uniformly by the ordinary upper bound above.
The free ranks themselves come from the field $\mathbb Q$.
This proves the theorem. $\square$

## Reproduction

The checks run with Python 3.9+ and the standard library.

~~~sh
python3 experiments/verification/check_four_row_uniform.py
~~~

The script uses the integral
[basis file](../../experiments/certificates/four-row-pairs.json),
the cube fibers, and the labelled chain operations of the previous
calculations. It uses no table of extrapolated ranks. The largest
unreduced comparison pair has 177,935 generators.
