# A trace formula for straight and twisted four-row strips

**[PROVED, computer-assisted]** Let $X_n^\sigma$ be the matching complex of
the open $4\times n$ grid with the additional edges
$(i,n)(\sigma(i),1)$, $1\le i\le4$, for $n\ge3$. Here $\sigma$ is
the identity or the row reversal. Write $\chi=1$ or $-1$ respectively.
Use size $k$, dimension $k-1$, and deficit $d=3n-2k$.

**Theorem.** Over any field, for all sufficiently long strips the
highest nonzero homology size is $\lfloor3n/2\rfloor$. At $n=2m$
the rank in that size is eventually
$$
 \begin{cases}
  2L_m+12\,\mathbf1_{2\mid m},&\chi=1,\\
  2L_m+4\,\mathbf1_{2\nmid m},&\chi=-1,
 \end{cases}
 \qquad L_m=\varphi^m+(-1/\varphi)^m,\quad
 \varphi=(1+\sqrt5)/2 .
 \tag{1}
$$
For each fixed $d\ge1$, let $\epsilon=d\bmod 2$ and form
$$
 T_d^\sigma(z)=
 \sum_{2m+\epsilon\ge3}\dim\widetilde H_{3m+\epsilon-1-\lfloor d/2\rfloor}
       (X_{2m+\epsilon}^\sigma)\,z^m.
$$
The **reduced** denominator is
$$
 \boxed{(1-z-z^2)^{d+1}(1-z^2)^{2d+1}.}
 \tag{2}
$$
Thus the shortest eventual constant-coefficient recurrence over
$\mathbb Q$ has order $6d+4$. For $d=0$ it has order four.
These statements apply also to integral free ranks. The two
highest integral groups are eventually torsion-free. At any fixed
deficit there are only finitely many possible primary cyclic types
across all lengths. Their multiplicity series are rational.

The result allows a finite initial range at each deficit. The
[short table](four-row-closures.md) shows why this matters. We prove
a stronger coefficient identity valid whenever $n$ exceeds an affine
bound in $d$, with constants uniform over fields.

## 1. Notation and finite propagation

Use the **full six-by-six** matrix $\Gamma(x,u)$ from
[the denominator proof](four-row-denominator.md), before taking
invariants under row reflection. Its ends are $J,C,D_+,D_-,E_+,E_-$.
Write $S=\Gamma^{-1}$, $\Gamma_h=[x^h]\Gamma$, $S_t=[x^t]S$ and
$z=x^2$. The entries of $\Gamma_h$ count homology of pairs of ends
with $h$ intervening columns, using exponent
$2(p(A)+p(B)+3h-2k)$ of $u$. These exponents are nonnegative.
The matrix is symmetric. The permutation $P_\sigma$ fixes $J,C$
and for the twist swaps the signs in each of the two other pairs.
It commutes with $\Gamma$ and $S$. With a twist in an ordinary gap
the pair matrix is $\Gamma_h P_\sigma$. Indeed reflect the columns
on one side of the twist, including that end. Reflection of $C$
can be dealt with by the two-column difference in §1 of the
denominator proof, since $T^2 J$ and $J$ are reflection invariant.
This works even when both ends are $C$ or the gap is empty.

For some $B$ independent of the field, we have the linear bound
$$
 [u^a]S_t=0\qquad\text{if } |t|>B(a+1).
 \tag{3}
$$
In fact the length support of $[u^a]\Lambda$ in the phase calculation
of §2 of the denominator proof is bounded by a constant times $a+1$.
All but bounded pieces of the length consist of complete complementary
periods $W$ of length 61, with linear loss by
[the uniform block theorem, (9)](four-row-uniform.md). At $u=0$
the inverse of $\Lambda$ has fixed Laurent support by that same
phase calculation. At degree $a>0$, the inverse is a sum of
products of at most $a$ positive-degree coefficients, of total
degree $a$, separated and surrounded by at most $a+1$ copies of
the constant inverse. This proves the linear bound after subtracting
the fixed matrix $K_0$ and summing over final phases.

We will work through $u$-degree $D\ge0$. All series identities
below can be read in this truncated ring. Choose an integer
$b>B(D+1)$ with $b=O(D+1)$. Write $n=m_0+b$, where $m_0$ is
a long central interval of columns. Use the three designated
blocks in every complete period of 61 in that interval. For the
ordinary pair with any $i$ ordinary columns before and $j$ after
the interval, where $i+j\le 2b$, replacing all designated blocks
by their complements makes the homology vanish through degree $D$
once $m_0>C(D+1)$, with an absolute $C$. The same is true on
closing the interval with an outside gap of length $b$, with or
without a twist.

Here are details on uniformity of this last assertion. Leave one
complete string $W^{*r}$ untouched. Filter the outside chains,
including the incomplete period, by the sum of generator sizes
before installing the seams to the string. At a fixed associated
graded generator this amounts to adjoining single basis elements
with prescribed end labels, with a fixed shift. If a single outside
cell carries two end labels these become separate one-generator ends
of the string, putting the shift on just one side. Crossings into
the two ends have compatibility determined by those two labels.
With $b\ge2$ the two outside boundary columns of the closure are
distinct. The ordinary pair case just gives two independent ends.
There are only finitely many label choices. The exterior sizes are
$O(b+1)$, since the number of exterior columns is bounded by
$2b+60$ and the initial end complexes are fixed. The bound
$2k\le183r-\eta r+O(b+1)$ for $\eta>0$ now follows on each graded
piece from (9) of the uniform theorem. It passes to the whole
complex by the long exact sequence. This gives the asserted
vanishing, including every negative exponent for the closure.
Increasing $B,C$ covers the harmless lower bounds on the lengths.

## 2. From an interval to a logarithmic derivative

Let $T_n^\sigma(u)$ be the size polynomial of the closed graph with
the exponent $2(3n-2k)$ of $u$. We claim
$$
 T_n^\sigma(u)=[x^n]\operatorname{tr}
       \big(P_\sigma\, x\partial_x\Gamma\, S\big)
       \pmod {u^{D+1}}
 \qquad (n>C'(D+1)).
 \tag{4}
$$
There are no negative exponents on the left in this range.

For a nonempty subset of designated blocks in the central interval
take the exterior-product summands in just that subset and ordinary
columns everywhere else. Give the term the inclusion-exclusion sign
$(-1)^{\#\mathrm{subset}+1}$. Let $l,r$ be the numbers of columns
of the interval before the first and after the last selected block.
Sum the resulting middle factors into a matrix $V_{l,r}$, indexed
by the exposed left end of the first product and right end of the
last. Its entries count the interior pairings with their signs and
multiplicities. A single selected product contributes just its
multiplicity. All $u$-exponents add exactly by equation (6) of the
denominator proof. In particular $V_{l,r}$ has no negative exponents.
The vanishing of the all-complement term and Künneth give
$$
 \Gamma_{i+m_0+j}=\sum_{l,r}\Gamma_{i+l}V_{l,r}\Gamma_{r+j},
 \qquad
 T_n^\sigma=\sum_{l,r}\operatorname{tr}
               (V_{l,r}\Gamma_{r+b+l}P_\sigma).
 \tag{5}
$$
The same matrices work in both expressions. In the second, put
the twist outside the central interval. Cutting any one selected
product opens the remaining loop into ordinary pairings. This is
the point of using a genuine two-ended splitting.

Since $[x^n]\Gamma S=0$ for $n>0$, the right side of (4) equals
$$
 \sum_t (b+1-t)\operatorname{tr}
       (P_\sigma\Gamma_{n-t}S_t)
 =\sum_{i,j\ge0,\ i+j+t=b}
       \operatorname{tr}(P_\sigma\Gamma_{i+m_0+j}S_t).
$$
Indeed the derivative gives factor $n-t$, and subtracting a
constant multiple of the zero coefficient replaces it by $b+1-t$.
By (3), $|t|<b$, so this is the number of choices of $i,j$ and all
satisfy $i+j\le 2b$. Insert the first formula of (5) and move the
trace cyclically. The needed convolution is
$$
 \sum_{i+j+t=b}\Gamma_{r+j}S_t\Gamma_{i+l}
 = [x^{b+r+l}](\Gamma-\Gamma_{<r})S(\Gamma-\Gamma_{<l})
 = \Gamma_{b+r+l}
 \tag{6}
$$
where $i,j\ge0$ and the subscript $<r$ truncates to powers below
$r$. The single-truncation terms vanish by $S\Gamma=\Gamma S=I$.
The doubly truncated term has degree less than $b+r+l$ by (3).
The permutation commutes with all factors of (6), so (5) gives
(4). This argument avoids requiring $n$ to be a multiple of 61.

All these steps work for the threshold counts $b^{[p^a]}$ of
the uniform proof as well. The tensor identity and additivity
hold for these counts, and field bounds imply the vanishing
statements.

## 3. The singular blocks

Take the two row-reflection eigenspaces over $\mathbb Q$ in the
matrix of integer counts, including when the original field has
characteristic two. Write $\Gamma_\pm$ for the restrictions and
$H_\pm=[u^0]\Gamma_\pm$. With $Q=1-z-z^2$ their diagonal blocks
are
$$
 H_+:\quad
 \frac{1}{Q}\begin{pmatrix}1&z\\ z&1-z\end{pmatrix},
 \quad\frac{x^3}{1-z^2},\quad\frac1{1-z},
 \qquad
 H_-:\quad -\frac{x^3}{1-z^2},\quad\frac1{1+z}.
 \tag{7}
$$
Name the blocks $0,D,E$, with $0$ present only in the positive
space. In the two spaces set $\Psi_\pm=H_\pm^{-1}-\Gamma_\pm^{-1}$.
Every positive-degree coefficient of $\Psi$ is a Laurent polynomial
in $x$ by (3). By the parity rule a step of odd $u$-degree connects
$D$ to $0$ or $E$, and a step of even positive degree costs at least
two.

By the determinant derivative identity the trace in (4) is
$$
 x\partial_x\log\det\Gamma_+
   +\chi\,x\partial_x\log\det\Gamma_- .
 \tag{8}
$$
Use logarithmic derivatives for constant terms, so no choice of
logarithm is involved. In positive degree compute the logarithm by
$$
 \log\det\Gamma_\pm-\log\det H_\pm
   =\sum_{j\ge1}\frac1j\operatorname{tr}\big((H_\pm\Psi_\pm)^j\big).
 \tag{9}
$$
This formal series follows by differentiating first in a scalar
multiplying $\Psi$ and integrating term by term. At $u=0$,
$\det H_+=x^3/(Q(1-z^2)(1-z))$ and
$\det H_-=-x^3/((1-z^2)(1+z))$. The positive-length coefficients
in (8) are exactly (1). The poles at $1,-1$ both occur, also in
the twisted case.

At $u^{2d}$, $d\ge1$, (9) uses closed walks of total cost $2d$.
Successive visits to block 0 cost at least two, including the wrap
around. Hence there are at most $d$ factors singular at a root of
$Q$. There are at most $2d$ factors singular at either unit root,
since every step costs at least one. The derivative increases these
pole bounds by at most one. All terms in (8) have $x$-parity $d$
in this degree. For example this follows from (4) for all large
positive powers, and for the entire rational expression from the
weights. In detail a monomial $x^h u^a$ in position $A,B$ of
$\Gamma$ satisfies
$a\equiv 2p(A)+2p(B)+6h\bmod 4$.
For $S$ the two endpoint signs are negative, by inverting the
diagonal change of variables $u\mapsto\mathrm i u$, $x\mapsto-x$.
They cancel in the trace, also with $P_\sigma$. Dividing by
$x^\epsilon$ thus leaves a rational function of $z$ up to finitely
many Laurent terms. Equation (4) shows that the actual series and
this function differ only by a Laurent polynomial.

## 4. Noncancellation

At a root $r$ of $Q$, the leading order $d$ in (9) requires $d$
visits to block 0, with cost exactly two between visits. The passage
matrix is the $A$ of §4 of [the denominator proof](four-row-denominator.md).
Each cyclic walk weighted by $1/j$ can be rooted at a visit to
0 instead, with weight $1/d$. To see this, sum over the $d$ marks
and move each to the first position by trace cyclicity. This uses
positions with multiplicity even for periodic walks. With
$N=(QH_0)|_{z=r}$ of rank one and $x^2=r$, the leading coefficient
after multiplication by $Q^d$ is therefore
$$
 \frac1d \operatorname{tr}((NA)^d)
   =\frac1d\left(x\lim_{z\to r}Q^2 F_1(z)\right)^d\ne0.
$$
Here $F_1$ is the odd top series for the open strip. The last identity
uses $N=N e_J e_J^{\mathsf t}N$ and the cost-two calculation there.

At $z=1$, order $2d$ requires alternating $D,E$ steps of cost
one in the positive space. At $z=-1$ the same holds in the negative
space. We record the two required transitions explicitly. Write
$g_\pm=[u]\Gamma_\pm^{DE}$. Then
$$
 g_+=\frac{2}{(1-z)^2},\qquad
 g_-=\frac{-2}{(1-z^2)(1+z)}.
 \tag{10}
$$
Indeed the normalized cost one here has the old deficit two in
the [even calculation](four-row-even-second.md). In that calculation
expand both ends through their first returns, with normalized
costs, writing $R$ for the five-end return matrix. In the $D,E$
position of $[u](I-R)\Gamma(I-R)^{\mathsf t}$, using just those five
indices, the coefficient vanishes for $h\ge7+4=11$ by the double
residual bound. At cost zero the two relevant pure transitions are
$z^2 I$ and $zP$, with $P$ the swap. At cost one an extra term
involving a return from one side multiplies a zero-layer block
on the other. By (7) that block times the corresponding pure
difference is $I$ for $E$ and $x^3 P$ for $D$. The $D\to E$ returns
have length at most six, the $E\to D$ ones at most three. Consequently
$(1-z^2)(1\mp z)g_\pm$ has length below eleven. The initial $D_+$
against $E_+,E_-$ values for $h=0,2,\ldots,10$ are
$$
 (0,3,1,6,2,9),\qquad(2,1,5,2,8,3).
$$
Adding and subtracting and multiplying by the two polynomials proves
(10). Odd lengths cannot occur in these entries by the grading.

Since $\Psi_1=H^{-1}[u]\Gamma H^{-1}$, its $DE$ and $ED$ entries
are both $2(1+z)/x^3$ on the positive space and $2/x^3$ on the
negative one. For the two-step loop multiply the two entries by
the two leading block residues. With $x=1$ at $z=1$, multiplying
each singular block by $1-z$ gives $1/2,1$, hence loop value 8.
With $x=\mathrm i$ at $z=-1$, multiplying by $1+z$ gives
$\mathrm i/2,1$, hence loop value $-2\mathrm i$. The two starting
points and $1/(2d)$ give leading coefficients $8^d/d$ and
$\chi(-2\mathrm i)^d/d$, respectively, before applying
$x\partial_x$ and dividing by $x^\epsilon$. Both are nonzero.
The derivative increases each positive pole order by exactly one,
proving (2).

## 5. Coefficients and integral consequences

Put $r=1/\varphi$, $q=1+r^2$ and $\gamma=20+11\sqrt5$. At $r$ the
leading coefficient for $(1-z/r)^{-d-1}$ after the derivative and
parity division is $2r^{\lfloor d/2\rfloor}\gamma^d$. This follows
from $\lim Q^2 F_1=q\gamma$ and the factor $2z\partial_z$ acting
on the pole. Thus for both closures the rank is asymptotic to
$$
 2r^{\lfloor d/2\rfloor}\gamma^d\binom{m+d}{d}\varphi^m
$$
for each fixed $d$, with (1) giving $d=0$. In particular it is
positive in the top size for all sufficiently large lengths.
Equation (4) already excludes any higher size then.

For fixed $d$, only finitely many coefficients of $S$ in $x,u$
are used in (9), with a uniform bound by (3). They in turn use
only finitely many short end pairings, by coefficientwise inversion
in $u$ starting with the fixed Laurent inverse of (7). The rank
and threshold possibilities at those finitely many lengths are
finite. This gives uniformity in the original field, and the
thresholds $[p^a]$ agree with free ranks for all but finitely
many prime powers, also allowing the finite initial range. To
recover individual elementary divisor counts, take successive
threshold differences and alternate over sizes above the requested
one as in §6 of the uniform theorem. Only finitely many higher sizes
matter, since all negative deficits vanish at sufficiently long
length. This proves rationality and the uniform bound on types.

In particular (4) through degree two in $u$ agrees for all fields.
Indeed by the endpoint padding in §1 of
[the propagation proof](four-row-torsion-propagation.md) any
difference at exponent $a\le2$ for a pair of ends would produce
a difference in the ordinary strip at exponent at most $a+4\le6$.
For field dimensions compared with rational rank the difference
is nonnegative and additive, so the same padding argument works.
For $C$ use the gap differences. The ordinary strip has equal ranks
over all fields through deficit three. The closure therefore has
equal ranks over all fields in the top size for all sufficiently
large lengths. Universal coefficients imply freeness there and
one degree below. $\square$

The [internal review](../reviews/four-trace.md) includes an independent
calculation of the required short pairings and boundary kernels.
The [finite check](../../experiments/verification/check_four_row_trace.py)
for the extra data in (10) uses only the public integer basis
certificate. Use `python3 experiments/verification/check_four_row_trace.py`.
