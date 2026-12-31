# Second highest homology for every even four-row strip

**[PROOF-CANDIDATE, finite certificate]** Let $X_n=M(P_4\square P_n)$.
For $m\ge1$ put $b_m=\operatorname{rank}\widetilde H_{3m-2}
(X_{2m};\mathbb Z)$. Then
$$
\sum_{m\ge1}b_m z^m
=\frac{z^2 P(z)}{(1-z)^3(1+z)^2(1-z-z^2)^3},
\tag{1}
$$
where
$$
\begin{aligned}
P(z)={}&6+58z+306z^2+1380z^3+3839z^4+4259z^5\\
       &-3772z^6-8986z^7-2017z^8+2265z^9\\
       &+246z^{10}-282z^{11}+80z^{12}+26z^{13}.
\end{aligned}
$$
The integral groups in dimensions $3m-2$ and $3m-3$ are free.
Together with the [even top splitting](four-row-splitting.md) this
gives
$$
X_{2m}\simeq
\left(\bigvee^{F_{m+1}} S^{3m-1}\right)
\vee\left(\bigvee^{b_m} S^{3m-2}\right)\vee Z_m
$$
where $F_1=F_2=1$ are the first Fibonacci numbers and $Z_m$ has
zero reduced homology in dimensions $\ge 3m-2$.

The first eleven values of $b_m$ are
$$
0,\ 6,\ 82,\ 628,\ 3732,\ 17133,\ 61817,\ 185431,\
494886,\ 1212899,\ 2795055.
$$
Only finite calculations through twenty ordinary columns and a small
number of auxiliary complexes are needed. All longer lengths follow
by induction on a family of five possible ends. Throughout the proof
chain sizes are one more than simplicial dimensions.

## 1. End complexes and the induction range

Use the labelled chains, operations $H,T$ and certified states $C_i$
of the [pair calculation](four-row-pairs.md). Let $G_h(A,B)$ join
the ends $A,B$ with $h\ge0$ ordinary columns between them, adding
all crossings. On chains this is the disjoint-label pairing of
$H(T^h A)$ with $B$. It is symmetric up to the usual orientation
signs. Any of the $h$ columns may instead be built on the other end
before pairing. Use the same notation for spaces and for chains,
as in [the top splitting, §2](four-row-top-spheres.md). A shift of
either end shifts the result by the same amount. The gluing
preserves labelled chain homotopy equivalences and direct sums.
For spaces a common suspension on each input is understood when
realizing maps. We suppress these fixed shifts on chains.

Use five ends $C_i$ with index set $I=\{0,10,11,34,35\}$. The table
gives two parameters $p_i,L_i$ and the length $a_i$ of the first
part of a cut.

| End | State | $p_i$ | $a_i$ | $L_i$ |
|---|---:|---:|---:|---:|
| $J$ | 0 | 0 | 10 | 10 |
| $D_+$ | 10 | 2 | 6 | 7 |
| $D_-$ | 11 | 2 | 6 | 7 |
| $E_+$ | 34 | 2 | 4 | 4 |
| $E_-$ | 35 | 2 | 4 | 4 |

The state $J$ blocks all fictitious crossings. Each $D$ consists of
a degree-zero cell of label $12$ or $3$ and a degree-one cell of
full label with boundary that generator up to sign. An $E$ has two
degree-zero cells of labels $7,11$ or $13,14$, and a full-label
degree-one cell whose boundary is their difference. After a common
shift of at least three all have based labelled CW models, also
verified by [the realization criterion](four-row-geometric-pairs.md).

Write $G_{ij}(h)=G_h(C_i,C_j)$. Define the deficit of size $k$ by
$$
d=p_i+p_j+3h-2k.
\tag{2}
$$

We prove the following assertions simultaneously.

1. All homology of negative deficit vanishes.
2. For $0\le d\le2$ the homology is free integral, the dimensions
   over every field equal its rank, and all integral classes are
   represented by sphere maps after a common suspension.
3. The ranks in this range are given by the matrix recurrence in §5.

At $i=j=0$, $h\ge1$ we have the ordinary four-row strip. Its highest
size has deficit zero at even length and one at odd length. At $h=2m$
deficit two is size $3m-1$, corresponding to the group in (1).

## 2. Selecting the end maps

The [basis certificate](../../experiments/certificates/four-row-pairs.json)
gives a labelled chain decomposition of each indicated $T C_i$,
up to labelled chain homotopy. Apply successive decompositions up
to length $a_i$ at end $i$. Stop a branch on first reaching any
of the five ends, or state $1$ after at least two columns. Count
distinct copies with multiplicity. A stop at length $r$ with shift
$s$ at state $j\in I$ gives a return $(r,s,j)$. A stop at state $1$
gives $(r-1,s,0)$ because $C_1$ represents $T J$. Indeed $T J$
has just the five matching cells of one column with distinct labels,
and the first certified transition identifies it with $C_1$.
Write $R_i$ for the multiset of returns, including the extra return
below when applicable.

At the actual stop length the map from the selected translated
summand into $T^r C_i$ is geometrically realizable up to labelled
chain homotopy. To check this, for a translated source generator
of size $l$ and label $M$ the verifier tests
$$
H_k\big((T^r C_i)(M)\big)=0 \quad (k<l-1).
\tag{3}
$$
Here the target is the whole expansion at length $r$, including
branches that would have stopped earlier. Its sublevel chains are
computed by restricting each summand to labels contained in $M$.
Apply §1 of the geometric pair proof. For state $1$ use $T J$ as
its model. Thus a return $(u,s,j)$ supplies a geometrically realized
chain inclusion from $(T^{L_i-u} C_j)[s]$ into $T^{L_i} C_i$
after applying the remaining columns. These maps need not realize
any choice of complementary projections. A geometric model is
required only for the input end and each selected source.

**One extra return from each disc.** Among the branches remaining at
length six there is one copy of $C_{134}[8]$ from end $10$ and one
copy of $C_{136}[8]$ from end $11$. For $j=134,136$ write
$$
T C_j\cong A_j\oplus J[3]
\tag{4}
$$
after the ordinary transfer contractions. The following coordinate
test proves (4). In the transfer basis, project to coordinate 49
for $j=134$ and 52 for $j=136$, numbering from zero. This generator
has size three and full label, and no generator has larger size.
The projection to $J[3]$ is therefore a labelled chain map. Its
kernel $A_j$ deletes that generator. The full and kernel homology
are free, respectively of ranks $(5,1)$ and $(5,0)$ in sizes two
and three, and zero elsewhere. The map of the two size-two groups
is surjective by the exact sequence and hence an isomorphism. Thus
the projection is surjective on size-three homology. Choose a cycle
mapping to $1$. It gives a labelled chain section since its source
has full label. This proves (4) integrally and after any change of
coefficients.

This adds $(7,11,0)$ to $R_i$ for $i=10,11$. It is geometrically
realizable by (3) since the full homology of $T^7 C_i$, with labels
forgotten, starts at size ten. All other branches left at length
six on those ends are advanced a single column without selecting
further returns.

In particular, for some residual labelled chains $N_i$ we have
$$
T^{L_i} C_i\simeq
N_i\ \oplus\ \bigoplus_{(u,s,j)\in R_i}
      (T^{L_i-u}C_j)[s]
\tag{5}
$$
up to labelled chain homotopy. The checker verifies for each return
$$
u\ge1,\qquad e=p_i-p_j+3u-2s\ge0 .
\tag{6}
$$
The deficit at the shorter problem obtained by this return is
$d-e$ by (2).

## 3. Bounding the remaining pairs

We prove that for every $h\ge L_i+L_j$ the residual pair
$G_{h-L_i-L_j}(N_i,N_j)$ has no homology at deficit $d\le2$,
over any field or over the integers. All upper bounds below first
hold over every field. Vanishing over all fields implies integral
vanishing by finite generation and universal coefficients.

### Terminal words and cutting rules

For an arbitrary labelled end $A$, its modification $A(W)$ at a word
$W$ of four letters R,D,P leaves a row unchanged, restricts to cells
avoiding that row, or adds a leaf by the edge-cone rule, respectively.
Forget the labels after these operations. An end already built over
$a$ columns from $i$ with size shift $s$ has offset
$$
c=2s-3a-p_i.
$$
Its profile $X(W)$ is the maximum of $2k+c$ over the nonzero homology
sizes $k$ of $A(W)$, with value $-\infty$ for zero homology. A further
column applied to this end replaces $(A,c)$ by $(T A,c-3)$.

The checker computes all profiles used below by integral unit
elimination. For clarity, it uses a subquotient of $H(A)$ to compute
all 81 words. Let $D,P$ denote the corresponding sets of rows in $W$.
Keep labels $S$ with $D\subseteq S\subseteq D\cup P$ and decrease
sizes by $|D|$. Before contractions the horizontal crossings in $D$
are forced and those in $P$ optional. A generator is permitted exactly
when the old cells avoid the forced rows and are compatible with the
optional leaf edges. Dropping a forced crossing vanishes in the
quotient. Ordering the forced crossings first gives precisely
$A(W)$ with the usual shift signs. This is a quotient of one sublevel
by the union of smaller sublevels missing at least one member of $D$,
so prior labelled contractions preserve the answer.

Use the two seam rules of the [support proof](four-row-support.md)
and the mirror image of its second rule. The three choices, with
the two branches listed for each, are
$$
\begin{array}{cc}
(\mathrm R,\mathrm R,0)&(\mathrm D,\mathrm D,1)\\
(\mathrm D,\mathrm P,0)&(\mathrm P,\mathrm R,0)\\
(\mathrm P,\mathrm D,0)&(\mathrm R,\mathrm P,0).
\end{array}
$$
They apply to arbitrary labelled chains. For the first, the terms
without the crossing form a subcomplex, and the quotient forces the
crossing and shifts by one. For the second, the terms whose old
left generator avoids the chosen row form a subcomplex including
the compatible crossing terms. This is the D,P branch. In the
quotient only terms without the crossing remain, modulo that
left avoidance subcomplex among the terms without the crossing.
The quotient is chain equivalent to adjoining the cone on this
subcomplex, exactly the P,R branch. The cone-to-quotient map has
contractible kernel, the cone of the identity. The third choice
interchanges the ends. Other rows and their crossing terms respect
these subcomplexes throughout. Thus over a field the possible sizes
are bounded by the unions of the two shifted branch supports, using
the exact sequence and, when all rows are split, the tensor formula.

Write $\mathcal S(X,Y)\le b$ for the following finite seam test.
Choose an active row and a rule, and
require both branches to pass on the remaining rows. In a branch
with shift $s$ subtract $2s$ from the budget. At a leaf require
$X(W)+Y(V)$ to fit the remaining budget, where $W,V$ are the
instructions accumulated at the two ends. An unused row has R.
Choices may depend on all preceding branches. If the test succeeds
with all four rows active, the sum of offsets plus twice any nonzero
homology size in the glued pair is at most $b$.

### Two uniform tables

Use
$$
U'=U-1,\qquad B'=B-1
$$
pointwise for the tables of the support and
[odd-rank](four-row-odd.md) proofs. If a profile is bounded by
either table, the profile after appending any number of ordinary
columns is bounded by that same table, with offset adjusted as above.
To see this, for a terminal word $W$ on the new column let $X(V)$
be the maximum of $2q-3$ over the local forest sizes for the two
words $W,V$ on this column. Apply the seam test with local profile
$X$ on one side and the proposed table on the other. Rows deleted
in $W$ have no crossing and are omitted. The checker verifies that
the budget given by the same table at $W$ succeeds in every case.
This proves the assertion by induction, including the initial end
with no additional columns. It also checks $\mathcal S(U',U')\le-2$.

### Residual verification

For an ordinary unstopped branch at width $a_i$ use its ending
state and the offset $2s-3a_i-p_i$. For an ordinary disc branch
the last column may be included in the gap by associativity of
the gluing. Four exceptional branches require separate treatment.

| Source end | Residual complex $A$ | Width already used | Offset |
|---|---|---:|---:|
| $J$ | $C_{121}$ | 10 | $-6$ |
| $J$ | $C_{132}$ | 10 | $-6$ |
| $D_+$ | $A_{134}$ | 7 | $-7$ |
| $D_-$ | $A_{136}$ | 7 | $-7$ |

The finite checks are as follows.

* All 95 ordinary types, counted by source end, state and shift,
  and each exceptional profile satisfy $X\le U'$.
* Each ordinary type has $\mathcal S(X,U')\le-3$. Hence any pair with at
  least one ordinary end satisfies the strict bound, since all
  gap columns may be placed on its partner.
* After adding one column each of the two exceptional ends from
  $J$ has profile at offset $-9$ bounded by $B'$. Every exceptional
  profile $X$ before adding columns has $\mathcal S(X,B')\le-3$.
* After adding one column each exceptional end from a disc has
  profile $X'$ at offset $-10$ with $\mathcal S(X',U')\le-3$.

These tests handle all pairs with a positive remaining gap. For
a zero gap between exceptional ends from the same kind of source,
directly glue the two complexes in the table. The verifier checks
$2k-12\le-3$ for each nonzero size of a pair of ordinary-grid
exceptions, and $2k-14\le-3$ for a pair of disc exceptions. For one
of each kind the sum of the offsets is odd. The bound $-2$ from
$\mathcal S(U',U')$ then implies $-3$.

In every case the bounded expression is twice the full size minus
$3h+p_i+p_j$, namely $-d$. This proves the residual assertion.

## 4. Initial values and induction

For the 15 unordered pairs of ends use all initial gaps
$0\le h<L_i+L_j$, giving 192 cases. The verifier computes the
entire integral homology by the pair certificate, checking zero
differential after integral unit cancellations. For each gap
distribute its columns between the two ends within the respective
bounds $a_i,a_j$. Only the disc pairs at $h=13$ require an extra
middle column. There use six columns at each end and apply $T$
once to the left summands before the final gluing. This proves
freeness in the initial cases, equality of all field dimensions
and the bound $d\ge0$.

For sphere representatives in the initial range, use the following
three tests on each required nonzero group.

* If no homology lies below size $k-1$, apply Hurewicz as in
  [the top splitting, §1](four-row-top-spheres.md), after the
  common shift on the two ends.
* For two ordinary ends use the
  [geometric pair theorem](four-row-geometric-pairs.md) through
  twenty columns.
* Otherwise choose a division $h=a+b$ with $0\le a\le a_i$ and
  $0\le b\le a_j$. Use the stop rule of §2 on these shorter cuts,
  without the extra disc return. Test directly that pairing the
  two unstopped parts gives zero homology at size $k$. For every
  stop $(u,s,r)$ on the first side use the assertion at size
  $k-s$ for $G_{rj}(h-u)$, and similarly for the other side.

The last test is a finite downward induction since $u>0$. To see
why it suffices, decompose both sides on chains. Every contributing
summand at size $k$ belongs either to a selected branch at the left
paired with the whole right side or to the analogous choice at
the right. The images of the corresponding maps span integrally
because these are simultaneous direct sums up to labelled chain
homotopy. The maps are realized by (3) and the geometric gluing
operation. Hence spherical generators in their sources give
spherical generators in the target. This reasoning includes the
state-$1$ stop. Use the inclusion at the actual stop length $r$,
then move the whole final column of $T J$ into the gap, charging
$r-1$ columns. The checker
finds a successful choice in every needed case. With repeated
subproblems stored once, its nonzero tests use Hurewicz 94 times,
the ordinary theorem 11 times and the two end maps argument 20 times.

For $h\ge L_i+L_j$ apply (5) at both ends. By §3 no residual-residual
part contributes at $d\le2$. All other parts reduce to smaller
gaps with deficit at most $d$ by (6). This proves vanishing for
negative deficit, freeness for $0\le d\le2$ and equality with all
field dimensions, by induction and the direct sums on chains.
The same end maps argument gives spherical representatives of
integral generators. Sums and negatives of such classes are also
spherical by the group law on homotopy, after a common suspension.
This proves the first two assertions of §1.

## 5. Exact rational series

All calculations now take place modulo $y^3$. Let $F$ be the
$5\times5$ matrix in which $[x^h y^d]F_{ij}$ is the rank at
deficit $d$ for $G_{ij}(h)$, with nonintegral sizes contributing
zero. Negative deficits vanish by §4. Define
$$
R_{ij}(x,y)=\sum_{(u,s,j)\in R_i} x^u y^{p_i-p_j+3u-2s},
\qquad A=I-R.
$$
Both exponents are nonnegative and $A(0,y)=I$. Equations (5) and
(6), with the residual vanishing, give
$$
C=A F A^{\mathsf T},\qquad
[x^h]C_{ij}=0\quad(h\ge L_i+L_j).
\tag{7}
$$
Indeed $R F$ counts all left stops, $F R^{\mathsf T}$ all right
stops, and $R F R^{\mathsf T}$ the intersection. Every pair of
stops occurs in the simultaneous direct sum, with its shifts
added. Inclusion-exclusion therefore gives (7). This proves the
third assertion of §1.

To compute $C$, advance $h$ from zero through nineteen. At
$h<L_i+L_j$ use the initial values of $F_{ij}$ from §4. Otherwise
solve (7) for the coefficient in $F_{ij}$, since the terms involving
$R$ use shorter gaps. The result specifies every entry of $C$.
For a direct polynomial check let $\Delta=\det A$, let $r$ be the
first row of $\operatorname{adj} A$, and put $B=r C r^{\mathsf T}$.
Then $F_{00}=B/\Delta^2$. Write $\Delta_j=[y^j]\Delta$ and
$B_j=[y^j]B$. In particular
$$
[y^2]F_{00}
=\frac{B_2\Delta_0^2-2B_1\Delta_0\Delta_1+
       B_0(3\Delta_1^2-2\Delta_0\Delta_2)}
      {\Delta_0^4}.
$$
Only even powers of $x$ occur here by (2). With $z=x^2$ the
verifier computes $\Delta_0=(1-z^2)^3(1-z-z^2)$ and checks the
identity with (1) by cross multiplication in integer polynomials.
The ordinary zero-column convention contributes only to deficit
zero.

Run the following [standard-library verifier](../../experiments/verification/check_four_row_even_second.py)
from the repository root after the geometric pair checks.

~~~sh
python3 experiments/verification/check_four_row_even_second.py
~~~

## 6. Torsion and the two highest sphere summands

For the ordinary even strip, §4 proves freeness and equality of
all field dimensions at size $3m-1$. Universal coefficients exclude
torsion in the next lower group as well. By the
[connectivity bound](four-row-support.md) and
[Freudenthal](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369),
the stable representatives at dimension $d=3m-2$ desuspend to
sphere representatives in $X_{2m}$. Indeed with $l=l_{2m}$ the
inequality $d\le2(l-2)+1$ holds for $m\ge1$.

First split off all top spheres using the even case of the
[top splitting](four-row-top-spheres.md). Their complement can be
taken as a homotopy cofiber, of dimension at most $4m-1$. Projecting
the representatives to the complement gives spherical generators
for its highest remaining group in degree $d$. For $m\ge2$
apply the same retraction and product argument as in §5 of the
top splitting. The complement is $(l-2)$-connected, and the product
cells off the wedge have dimension at least $d+l-1>4m-1$. Hence
the $b_m$ spheres split off as claimed. For $m=1$ there is only
the top sphere. $\square$
