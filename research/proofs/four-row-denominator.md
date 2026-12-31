# Exact denominators at every fixed four-row deficit

**[PROVED, computer-assisted]** Let
$X_n=M(P_4\square P_n)$. Write $d=2j+\epsilon$ with
$\epsilon\in\{0,1\}$. For a field $K$ set
$$
 F_d(z)=\sum_{m\ge0}
 \dim_K\widetilde H_{\lfloor3(2m+\epsilon)/2\rfloor-1-j}
 (X_{2m+\epsilon};K)\,z^m .
$$
At $n=0$ use the augmented complex consisting of just the empty
matching. The size $k$ of the indicated group satisfies $3n-2k=d$.
Put $Q=1-z-z^2$.

**Theorem.** We have $F_0=1/Q$. For every $d\ge1$ the **reduced**
denominator of $F_d$, normalized to constant coefficient one, is
$$
 \boxed{Q^{d+1}(1-z)^{2d-1}(1+z)^d.}
 \tag{1}
$$
In particular the shortest eventual constant-coefficient recurrence
over $\mathbb Q$ has order $5d+1$. The length at which it starts
can depend on $d$. The same conclusions hold for the integral
free rank. All ranks and dimensions in the generating functions
are ordinary integers, including when $K$ has positive characteristic.

The leading terms at the unit roots are especially simple.
$$
\begin{aligned}
 \lim_{z\to1}(1-z)^{2d-1}F_d(z)&=81\cdot8^{d-1},\\
 \lim_{z\to-1}(1+z)^d F_d(z)&=(-1)^{\lceil d/2\rceil}4^{d-1}.
\end{aligned}
\tag{2}
$$
The leading term at either zero of $Q$ is determined by $F_1$.
Writing $r$ for such a zero, we have
$$
 \lim_{z\to r}Q(z)^{d+1}F_d(z)
   =r^{\lfloor d/2\rfloor}
      \left(\lim_{z\to r}Q(z)^2 F_1(z)\right)^d .
 \tag{3}
$$
We also obtain denominator bounds on individual primary cyclic
multiplicities in §6. See [primary propagation](four-row-torsion-propagation.md)
for a sharper result and [the audit](../reviews/four-uniform.md) for
the signs and the checks of both block arguments.

The proof uses the [uniform block theorem](four-row-uniform.md)
and the [even second-highest calculation](four-row-even-second.md).
The key point is that the **inverse** of a small matrix of ordinary
pair series has Laurent polynomial coefficients in each normalized
deficit. This removes the auxiliary period 61 from the generating
functions.

## 1. Normalized pair series

Use the same six ends $J,C,D_+,D_-,E_+,E_-$ and operations $G_h$
as in the uniform block theorem. Here $C=C_2$. Give these ends
the following weights, for recording degrees in this proof only.
$$
 p(J)=0,\qquad p(C)=4,\qquad
 p(D_\pm)=3/2,\qquad p(E_\pm)=1.
$$
For an end pair $A,B$, gap $h$ and size $k$ use weight
$$
 w=p(A)+p(B)+3h-2k .
$$
Form a six-by-six matrix
$$
 \Gamma_{AB}(x,u)=
 \sum_{h\ge0}\sum_k\dim_K H_k(G_h(A,B);K)\, x^h u^{2w}.
 \tag{4}
$$
In particular $[u^{2d}]\Gamma_{JJ}=x^\epsilon F_d(x^2)$.
All exponents of $u$ will be nonnegative. Use $z=x^2$ below and
let $P$ be the two-by-two matrix interchanging the signs.

**Zero layer.** The constant term $\Gamma_0=[u^0]\Gamma$ has
three diagonal blocks, in the indicated order.
$$
 H_J=\frac1Q\begin{pmatrix}1&z\\z&1-z\end{pmatrix},\qquad
 H_D=\frac{x^3 P}{1-z^2},\qquad H_E=\frac{I+zP}{1-z^2}.
 \tag{5}
$$
Every off-block entry of $\Gamma_0$ vanishes.

To prove this first omit $C$. The old end weights in the even
calculation exceed the present ones by $0,1/2,1$ at $J,D,E$,
respectively. Thus $w\le0$ requires old deficit at most two.
In that range, once $h\ge L_A+L_B$ with $L_J,L_D,L_E=10,7,4$,
the double residual in the even calculation vanishes. Expanding
both ends gives an exact recurrence by inclusion-exclusion.
Take the sum over left returns and the sum over right returns,
and subtract the sum over both returns. A return of length $l$,
shift $s$ from $A$ to $U$ reduces the gap by $l$ and the requested
weight by
$$
 p(A)-p(U)+3l-2s.
$$
These costs are all nonnegative. The only zero ones are the six
pure returns of [the uniform theorem, (7)](four-row-uniform.md).

The [verifier](../../experiments/verification/check_four_row_denominator.py)
checks these costs and the 192 initial pairs $h<L_A+L_B$,
requiring no negative weights and the claimed zero coefficients.
Induction in the gap gives no negative weights at any length.
At weight zero only pure returns remain. The claimed coefficients
satisfy the one-sided pure recurrence on either side in the
needed range, so they also satisfy inclusion-exclusion. Indeed
for $J,J$ the even-gap values are Fibonacci numbers starting with
$1,1$. Two discs contribute one exactly for opposite signs and
$h\equiv3\bmod4$. Two $E$ ends contribute one exactly for equal
signs at $h\equiv0\bmod4$ or opposite signs at $h\equiv2\bmod4$.
Different families contribute zero. This verifies the induction.
Only the equality and vanishing statements on the zero layer are
used here.

Now $T^2J\simeq J[3]\oplus C[1]$ and the choice $p(C)=4$ make
both terms preserve $w$. Thus the coefficient for $(C,B)$ at gap
$h$ is that for $(J,B)$ at $h+2$ minus that at $h$, at each
fixed $w$. This also applies on the other side. It proves the
remaining entries of (5) and nonnegativity of exponents.

## 2. Removing the auxiliary period

We give the formal inversion argument in detail. Work in
$\mathbb Q((x))[[u]]$. Write the three exterior products removed
at their respective positions in the period as sums of terms
$(U\boxtimes V)[s]$ with multiplicities. In every term the block
length $\ell$ satisfies
$$
 3\ell-2s=p(U)+p(V).
 \tag{6}
$$
For a gluing with such a term, (1) of the uniform theorem and
Künneth express its dimensions as the product of two pair series
for the two gaps. By (6) the exponents in $u$ add without any
correction.

Use 61 positions modulo 61, numbered starting at zero. For any
matrix of series $F$, let $\mathcal L(F)$ have rows and columns
indexed by an end and a position. Its entries are given by
$$
 \mathcal L(F)_{(A,i),(B,j)}
   =\sum_{h\equiv j-i\bmod61} x^h[x^h]F_{AB}.
$$
This also applies to Laurent series. It is an injective unital
algebra homomorphism, since a chosen first length determines the
intermediate position in a matrix product. A matrix with Laurent
polynomial coefficients in each $u$-degree has the same property
after applying $\mathcal L$, and conversely by summing over the
final positions.

Let $K_0$ be the finite matrix of removed terms. For each copy of
$(U\boxtimes V)[s]$ in a block beginning at $a$ of length $\ell$,
insert $x^\ell$ in row $(U,a)$ and column $(V,a+\ell)$.
The pairs $(a,\ell)$ are $(0,12),(22,9),(41,10)$ by (8) of the
uniform theorem. In particular $K_0$ is independent of $u$.

For each starting position, consider ordinary intervals of length
$h\ge0$, replacing each of the three designated blocks in each
period by its complement **only when the whole block lies in the
interval**. Keep the original weights (4) with $h$ the total
length. Denote this matrix of pair series, including the initial
and final positions, by $\Lambda$. Put $G=\mathcal L(\Gamma)$.
Inclusion-exclusion over the designated blocks gives
$$
 \Lambda=G-GK_0G+GK_0GK_0G-\cdots
        = (G^{-1}+K_0)^{-1}.
 \tag{7}
$$
Indeed the selected blocks are disjoint and ordered from left
to right. Every ordinary gap between them has nonnegative length
and carries exactly the appropriate entry of $G$. The initial
and terminal gaps allow the interval to begin and end anywhere.
The phase constraint forces each selected block to be one of the
designated occurrences. Their lengths are positive, so each
coefficient in $x$ is a finite sum. Equation (6) accounts for
the shifts. Equivalently multiply the series in (7) by $I+GK_0$
on the left and use that $G$ is invertible. Invertibility follows
from (5), since the inverse blocks of $\Gamma_0$ are
$$
 \begin{pmatrix}1-z&-z\\-z&1\end{pmatrix},\qquad
 x^{-3}(1-z^2)P,\qquad I-zP .
 \tag{8}
$$

At a fixed exponent of $u$ the entries of $\Lambda$ are polynomials
in $x$. A long interval contains a string of complete periods with
only finitely many choices of pieces on either end. Apply (9) of
the uniform theorem with these pieces absorbed into the fixed
end complexes. This bounds $h$ at the given exponent, independent
of the field.

Equation (7) at $u=0$ gives
$$
 ([u^0]\Lambda)^{-1}=\mathcal L(\Gamma_0^{-1})+K_0 ,
$$
a Laurent polynomial matrix by (8). Invert $\Lambda$ recursively
in $u$. Every coefficient of $\Lambda^{-1}$ is therefore a Laurent
polynomial, since only sums and products of earlier coefficients
and this constant inverse occur. Subtracting $K_0$ and using (7)
proves
$$
 \boxed{[u^a]\Gamma^{-1}\in
       \operatorname{Mat}_{6\times6}(\mathbb Q[x,x^{-1}])
       \quad(a\ge0).}
 \tag{9}
$$
No degree bound for the Laurent polynomials is needed to locate
the poles.

## 3. Counting possible poles

Simultaneously exchanging the two signs of both $D$ and $E$ fixes
$\Gamma$, by reflection in the rows. For entries involving $C$
this also follows from the gap difference in §1. Restrict to
vectors constant on each sign pair. This four-dimensional space
still contains the coordinate of $J$. On it the three blocks of
$\Gamma_0$ become
$$
 H_0=H_J,\qquad H_1=\frac{x^3}{1-z^2},\qquad
 H_2=\frac1{1-z}.
 \tag{10}
$$
We number the three blocks $0,1,2$, with block 0 of size two.
For the rest of the proof write $H$ for their block diagonal
matrix, and keep the notation $\Gamma$ for the restricted matrix.
The inverse restriction is valid since the inverse also preserves
this space. By (9) we may set
$$
 \Psi=H^{-1}-\Gamma^{-1}
      =\sum_{a\ge1}u^a\Psi_a,\qquad
 \Gamma=H+H\Psi H+H\Psi H\Psi H+\cdots .
 \tag{11}
$$
Each $\Psi_a$ is a Laurent polynomial matrix in $x$.
For a step between blocks $i,j$, its $u$-degree $a$ is congruent
to $i-j$ modulo two. This is immediate for $\Gamma$ by (4).
The rule is preserved by matrix multiplication and inversion since
the constant coefficient is block diagonal. Thus each step has
cost at least one and a step of even cost has cost at least two.

In a contribution to $[u^{2d}]\Gamma_{JJ}$ in (11) the block
sequence starts and ends at 0. Count one visit for each occurrence
of $H_i$, including both ends. Between successive visits to a
given block there is cost at least two. Therefore at most $d+1$
visits are to block 0 and at most $d$ are to block 1, since the
latter also needs a step to enter and a step to leave. For $d\ge1$
there are at most $2d-1$ visits to blocks 1 and 2 combined, since
the whole sequence has at most $2d+1$ vertices and both ends are
in block 0. Formula (10) now bounds the pole orders by (1).
After multiplying by the proposed denominator we have a Laurent
polynomial in $x$ with only nonnegative degrees, by the original
power series. All its powers have parity $\epsilon$. Thus after
removing $x^\epsilon$ it is a polynomial in $z$.

## 4. Attaining the bounds

We justify why the highest permitted pole orders persist at every
deficit. Write $e$ for the $J$ coordinate vector in block 0 and
$\Psi^{ij}_a$ for the indicated block of $\Psi_a$.
The known series in [deficit one](four-row-odd.md)
and [deficit two](four-row-even-second.md) have the form
$$
 F_1=\frac{P_1}{(1-z^2)Q^2},\qquad
 F_2=\frac{z^2P_2}{(1-z)^3(1+z)^2Q^3}.
$$
Here
$$
 P_1=1+7z+21z^2+64z^3+60z^4+11z^5-2z^6.
$$
We use $P_1(1)=162$, $P_1(-1)=-2$,
$P_2(1)=-2592$ and $P_2(-1)=-32$.
The polynomial $P_1$ is nonzero at both roots of $Q$, by reduction
modulo the irreducible quadratic.

**At a root $r$ of $Q$.** Choose $x$ with $x^2=r$.
To have $d+1$ visits to block 0, each passage between consecutive
ones costs exactly two. Each is either a direct step or two
steps via block 1. Put
$$
 A=\Psi^{00}_2+\Psi^{01}_1 H_1\Psi^{10}_1 .
$$
The contribution to the leading limit after multiplication by
$Q^{d+1}$ is
$$
 e^{\mathsf t} N(AN)^d e,\qquad N=(QH_0)|_{z=r},
$$
evaluating $A$ at the chosen $x$. The symmetric matrix $N$ has
rank one and $e^{\mathsf t}Ne=1$, so this is the $d$-th power
of $e^{\mathsf t}NANe$. The latter is the limit for $d=1$,
namely $x\lim_{z\to r} Q^2 F_1(z)$. Dividing the general answer
by $x^\epsilon$ proves (3), with nonzero right side.

**At $z=1$.** Take $x=1$. To have $2d-1$ singular factors all
steps must cost one and all intermediate vertices must lie in
blocks 1 and 2. The only pattern is
$$
 0,\ 1,\ 2,\ 1,\ \ldots,\ 2,\ 1,\ 0 .
$$
Both singular blocks are scalar. Put $c_i=\lim_{x\to1}(1-z)H_i$
for $i=1,2$. The leading limit at deficit $d$ is therefore that
at $d=1$ times the $(d-1)$-st power of the scalar
$c_2\Psi^{12}_1 c_1\Psi^{21}_1$ at $x=1$.
The first two limits from the displayed formulas are 81 and 648.
Their ratio is eight, giving the first line of (2).

**At $z=-1$.** Take $x=\mathrm i$, with $\mathrm i^2=-1$.
Only block 1 is singular. For $d$ visits to it the initial and
final steps each cost one. Each of the other $d-1$ passages
between visits costs two. The intervening matrix entry is
$$
 D=\Psi^{11}_2+
   \Psi^{10}_1H_0\Psi^{01}_1+
   \Psi^{12}_1H_2\Psi^{21}_1 .
$$
This is a scalar regular at $\mathrm i$. Consequently the leading
limits for $x^\epsilon F_d(x^2)$ after multiplication by
$(1+z)^d$ form a geometric sequence, with multiplier
$D\lim_{x\to\mathrm i}(1+z)H_1$ evaluated there.
The first two limits are $-\mathrm i$ and $-4$.
The multiplier is $-4\mathrm i$. Division by $\mathrm i^\epsilon$
now gives the second line of (2).

All three upper bounds are attained. This proves (1) and the
statement about the recurrence order. In fact any eventual
recurrence clearing all sufficiently high coefficients gives
a polynomial multiple of the series, so its denominator must
contain the reduced one.

## 5. Consequences for ranks

Partial fractions in (1) show that, for each fixed field and all
sufficiently large $m$, the rank at $n=2m+\epsilon$ has the form
$$
 A(m)\varphi^m+B(m)(-\varphi^{-1})^m
       +C(m)+(-1)^mD(m),\qquad
 \varphi=(1+\sqrt5)/2.
$$
The four polynomials have exact degrees $d,d,2d-2,d-1$ for
$d\ge1$, respectively. The two polynomial terms with unit-modulus
bases have leading coefficients
$$
 \frac{81\cdot8^{d-1}}{(2d-2)!},\qquad
 \frac{(-1)^{\lceil d/2\rceil}4^{d-1}}{(d-1)!}.
$$
The first exponential term agrees with the leading term in
[the uniform asymptotics](four-row-asymptotic.md).
The argument allows an initial polynomial part in the generating
function and hence a finite initial exception to this expression.

## 6. Bounds on primary multiplicities

Let $M_d^{p^a}(z)$ be the series counting cyclic summands of order
exactly $p^a$ in the corresponding integral group. For $d\ge3$ a
denominator bound is
$$
 Q^{d-2}(1-z)^{2d-6}(1+z)^{d-3}.
 \tag{12}
$$
This means divisibility of the reduced denominator. It permits the
zero series. In fact the previously proved
[three highest groups](four-row-odd-second.md) already give zero
for $0\le d\le5$.

Indeed replace every homology count in (4) by the integer
$b_k^{[p^a]}$ from (13) of the uniform block theorem. It counts
the free rank plus the number of primary cyclic factors of order
divisible by $p^a$ in sizes $k,k-1$. It is additive on direct sums
and multiplicative under tensor product. It is between the rational
rank and the mod-$p$ dimension. Hence the finite zero-layer checks
remain valid, the string-of-complements bound still applies, and
the initial $F_1,F_2$ are unchanged. The proof of (1)–(3) applies
verbatim. Subtracting the functions at $p^a$ and $p^{a+1}$ cancels
the leading pole at each of the four roots. In deficit $b\ge1$
the resulting series has denominator dividing
$$
 Q^b(1-z)^{2b-2}(1+z)^{b-1}.
$$
The difference counts $M_b^{p^a}+M_{b+2}^{p^a}$. Starting with
$b=d-2$ and proceeding down by twos isolates $M_d^{p^a}$.
The denominators of earlier differences all divide the first one,
and the difference at $b=0$ vanishes. This proves (12).
$\square$

## Reproduction

Use Python 3.9+ and the standard library.

~~~sh
python3 experiments/verification/check_four_row_uniform.py
python3 experiments/verification/check_four_row_denominator.py
~~~

The second verifier checks all 192 initial pairs of §1, the
zero costs of the indicated returns and positivity of all other
return costs. It evaluates the short numerators at the unit roots
and checks their remainders modulo $Q$, including the already
known [deficit-three series](four-row-odd-second.md) as a separate
numerical comparison.
