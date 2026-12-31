# Growth of the guaranteed four-row summands

**[PROVED, computer-assisted]** Use the numbers $c_{n,d}$ of the
[attachment theorem](four-row-returns.md). They count wedge factors
which exist for every graph attached by any set of edges at the
right boundary. On an ordinary four-row strip they count spheres of
dimension $(3n-d)/2-1$. There are two different useful limits.

## Total number

There are positive constants $C,\rho$ with
$$
\sum_{d\ge0}c_{n,d}\ \sim\ C\rho^{-n},\qquad
0.4376372<\rho<0.4376373 .
\tag{1}
$$
In particular the exponential factor is about $2.284997$ per
column. For $H=K_7$ this counts a guaranteed direct sum of that
many cyclic groups of order three, summed over all dimensions.
The estimate concerns the explicit summands. Additional ones may
exist.

Write $U=(D,E)$ for the two other indices in the folded table
$R,L$ of the attachment theorem. Put
$$
\begin{aligned}
V&=(I-R_{UU})^{-1},\\
K&=R_{JJ}+R_{JU} V R_{UJ},\\
P&=L_J+R_{JU} V L_U .
\end{aligned}
$$
Thus (2) of that theorem is $P/(1-K)$ by solving the two auxiliary
equations first. At $y=1$, both row sums of $R_{UU}$ are strictly
less than one at $x=0.44$. All entries have nonnegative coefficients,
so $V$ is analytic in the closed disc of that radius. The same is
true for $P,K$. The [checker](../../experiments/verification/check_four_row_returns.py)
uses rational arithmetic to verify the row sums and
$K(0.4376372,1)<1<K(0.4376373,1)$.

Since $K$ is strictly increasing on the positive interval, $K=1$
has a unique positive root there. It is simple. A root on the
circle of radius $\rho$ would require equality in the triangle
inequality with every nonzero summand real and positive. The terms
of degrees two and five force that root to be $\rho$. There is
none of smaller modulus. Subtract the simple pole. The remaining
function is analytic in a strictly larger disc, proving (1) with
$C=P(\rho,1)/(\rho K_x(\rho,1))>0$.

## A fixed distance below the highest dimension

Let $\varphi=(1+\sqrt5)/2$, $r=\varphi^{-1}$, $q=1+r^2$ and
$\gamma=20+11\sqrt5$. For fixed $d\ge0$ put
$n=2m+\epsilon$ with $\epsilon=d\bmod 2$. Then
$$
c_{2m+\epsilon,d}=
\frac{r^{\lfloor d/2\rfloor}\gamma^d}{q}
\binom{m+d}{d}\varphi^m
+O_d\big((m+1)^{d-1}\varphi^m\big).
\tag{2}
$$
This corresponds to $\lfloor d/2\rfloor$ dimensions below the
highest dimension in the given parity.

For the proof let $z=x^2$. At $y=0$ we have
$P=K=z+z^2$. The auxiliary determinant at $y=0$ is
$(1-z^2)(1-z)$, so all fixed $y$-coefficients of $P,K$ are regular
for $|x|<1$. The first-order term is $[y]K=xW(z)$ with
$$
W(z)=z^2(10+32z+13z^2)
+\frac{2z^3(5+4z)(5+5z+z^2)}{1-z^2}.
$$
Indeed a weight-one return to $J$ is direct or goes through a disc
with any number of weight-zero disc loops. Entering $E$ precludes
a return to $J$ of weight one. Using $r^2=1-r$ gives $W(r)/q=\gamma$.

Expand $1/(1-K)$ about $y=0$. In $[y^d]P/(1-K)$ the term with the
largest possible denominator power is
$$
\frac{(z+z^2)x^d W(z)^d}{(1-z-z^2)^{d+1}} .
$$
All other terms have at most $d$ copies of the last denominator.
Every term has parity $\epsilon$ in $x$, since a return's length
and deficit have the same parity. Divide by $x^\epsilon$ to obtain
rational functions of $z$. At $z=r$ the coefficient of
$(1-z/r)^{-d-1}$ is
$$
\frac{r^{\lfloor d/2\rfloor}W(r)^d}{(1+r^2)^{d+1}}
$$
by $1-z-z^2=(1-z/r)(1+rz)$. All other poles have larger modulus.
Partial fractions prove (2), also for $d=0$ where the error is
exponentially smaller.

The exact [top](four-row-odd.md) and [second highest](four-row-odd-second.md)
series give a check for the first four deficits. The coefficient of
$(1-z/r)^{-d-1}$ in each true series is as follows.

| $d$ | Normalized leading coefficient |
|---|---|
| 0 | $(5+\sqrt5)/10$ |
| 1 | $(31+15\sqrt5)/2$ |
| 2 | $440+201\sqrt5$ |
| 3 | $19855+8860\sqrt5$ |

Each is $r^{\lfloor d/2\rfloor}\gamma^d/q$. Thus the explicit
summands account for the full leading term in all four of these
degrees. The [residual bound](four-row-asymptotic.md) proves the same
agreement at every fixed deficit and gives the next term of each
true rank.
