# All open top spheres survive a permutation seam

**[PROVED, computer-assisted]** Write
$X_n=M(P_4\square P_n)$, $k=\lfloor3n/2\rfloor$, $d=k-1$ and
$\beta=\operatorname{rank}\widetilde H_d(X_n;\mathbb Z)$.
Let $n\ge3$. A permutation $\sigma$ joins row $i$ of the last
column to row $\sigma(i)$ of the first. Let $Y_S$ use only the
new edges in a subset $S$ of this matching. Put $Y=Y_{\rm all}$.

**Theorem.** Choose a map $s:W=\bigvee^\beta S^d\to X_n$
giving any integral basis in degree $d$. Such a map exists by
[the top sphere theorem](four-row-top-spheres.md). There is a
map $p:Y\to W$ such that
$$
 W\xrightarrow{s} X_n\longrightarrow Y_S\longrightarrow Y
       \xrightarrow{p} W
 \quad\text{is homotopic to the identity}
 \tag{1}
$$
for **every** $S$. In fact
$$
 Y_S\simeq W\vee B_S
$$
with the stated spheres as the first summand. In particular the
inclusion of the open strip induces a split injection on its top
group, over every coefficient ring. Indeed the group one dimension
lower on the open strip is free by the [even](four-row-even-second.md)
and [odd](four-row-odd-second.md) second-layer results, so there is
no extra Tor term in the universal coefficient theorem. The choice
of the incoming spheres works for all permutations.

The theorem concerns the image of the open top group. The target
can have other classes in that dimension and in higher dimensions.
For example the straight five-column closure has five classes one
dimension higher.

We first obtain integral cohomology classes detecting the open
top group. Sections 1 to 5 use augmented chains, graded by size.
Thus $H^k$ there refers to reduced cohomology in dimension $k-1$.
The [last section](#6-realizing-the-splitting) returns to dimensions.

## 1. Quotients and the right boundary kernel

Label a chain generator by the occupied sets $L,R$ of the two end
columns. Write $Q$ for the quotient retaining
$L\cup\sigma(R)=\{1,2,3,4\}$. The analogous quotient retaining
the full right label is $Q_R$. Both quotient maps are chain maps.
By the [union rule](../lemmas/union-seam.md), $Q$ computes the
closed graph, with the inclusion of the open graph corresponding
to the projection. Indeed the terms using at least one new edge
and the old terms with deficient union form a subcomplex.
Filtering it by the size of the old matching gives acyclic augmented
simplices on the nonempty sets of available crossings. This also
works for a partial matching by testing the corresponding rows alone.

Write $B_h$ for the two-ended model of an ordinary $h$-column block.
After forgetting its left label its model is $T^hJ$, where $J$ is
the single generator with all four rows occupied, and $T$ adds a
column. Use the integral right-labelled equivalences and state
numbers in the [pair calculation](four-row-pairs.md). Write
$C=C_2$, $D_+=C_{10}$ and $D_-=C_{11}$. Each disc $D_\pm$ has
one generator in size zero with label 12 or 3 in the bit notation,
and one in size one with label 15 and boundary a unit times the
first. Write $V[a]$ for a translation up by $a$ in size.

For a complex $A$ retaining the right label put
$$
 L_j(A)=\ker\big(H_j(A;\mathbb Z)\to H_j(Q_R A;\mathbb Z)\big).
$$
The quotient $Q_R$ factors through $Q$. In particular, all the
ordinary top classes detected by full right-labelled sphere
projections have dual coordinates coming from $Q$. By the
[boundary calculation](four-row-boundary.md) these projections
detect a direct complement to $L_k(T^nJ)$. In even length they
already suffice. We address odd lengths from now on.

Write $\ell_h$ for the rank of this kernel at the open top size
in length $h$. For odd $h\ge3$ the corresponding rank in
$T^hD_\pm$ at size $(3h+1)/2$ is
$$
 e_h=\begin{cases}4&h\equiv3\pmod4,\\2&h\equiv1\pmod4.\end{cases}
$$
Here equality follows from the exact lower bound in the boundary
calculation. Any improvement on the four-column loops from $h=3,5$
would improve the lower bound for $T^{h+6}J$ using the starts of
length six. When $h=3$ the small calculation gives equality directly.
The same boundary formula gives
$$
 \ell_{h+4}=\ell_{h+2}+\ell_h+10e_h+8e_{h-2}
 \qquad (h\text{ odd},\ h\ge5).
 \tag{2}
$$
For $h=5$ this follows from the initial values $35,99,186$.

We will use **terminal types** $(i,b)$, meaning the summand $C_i$
and its unshifted size $b$. The shifts are restored when composing
maps. In the full expansions of $T^hD_\pm$ at $h=3,5$ keep the
terminal types with nonzero right kernel in the indicated size.
This gives a set $\mathcal D$ of ten types. Enlarge it using the
odd ordinary lengths through nine to a set $\mathcal J$ of 26 types.
The verifier obtains both lists by the same test as the boundary
calculation. Every required kernel for a disc in odd length at least
three is accounted for by copies of types in $\mathcal D$.
For $J$ in positive odd length use $\mathcal J$. Indeed apply the
four-column disc loops and the two pure returns and disc starts for
$J$ as in that calculation. Their rank lower bounds are equalities,
so every remaining summand has zero kernel.

These assertions about decompositions are integral. The whole top
groups under consideration are free, for $J$ by the top theorem
and for a disc by its appearance after a four-column start from $J$.
All right projections on the short terminal types have free target
homology by integral unit elimination. Their kernels are therefore
primitive. The selected copies split as labelled complexes, so the
sum of these kernels is primitive in the whole free group. Equality
of ranks then exhausts the kernel. In particular the homology
coordinates of the selected terminal copies restrict to generators
of the integral dual of the right kernel.

## 2. A test for extending coordinates over the seam

Choose $U=J$ or $D_\pm$ and a prefix length $h$. Apply the
[comparison of labelled maps](four-row-uniform.md#2-an-integral-comparison-for-recognizing-exterior-tensor-products)
to $B_h$ at the **right** label only. Retain the left label on
the resulting complexes $I,O$. In $U^\vee\otimes B_h$, with
sizes negated and differential transposed on $U^\vee$, $I$ is
the subcomplex on $(u^\vee,x)$ with $R(x)\subseteq\lambda(u)$.
The quotient $O$ retains $R(x)\supseteq\lambda(u)$. The comparison
$f:I\to O$ retains just the size-zero generator $u_0$ of $U$
with $R(x)=\lambda(u_0)$. In size $a$ the image
$$
 F=\operatorname{im}\big(H_a(I)\xrightarrow{f_*}H_a(O)\big)
$$
pairs the incoming maps $U[a]\to B_h$ with outgoing maps
$B_h\to U[a]$, forgetting the left label. Their composite is the
scalar given by evaluating the outgoing cocycle on the image of
the incoming cycle. These are exactly the signs and marker
calculation of the comparison proof.

Here is the reason for keeping the left label on $O$. There is
a two-label chain map
$$
 B_h\longrightarrow U\otimes O,\qquad
 x\longmapsto\sum_{u}(-1)^{r(r+1)/2}u\otimes[u^\vee\otimes x],
 \qquad r=|u|.
 \tag{3}
$$
The two contributions of the differential of $U$ cancel by the
displayed signs. The part from $dx$ has sign $(-1)^{r-r}=1$.
The quotient defining $O$ ensures the right label can only decrease.
The left label remains on $O$. Composing with a size-$a$ cocycle
$w$ of $O$ gives the ordinary comparison projection $p_w$ to
$U[a]$. We use the unsigned translation convention, equivalently
the signed one after changing degree signs.

Append $m$ columns at the right and use any right-labelled map
$T^mU\to C_i[t]$. Formula (3) gives a two-label map to
$O\boxtimes C_i[t]$ after permuting the factors with the graded
sign. This follows from the edge-cone construction since the
external factor $O$ is unchanged and the right label controls all
the new choices. The same holds for maps specified up to labelled
chain homotopy. Thus for a terminal cocycle $\theta$ in size $b$,
if the product $w\otimes\theta$ comes from the union quotient of
$O\boxtimes C_i$, the corresponding coordinate after the projection
$T^m p_w$ comes from $Q$ on the original strip. Here the target
size is $a+t+b$. Only an overall orientation sign can change. For example, order all
new cone edges before the old generators. Then $O$ can remain the
last tensor factor throughout, and moving it to the front at the
end contributes the constant sign $(-1)^{a(b+t)}$ on the tested
coordinates.

We describe a finite sufficient test for many such coordinates at
once. In the cases used below the unlabelled homologies of $O$ and
the terminal $C_i$ are free, with coordinate projections obtained
by cancelling units. For each terminal type $(i,b)$ consider the
subcomplex
$$
 P_i\subset O\otimes C_i,\qquad L\cup\sigma(R)\ne\{1,2,3,4\}.
$$
Reduce $P_i$ by integral unit cancellations. Take the chain inclusion
of its reduced model back into $P_i$ and then project to the tensor
product of the homology coordinates in sizes $a,b$. For **every**
surviving generator take all its coordinate vectors in $H_a(O)$,
one per basis element of $H_b(C_i)$. Let $W_0$ be the subgroup they
generate as the prescribed types vary. This definition permits a
nonzero differential in the reduced $P_i$.

For any $w$ annihilating $W_0$, and every coordinate $\theta$ in
this test, the restriction of $w\otimes\theta$ to $P_i$ is zero
on the reduced model. It is therefore a coboundary on $P_i$.
The exact sequence of cohomology shows that the product cocycle
class comes from the union quotient. This is the hypothesis needed
after (3).

For a subgroup $V$ of a finite free group let $e(V)$ denote the
index of $V$ in its saturation, with $e(0)=1$. It equals the
product of the nonzero Smith factors of a generating matrix. We check
$$
 \operatorname{rank}(W_0+F)=\operatorname{rank} W_0+
                      \operatorname{rank}F,\qquad
 e(W_0+F)=e(W_0).
 \tag{4}
$$
Indeed these conditions allow any integral functional on $F$ to
extend to an integral functional on $H_a(O)$ annihilating $W_0$.
To see this, the rank condition gives
$(W_0+F)\cap\operatorname{sat}(W_0)=W_0$. The torsion subgroup of
$H_a(O)/W_0$ therefore injects into that of $H_a(O)/(W_0+F)$.
Equality of their orders makes the injection onto. The image of
$F$ in $H_a(O)/\operatorname{sat}(W_0)$ is now primitive and has
the full rank of $F$. This proves the extension assertion.

We will choose the $w$'s dual to a basis of $F$. Whenever a
right-labelled splitting already exhibits $r=\operatorname{rank}F$
copies of $U[a]$, their incoming maps give a basis of $F$. Indeed
evaluation against their retractions gives the identity matrix,
so their span splits in $F$ and has full rank. Hence the new
projections restrict to an integral isomorphism on those copies.
This works even when earlier projections have changed the particular
splitting.

## 3. The comparison data

For even $h$ use $a=3h/2$ for $J$ and $a=3h/2-1$ for the discs.
At four columns use the set $\mathcal A$ consisting of $\mathcal D$
together with the types
$$
 (50,2),\ (58,2),\ (61,2),\ (67,2),\ (68,2).
$$
The [verifier](../../experiments/verification/check_four_row_seam_top.py)
checks (4) for each of the 24 permutations. A pair $(r,e)$ in the
last column gives the rank and index of $W_0$ with its frequency
among the permutations.

| $h$ | $U$ | Types | Rank of $F$ | $(r,e)$ and frequency |
|---:|---|---|---:|---|
| 4 | $J$ | $\mathcal A$ | 2 | $(0,1)$ 18, $(1,1)$ 4, $(2,1)$ 2 |
| 6 | $J$ | $\mathcal J$ | 3 | $(62,1)$ 16, $(67,9)$ 4, $(68,9)$ 2, $(68,27)$ 2 |
| 6 | each $D_\pm$ | $\mathcal D$ | 9 | $(3,1)$ 2, $(10,3)$ 2, $(15,1)$ 14, $(21,3)$ 2, $(22,3)$ 2, $(25,27)$ 2 |

In the comparison cone of the uniform proof the input bit has
value 16, with the low four bits available for the other end.
The routine **half** computes this cone, starting from the tested
end. It may read the prefix backwards, since reflection of columns
does not permute the rows. Cancel units preserving the input bit
after dropping the other labels. The internal differentials in
the two parts vanish, so the differential dropping the bit gives
$f_*$ with the input size raised by one.

To compute $W_0$, first use the output part of the cone while it
still retains its other label. An integral unit pivot in row $i$,
column $j$, with sign $s$, sends the upper element $j$ to zero.
It expresses $i$ as $-s$ times the rest of that column. Backward
substitution gives the required homology coordinate projections.
For the inclusion of the reduced defective subcomplex, its surviving
upper element $t$ maps to the old $t-s d_{it}j$ in one such step.
The verifier updates the tensor coordinates by this rule at every
pivot, discarding the two eliminated elements. This computes the
columns in §2. The integral diagonalization of the
[short closure calculation](four-row-closures.md) checks their ranks
and indices, also after adjoining the comparison columns.

At eight columns the five $J[12]$ projections of the uniform proof
have **both** labels full. They come from the seam quotient for
every continuation by (3), or directly from the full left label.
These are all the ordinary top classes in eight columns.
For each disc the unrestricted comparison has rank 19 at $a=11$.
The verifier repeats the comparison requiring one specified row of
the left label in its output. For each of the four rows the rank
is still 19 by integral unit pivots, with zero internal differentials.
Consequently dual coordinates on $F$ can be chosen to come from
the left quotient requiring that row. Indeed the image of $F$
after the further quotient is primitive of rank 19, and the map on
$F$ is injective.

For the continuation $T^mD_+$ with odd $m\ge3$, the terminal types
accounting for its right kernel admit an injective projection
on their stated homology groups when all right rows except the
following bit are required,
$$
 b_0=4\quad(m\equiv3\bmod4),\qquad
 b_0=8\quad(m\equiv1\bmod4).
$$
For $D_-$ reflect the bits. This is verified on the two short
lists in lengths three and five. The three integral unit reductions
of the boundary check give zero kernel over every field and free
quotient homology. Thus all integral coordinates of the stated
groups lift through this projection, by primitivity and universal
coefficients. Use on the left the row paired with $b_0$. Requiring
that row on the left and the other three on the right factors
through the union test. This gives the eight-column disc projections
needed for (3), using the same left row throughout each continuation.

## 4. Using the three prefix lengths together

Work in right-labelled chains up to labelled chain homotopy.
In the expansion of $T^hJ$ at even $h$, call the following
specified terms roots,
$$
 J[3h/2],\qquad D_+[3h/2-1],\qquad D_-[3h/2-1].
$$
At four columns we use only the first kind. At six and eight
columns we use all three kinds. The respective multiplicities of
the selected kinds are $2$, then $(3,9,9)$, then $(5,19,19)$.

At any of these stages we can replace the given coordinate
projections onto the selected roots by the ones just constructed,
keeping all other coordinate projections fixed. Indeed each
diagonal family on the given copies is invertible by the last
paragraph of §2. For eight-column $J$ this follows also from the
ordinary top group of rank five. There are no maps from a selected
$J$ to either selected disc, since a full cell of a disc in the
required size has nonzero boundary. Nor are there maps between
the two different discs, since the low labels are incomparable.
Thus the matrix on the selected copies is block triangular with
invertible diagonal. Adjoining the unchanged coordinates gives
an isomorphism. All statements about replacing projections are
in the right-labelled category. The maps of §2 separately ensure
the indicated cohomology classes lift over the seam.

Let $n=m+8$ with odd $m\ge3$. First make the change at length four.
Use the two further columns of the certified expansion. The two
four-column $J[6]$ terms each give $J[9]\oplus C[7]$ since
$T^2J\simeq J[3]\oplus C[1]$. At length six the resulting splitting
therefore has the form
$$
 A\oplus C[7]^{\oplus2}\oplus R,\qquad
 A=J[9]^{\oplus3}\oplus
     (D_+[8]\oplus D_-[8])^{\oplus9}.
 \tag{5}
$$
Choose the two displayed $C$ coordinates specifically from those
two four-column terms. Replace just the projections to $A$ at
length six. In particular the two chosen $C$ projections still
factor through the four-column projections.

Append two more columns and use the certified expansions in (5).
The counts of the three eight-column roots are as follows.

| Six-column source | $J[12]$ | $D_+[11]$ | $D_-[11]$ |
|---|---:|---:|---:|
| $A$ | 3 | 0 | 0 |
| $C[7]^{\oplus2}$ | 2 | 10 | 10 |
| $R$ | 0 | 9 | 9 |

The table uses only the transitions in the pair certificate.
For each $C$ use the notation
$$
 T^2 C=J[5]\oplus(D_+[4]\oplus D_-[4])^{\oplus5}\oplus C_*.
 \tag{6}
$$
This is a named complement in the certified expansion.

The right kernel in the top size of the entire length $n$ is
exhausted by the following three groups of coordinates, all read
in this splitting **before** replacing the projections at length
eight.

1. All the right kernels from $A$, of total rank
   $3\ell_{m+2}+18e_{m+2}$.
2. The two copies arising from $C_*$, of total rank
   $2(\ell_{m+4}-\ell_{m+2}-\ell_m-10e_m)$.
3. All the eight-column roots outside $T^2 A$, of total rank
   $2\ell_m+38e_m$.

Indeed the expression for a single $C_*$ follows from (6) and the
two-column identity for $J$, keeping the stated shifts.
The sum is $\ell_{m+2}+2\ell_{m+4}+18(e_{m+2}+e_m)=\ell_{m+8}$,
by (2) twice and $e_{m+4}=e_m$. All the terms are kernels on actual
right-labelled direct summands. The remaining kernel is a subgroup
of a free group and has rank zero, proving exhaustion integrally.

For group 2 the terminal coordinates in $\mathcal A$ suffice.
When $m\ge5$, (2) gives rank $8e_{m-2}$ per copy. In $T^2C_*$
the verifier finds four copies of each $D_\pm[7]$. With the
remaining $m-2$ columns these account for the stated rank, with
all kernel types in $\mathcal D$. When $m=3$ the rank per copy
is 15. The direct expansion of $T^3 C_*$ in size nine gives the
following types with nonzero kernel,
$$
 4(24,1),\quad4(25,1),\quad
 (50,2),\quad(58,2),\quad(61,2),\quad(67,2),\quad(68,2).
$$
Here the first two coefficients denote multiplicities.
The kernel ranks add to 15. The same integral argument as in §1
applies since the entire shifted summand occurs in the ordinary
open top group.

We now verify that the cohomology restrictions from $Q$ generate
the dual of this right kernel.

* For group 1 take the projections of §3 at six columns and then
  the terminal projections on $T^{m+2}J$ or $T^{m+2}D_\pm$.
  They give all dual coordinates on group 1 and vanish on the
  other two groups.
* For group 2 start at four columns and follow the two chosen $C$
  projections in (5), then the $C_*$ projections of (6), and finally
  the terminal projections just listed or supplied by the disc
  starts. These form allowed right-labelled continuation maps in
  §2. They detect the full dual of group 2 and vanish on the
  other groups.
* For group 3 use the new projections to **all** eight-column roots.
  They induce an integral isomorphism on those root copies. After
  appending $m$ columns this remains an isomorphism on their right
  kernels, since both the map and its inverse preserve the label.
  The terminal coordinates on the targets detect the full dual
  of these kernels. Their restrictions therefore detect the dual
  of group 3. Any values on groups 1 and 2 can be subtracted using
  the preceding two families.

This proves the required surjectivity onto the dual of the right
kernel. The full right-label projections of §1 detect the
complement and vanish on that kernel. Consequently all integral
coordinates on the open top group extend over the closed graph.

## 5. The short cases

For $n=3,5,7,9$ take the open model with both end labels and form
the subcomplex $P$ of nonfull union. For $H^k(P;\mathbb Z)$ only
sizes $k-1,k,k+1$ enter. Restrict to sizes at most $k+1$ and
quotient out sizes below $k-1$. These steps preserve the cohomology
group in size $k$. For every permutation integral unit reductions
leave no generator in size $k$, with one exception.

The exception is $n=5$ with the identity permutation. There
$H^k(P;\mathbb Z)=\mathbb Z^5$. The closed calculation gives
$H^{k+1}(Q;\mathbb Z)=\mathbb Z^5$, and the open complex has
zero cohomology in size $k+1$. The connecting homomorphism from
the former free group of rank five to the latter one in the
sequence for $P\to B_n\to Q$ is therefore onto, hence an
isomorphism. Thus the restriction of the open cohomology in
size $k$ to $P$ is zero in every case. Exactness shows that it
lifts through $Q$, as required.

## 6. Realizing the splitting

We return to ordinary reduced homology in dimension grading. First
we claim that over every field and for every partial seam,
$$
 \widetilde H_j(Y_S)=0\qquad(j>d+1).
 \tag{7}
$$
Use the upper weights $U$ from the [support proof](four-row-support.md).
Placing a word $w$ at the first column gives the bound
$2t-3n\le U(w)$ in matching size $t$. This same bound holds with
arbitrary deletions in the last column. For one column this follows
because replacing any letter by D never increases $U$, checked on
the given table. For longer strips carry the deletions through
the induction in the support proof. When a suffix vertex is missing
only the first branch of Rule 0 is used. For Rule 1 the deletion
branch has no pendant at the missing vertex, and the other branch
attaches a cone on the deletion by the new pendant. Its exact
sequence gives the same upper bound in size grading, including
the empty matching.

Filter by the number $s$ of new edges in the matching. A fixed
choice of $s$ edges deletes $s$ vertices in each end column and
shifts the size by $s$. For $s\le2$ the first-column word has
weight $-s$, so $2t-3n\le s$ after the shift. If $s=3$ the last
column now has at most one incident edge. Separate the cases of
using or omitting that edge. The strip of length $n-1$ has weight
at most $-3$, including the possible further deletion at its
far end. The total bound is $-3-3+2+6=2$. For $s=4$ delete both
end columns, giving the bound $-6+8=2$. The filtration therefore
gives $2t-3n\le2$ in all cases, which proves (7).

Integral homology is finitely generated. By universal coefficients,
(7) gives integral vanishing above $d+1$ and freeness in dimension
$d+1$. Hence $H^j(Y;G)=0$ for every abelian group $G$ and $j\ge d+2$.
The integral detecting classes in degree $d$ from the preceding
sections are represented by maps to $S^d$. Indeed start with the
map to $K(\mathbb Z,d)$ and lift through the Postnikov tower of
the sphere. The first possible obstruction has degree $d+2$.
All coefficient systems are constant and the complex is finite.
This is the same lifting argument as in the
[return construction](four-row-returns.md).

Choose dual coordinates to the given basis. The product of the
resulting sphere maps deforms into $W$ by cellular approximation
because $\dim Y\le2n-1<2d$ for $n\ge3$. Its restriction along $s$
induces the identity in degree $d$, hence is homotopic to the
identity by Hurewicz. This gives (1).

For the wedge conclusion note that $Y_S$ is at least
$(n-2)$-connected. The $2n$ vertical edges in the two disjoint pairs
of rows give a simplex. Its closed stars have contractible union
by the flag property and the nerve lemma. Every matching of size
less than $n$ misses both endpoints of some one of these $2n$ edges,
so the union contains the entire $(n-2)$-skeleton. Cellular
approximation gives the stated connectivity. For $n=3$ the verifier
also checks that every partial closure has homology concentrated
in dimension three. Thus it is 2-connected by Hurewicz.

Let $B_S$ be the homotopy cofiber of $W\to Y_S$. It has the same
connectivity lower bounds by the cell attachments. Use a CW model
with a point below dimension $n-1$, or below dimension three at
$n=3$. The product of the restriction of $p$ and the cofiber map
deforms into $W\vee B_S$. The first product cells off this wedge
have dimension at least $d+n-1>2n-1$ for $n\ge4$, and at least
six for $n=3$. The resulting map induces an integral homology
isomorphism by (1) and the cofiber exact sequence. Both spaces are
simply connected, so Whitehead proves the claimed equivalence.
Its restriction to the incoming $W$ is homotopic to the standard
inclusion. In the product this follows from (1) and the defining
nullhomotopy of the cofiber map on $W$. The homotopy deforms into
the wedge relative to its ends, since the off-wedge product cells
have dimension greater than $d+1$. $\square$

## Reproduction

The additional check is
**experiments/verification/check_four_row_seam_top.py**. Run it
with Python 3.9 or later after the pair, boundary and uniform checks.
It uses only the standard library and existing verification modules.
It does not require the moving pole, the trace formula, or a
calculation of full homology in long strips.

~~~sh
python3 -B experiments/verification/check_four_row_seam_top.py
~~~
