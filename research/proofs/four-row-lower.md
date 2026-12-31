# The four-row bottom group at lengths divisible by three

**[PROVED, computer-assisted]** For $q\ge1$ let
$X_{3q}=M(P_4\square P_{3q})$ and put $b_{3q}=\operatorname{rank}
\widetilde H_{4q-1}(X_{3q};\mathbb Z)$. Use $b_0=1$ for the
augmented complex of the empty grid. Then the indicated bottom
homology is free and
$$
 \sum_{q\ge0}b_{3q}z^q
 =\frac{1+2z+40z^2-44z^3-67z^4+248z^5-316z^6
 +215z^7-86z^8+16z^9-z^{11}}{(1-z)^7}.
 \tag{1}
$$
In particular the initial values for $0\le q\le4$ are
$1,9,82,376,1123$, and for $q\ge5$ we have
$$
 b_{3q}=\frac{2q^6+78q^5-55q^4+3000q^3-8047q^2
                   +22842q-26640}{180}.
$$
The [support theorem](four-row-support.md) gives vanishing below
this dimension. We assert no geometric splitting here.

## 1. A transfer with explicit basis changes

Use the notation and truncation lemma of the
[bottom-rank proof](four-row-bottom.md). For a state $(C,t)$ with
integer target $t$, the output at length $m$ means the integral
homology in size $k$ of $T^mC$ with $4m-3k=t$, interpreted as zero
if no such integer exists. At $(J_{\rm all},0)$ and $m=3q$ this
is exactly the group in (1).

Start a step with $TC$ at target $t-4$. As in §4 of the cited proof
form $Z=D(H^2 TC)[4]$. In mask order $S=0,\dots,15$ take mapping
fibers of the indicated maps to $K_S[d]$, selecting the generators
of label $S$ and size $d$ satisfying
$$
 V(W(S))-3(|S|-d)<t-4.
$$
Every raw fiber is checked to have square-zero differential. Between
operations use unit cancellations at equal labels. If needed also
use changes $u\mapsto u+av$ of basis vectors with the same size and
label and $a\in\mathbb Z$, transforming every incident differential
by the inverse change on the target side. These changes preserve the
labelled chain isomorphism type. On returning to $H(DZ)$ denote the
result by $C'$. The truncation lemma identifies the desired output
at any positive length with that of $(C',t-4)$ at length one less.

The key additional step at this target is a **labelled integral basis
change after truncation**. For each state $i$, the
[certificate](../../experiments/certificates/four-row-lower0.json)
gives a list of pairs $(r,j)$ and two explicit inverse maps
realizing
$$
 C'_i\ \cong\ \bigoplus_{(r,j)} C_j[r],
 \qquad t_j=t_i-4+3r .
$$
The checker verifies both directions on every generator, including
the label, grading, boundary, inverse and target conditions. Thus
there is no dependence on a heuristic search for indecomposable
summands. The number of occurrences of $j$ in this list is $A_{ij}$.

After forgetting labels at state $i$, unit cancellations and basis
changes leave a zero differential in all sizes. Let $c_i$ count
the survivors of size $-t_i/3$, taking zero for a noninteger size.
The preceding isomorphisms give by induction that every output at
length $m$ is free of rank $(A^m c)_i$. In particular
$b_{3q}=(A^{3q}c)_0$. At other lengths the initial state gives zero.

## 2. Exact recurrence

There are 188 states with at most 162 generators each. For
$0\le j\le13$ the nonzero coordinate counts of the columns
$A^j(A^3-I)^7c$ are
$$
 33,28,21,18,13,7,7,1,1,1,1,1,1,0.
$$
Hence $A^{13}(A^3-I)^7c=0$. In the product
$(1-x^3)^7\sum_{m\ge0}(A^m c)_0 x^m$ all coefficients from
degree $34$ on vanish. The checker evaluates every lower coefficient
and obtains exactly the numerator of (1) at $z=x^3$. Its value at
one is eight, so the denominator is reduced. The polynomial formula
follows by expanding $(1-z)^{-7}$. Indeed if $a_j$ is the numerator
coefficient of $z^j$, for $q\ge5$ the polynomial sum
$\sum_{j=0}^{11}a_j\prod_{h=1}^6(q-j+h)/6!$ automatically vanishes
termwise for $j>q$. This proves the claims. $\square$

## Verification

Run from the repository root with Python 3.9+ and the standard library.

~~~sh
python3 experiments/verification/check_four_row_support.py
python3 experiments/verification/check_four_row_lower.py
~~~

The [checker](../../experiments/verification/check_four_row_lower.py)
uses the lower-bound table of the support calculation and the
cube-fiber construction of the bottom-rank proof. It reads just the
basis certificate linked above. On the review machine this second
command took 0.61 seconds with Python 3.12.14 and 1.05 seconds with
Python 3.9.6.
