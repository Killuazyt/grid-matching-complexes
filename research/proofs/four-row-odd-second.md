# Second highest homology for every odd four-row strip

**[PROVED, computer-assisted]** Let $X_n=M(P_4\square P_n)$.
For $m\ge0$ let $b_m$ be the rank of
$\widetilde H_{3m-1}(X_{2m+1};\mathbb Z)$. Then
$$
\sum_{m\ge0} b_m z^m
=\frac{z^3 P(z)}{(1-z)^5(1+z)^3(1-z-z^2)^4},
\tag{1}
$$
where
$$
\begin{aligned}
P(z)={}&15+286z+3180z^2+18783z^3+78932z^4\\
&+228006z^5+286136z^6-365644z^7-1306171z^8\\
&-427737z^9+1361180z^{10}+850292z^{11}-530050z^{12}\\
&-331574z^{13}+163360z^{14}+53070z^{15}-40390z^{16}\\
&-4653z^{17}+4408z^{18}+163z^{19}-120z^{20}.
\end{aligned}
$$

These ranks equal the dimensions over every field. Together with
the [even case](four-row-even-second.md) this shows that for all
$n\ge1$ the three highest groups, in dimensions
$\lfloor3n/2\rfloor-1,\lfloor3n/2\rfloor-2,\lfloor3n/2\rfloor-3$,
are free abelian. The first twelve values in (1) are
$$
0,\ 0,\ 0,\ 15,\ 376,\ 5316,\ 47401,\ 314777,\ 1660316,\
7138560,\ 25844507,\ 82041464.
$$

## 1. Which contributions remain?

Use the size grading, ends $C_i$, gluing $G_h$, weights $p_i$,
widths $a_i,L_i$, returns $R_i$ and residuals $N_i$ from
[the even second-highest calculation, §§1–3](four-row-even-second.md).
The five end indices are $0,10,11,34,35$. For a pair $G_h(C_i,C_j)$
and size $k$ the deficit is
$$
d=p_i+p_j+3h-2k .
$$
The ordinary strip with $2m+1$ columns gives $i=j=0$, $h=2m+1$.
At deficit three we then have $k=3m$.

Work over an arbitrary field and put $F_{ij}(x,y)=\sum b_{ij}(h,d)x^h y^d$
where $b_{ij}(h,d)$ is the dimension in the indicated size and zero for
a nonintegral size. Negative deficits vanish by the even calculation.
In what follows reduce modulo $y^4$. Set $A=I-R$ with
$$
R_{ij}=\sum_{(u,s,j)\in R_i}x^u y^{p_i-p_j+3u-2s},
\qquad C=AFA^{\mathsf T}.
\tag{2}
$$
All returns have $u>0$ and nonnegative deficit weight. By the two
chain splittings and inclusion-exclusion in the even calculation, for
$h\ge L_i+L_j$ the coefficient $[x^h y^d]C_{ij}$ equals the dimension
in the corresponding size of
$$
G_{h-L_i-L_j}(N_i,N_j).
\tag{3}
$$
This is zero at $d\le2$. It remains to evaluate (3) at $d=3$.
The 192 shorter cases already have free integral homology computed
by unit cancellations.

Use the individual residual branch complexes at the widths in §3 of
that calculation. For an ordinary branch of shift $s$ from $i$ use
width $a_i$ and offset $c=2s-3a_i-p_i$. Its final column when $L_i>a_i$
is included in the free gap. The ordinary-grid exceptions $C_{121}$
and $C_{132}$ have width ten and offset $-6$. The exceptional kernels
$A_{134},A_{136}$ of disc inputs have width seven and offset $-7$.
There are 99 types with their input end recorded. On forgetting this
input, the checker finds 72 distinct indices, each with a unique offset.
It retains the multiplicity with which each type occurs at each end.

For a left and a right residual type $D,E$ of offsets $c_D,c_E$ let
$g$ be $h$ minus their two widths. The contribution sought is the
dimension for $G_g(D,E)$ at
$$
2k=3g-3-c_D-c_E.
\tag{4}
$$
For every such pair and any gap $g\ge0$, all groups at sizes larger
than the right hand side of (4) divided by two vanish by the
residual bounds of the even calculation. Those bounds apply directly
to the individual types, even when a final ordinary column at a disc
end has yet to be added.

## 2. A uniform bound on the right

Let $B$ be the 81-entry upper table of the
[odd top-rank proof](four-row-odd.md). For a set $M$ of rows let $W_M$
leave rows in $M$ unchanged and delete all others. For a right end $E$
let $X_r(W)$ be the maximum of $2q+c_E-3r$ over sizes $q$ of
$(T^r E)(W)$ with nonzero homology, using $-\infty$ for an acyclic
complex. We need a delay $e_E$ such that
$$
X_r(W_M)\le B(W_M)-1
\quad\text{for all } M\text{ and }r\ge e_E .
\tag{5}
$$

The checker computes successively the complete profiles for
$r=0,1,2,3$, stopping when $X_r(W)\le B(W)-1$ for **all** words.
The inequality persists by the local table test of the even proof.
For the earlier steps only record the last failure among the
sixteen deletion words. The delay is one plus this index, or zero
when there is no failure. All profiles are checked by integral unit
cancellation. The complete test succeeds by $r=3$ in every case.
The delays are zero for 63 types, one for four types and two for five
types. Thus (5) holds over every field.

## 3. Truncating the left end

For a labelled chain complex $L$ with target $t$ consider the task
of computing $G_r(L,E)$ at
$$
2k=3r+t-1-c_E,\qquad r\ge e_E .
\tag{6}
$$
Start at $L=D$, $t=-2-c_D$. For a generator of label $M$ and size $a$
use the cube $K_M[a]$ of the [bottom-rank proof](four-row-bottom.md).
After putting all $r$ columns on the right, pairing this cube with
$T^r E$ gives $(T^r E)(W_M)$ shifted up by $4-|M|+a$.

Here is the cube rule for a general labelled right end. At a row outside
$M$ there is an optional leaf on the left and a direct crossing.
The part omitting the crossing contains both choices of the leaf,
forming the cone of an identity. It is contractible, compatibly with
all other rows. The quotient forces the crossing, permits only right
labels avoiding that bit, and raises the size by one. Repeat on all
rows outside $M$. At the rows of $M$ the cube already blocks each
crossing. This proves the rule, with the usual orientation signs.

By (5), the paired cube therefore has no homology in size $k$ or
larger whenever
$$
B(W_M)+2(4-|M|+a)<t .
\tag{7}
$$
At a fixed label take the labelled map from $L$ to the sum of such
cubes given by the coordinate and exterior insertion construction
of the bottom-rank proof. Replace $L$ by its mapping fiber, cancelling
equal-label units. As in §3 of the odd top-rank proof, gluing preserves
the graded-split exact sequence of the fiber. Its kernel is the
cube sum shifted down by one. The exact sequence gives an isomorphism
on homology at size $k$ and at **every higher size**. The checker
verifies the full signed differential before each fiber reduction.
Apply the procedure once at each label in increasing bit-mask order.

Separate connected components of the remaining differential. Translating
a component down by its minimum size $s$ changes $t$ to $t-2s$.
When $r>e_E$ replace each component by its one-column transfer $T$,
add three to $t$ and repeat truncation and separation. This
preserves (6), with $r$ reduced by one. Each transition works
simultaneously for all right ends for which the new horizon is at
least their delay. Crucially no bound on the number of steps is
assumed. Identical translated signed matrices with identical targets
define the same state.

## 4. Exact terminal matrices and periodicity

Let $v_D$ count the initial translated components of $D$ and $U$
count transitions between states. For the column $w_E$ of outputs,
at a state $(t,L)$ take the size in (6) with $r=e_E$, and pair $L$
with $T^{e_E} E$ across one seam. The answer is zero for a
nonintegral size. For $g\ge e_E$ the desired answer in (4) is
$$
v_D U^{g-e_E} w_E .
\tag{8}
$$
For $g<e_E$ pair the original type $D$ with $T^g E$ directly.

At an integral target $k$ in either calculation the homology in all
higher sizes is zero. For a state in the output calculation, choose
any path by which it was reached from an initial type and append
$e_E$ to the number of steps in that path. This specifies a valid
gap for the original residual pair. The vanishing at higher sizes
in §1 survives each fiber reduction by §3, and each direct summand
inherits it in the corresponding shifted sizes. For the shorter gaps
it follows directly from §1.

Consequently, writing $n_l$ for the chain dimension in size $l$, the
answer is
$$
\sum_{l\ge k}(-1)^{l-k} n_l-\operatorname{rank}(\partial_k).
\tag{9}
$$
Indeed the ranks of the higher differentials cancel in the alternating
sum. To compute (9) take the seam operation $H$ on either end, using
the choice giving fewer size-$k$ cells. The pairs $x,y$ of generators
of the resulting two complexes with disjoint labels give a basis.
Count them by total size and use the matrix
$$
d(x\otimes y)=dx\otimes y+(-1)^{\deg x}x\otimes dy
$$
only in size $k$. The checker omits zero rows and columns and places
this single matrix in a two-term complex. It checks that integral
unit elimination leaves zero differential, so its rank over every
field is the number of pivots. The omitted cells still enter the
alternating count in (9).

The closure has 331 states and at most 1,070 cells per state. Of
the $331\cdot72$ output entries, 10,926 have integral target, and
2,444 give nonzero answers. The recurrence below uses 336 additional
short-gap matrices with integral target. The maximum number of
size-$k$ columns before discarding zero columns is 32,589.
For each of the 72 columns the checker verifies the full vector identity
$$
U^3(U^4-I)w_E=0 .
\tag{10}
$$
It follows from (8) that the dimensions at $g$ and $g+4$ agree
whenever $g\ge5$, since $e_E\le2$.

## 5. Identifying the series

The two widths of any residual pair sum to at most twenty.
By (10) the coefficients in (2) at deficit three are periodic
with period four from $h=25$ on. All lower deficits are already zero
for $h\ge20$ in $C$. It follows that
$$
C'=(1-x^4)AFA^{\mathsf T}
$$
is a polynomial of $x$-degree at most 28 modulo $y^4$.
For each $h<L_i+L_j$ use the initial dimensions for $F_{ij}$.
Otherwise use zero at $d<3$ for $[x^h y^d]C_{ij}$, and at $d=3$
sum the answers from (8) and the direct shorter-gap calculations
with the branch multiplicities of §1. Both orders of the ends
are checked through $h=28$. Thereafter use periodicity. Solving
(2) for the corresponding coefficient of $F_{ij}$ uses only
shorter gaps besides that coefficient, since $A(0,y)=I$.

For a finite polynomial identity test let $\Delta=\det A$ and let
$u$ be the first row of $\operatorname{adj} A$. Then
$$
F_{00}=\frac{u C' u^{\mathsf T}}{(1-x^4)\Delta^2}
\pmod {y^4}.
$$
The row degrees of $A$ are at most $10,7,7,4,4$, so $\Delta$ and
each entry of $u$ have $x$-degree at most 32 and 28 respectively.
In particular $u C'u^{\mathsf T}$ has degree at most 84. With
$\Delta_0=[y^0]\Delta$ the coefficient $[y^3]F_{00}$ has a denominator
$(1-x^4)\Delta_0^5$ of degree at most 164 and numerator of degree
at most $84+3\cdot32=180$. This follows by expanding the inverse
square in powers of $\Delta-\Delta_0$ through the third power.
The denominator has constant coefficient one.

The asserted answer for this coefficient is $x$ times (1) with
$z=x^2$. It has numerator and denominator degrees 47 and 32.
On cross multiplication the difference has degree at most
$\max(180+32,164+47)=212$. Both series have only odd powers of
$x$ by the deficit formula. The verifier computes through degree
212 by the exact recurrence and verifies all 106 odd coefficients
against (1). The degree bound proves the identity at all lengths.

All rank calculations hold over every field. For each prime $p$,
the excess of the dimension over $\mathbb F_p$ above the rational
dimension is the sum of the numbers of $p$-primary cyclic torsion
summands in the group and its predecessor. Vanishing of the excess
at the second highest degree excludes torsion there and one degree
lower. The top groups are free by the earlier results. This proves
the claim. $\square$

Run the [standard-library checker](../../experiments/verification/check_four_row_odd_second.py)
from the repository root.

~~~sh
python3 experiments/verification/check_four_row_odd_second.py
~~~
