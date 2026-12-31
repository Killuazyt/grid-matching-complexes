# Moving the pole as the deficit grows

**[PROVED, computer-assisted]** In the open four-row strip let $\beta_{n,d}$
be the Betti number over an arbitrary field in dimension $k-1$,
where $d=3n-2k\ge0$. Set
$$
 N=(n-d)/2,\qquad k=3N+d,\qquad
 r=(\sqrt5-1)/2,\quad\varphi=1/r,\quad q=1+r^2,\quad
 \gamma=20+11\sqrt5 .
$$
Only lengths of the prescribed parity are used. Write $c_{n,d}$
for the simultaneous factors of the [return construction](four-row-returns.md).
They are actual spheres for the open strip and suspensions of the
attached matching complex in the general construction.

**Theorem.** As $N\to\infty$ and $0\le d=o(N^{2/3})$ we have
$$
 \begin{aligned}
 \beta_{n,d}&\sim
 \frac{\varphi^N}{q}\frac{(\gamma N)^d}{d!}
            \exp(\kappa d^2/N),\\
 c_{n,d}&\sim
 \frac{\varphi^N}{q}\frac{(\gamma N)^d}{d!}
            \exp(\kappa_c d^2/N),\\
 \kappa&=\frac{179743-98832\sqrt5}{16810},\qquad
 \kappa_c=\frac{45743}{16810}-\frac{113301\sqrt5}{42025}.
 \end{aligned}
 \tag{1}
$$
In particular $\Delta=\kappa-\kappa_c=13400/1681-133779\sqrt5/42025$
is positive, about $0.85333$. If $d/\sqrt N\to \tau$ is finite,
$$
 \boxed{\displaystyle \frac{c_{n,d}}{\beta_{n,d}}\ \longrightarrow\
               \exp(-\Delta\tau^2).}
 \tag{2}
$$
When $d/\sqrt N\to\infty$ and $d/N$ stays sufficiently small the
ratio tends to zero. This describes coverage by one explicit
construction. It puts no upper bound on all possible sphere
summands.

There is also a uniform asymptotic formula at sufficiently small
positive linear slopes, given in (9). For both [closed strips](four-row-trace.md),
if $T^\sigma_{n,d}$ denotes the Betti number in the same size,
$$
 \frac{T^\sigma_{n,d}}{\beta_{n,d}}\to 2q
 \qquad(d=o(N)).
 \tag{3}
$$
All equivalences above are uniform over fields. Free ranks follow
by choosing $\mathbb Q$. See [seam losses](four-row-seam-loss.md),
[primary thresholds](four-row-thresholds.md) and [the review](../reviews/four-moving.md).

## 1. A meromorphic function from a finite calculation

Use the variables $x,u$ of the [six-end matrix](four-row-denominator.md).
Set
$$
 z=x^2,\qquad v=xu^2.
$$
Thus $x^n u^{2d}=z^N v^d$. Use $F(z,v)=\Gamma_{JJ}(x,u)$ for the
open strip, including the augmented empty strip. In this section the
homology count may also be the threshold (13) of
[the uniform theorem](four-row-uniform.md). It lies between the
rational rank and the mod-$p$ dimension and has the same algebraic
properties used in the inversion.

Choose a fixed $R$ with $r<R<1$. For a small positive $\delta$ the
matrix $S=\Gamma^{-1}$ is analytic on
$$
 \delta\le |x|\le\sqrt R,\qquad |u|\le u_0
 \tag{4}
$$
for some $u_0>0$, with bounds independent of the count. Throughout,
analyticity on a compact set means on some open neighbourhood.
To prove this, take the matrix $\Lambda$ with the three designated
blocks replaced by their complements wherever fully present. Its
degree-$a$ coefficient has length at most $C(a+1)$ by the linear
drop for strings of complete periods. At length $h$ its coefficients
are bounded by $C_1^{h+1}$, since it is a direct summand of the
ordinary pair and each column adds only a bounded number of binary
edge choices. These bounds give normal convergence of $\Lambda$
for bounded $x$ and sufficiently small $u$. Its value at $u=0$
has Laurent polynomial inverse by (7)–(8) in the denominator proof,
independent of the field. Thus it is uniformly invertible in (4)
after reducing $u_0$. Summing the entries of $\Lambda^{-1}-K_0$
over final phases reconstructs $S$. The same argument works for
thresholds by domination.

At $u=0$ the determinant of $S$ has only the two simple zeros
$x=\pm\sqrt r$ in this annulus, by the three blocks (8) of the
denominator proof. Uniform convergence keeps the determinant
nonzero outside small discs about them. Each disc contains just
one simple zero, depending analytically on $u$, by the argument
principle and the implicit function theorem. The $JJ$ cofactor
is nonzero there, since at $u=0$ the $JJ$ entry of $\Gamma$ is
$1/Q$, $Q=1-z-z^2$. Take $\delta$ small enough that the original
series for $\Gamma$ converges absolutely near $|x|=\delta$,
$|u|\le u_0$. The inverse identity there follows by the formal
coefficient identities, so $\Gamma=S^{-1}$ continues that series.

On passing to $z,v$ the $JJ$ entry gives a single meromorphic
function on the annulus $\delta^2\le |z|\le R$, $|v|\le v_0$
for a uniform $v_0>0$. To check descent, the exponents in
$\Gamma_{JJ}$ have $u$-degree $2d$ and $x$-degree congruent to
$d$ modulo two. Hence the choices of square roots agree, first
near the inner boundary and then by continuation. Equivalently,
use the even $u$-series and the symmetry under
$(x,u)\mapsto(-x,\mathrm i u)$. The determinant of $S$ and its $JJ$ cofactor
themselves descend to analytic functions. In the grading rule of
§3 of the trace proof their two sums of endpoint weights agree
and are integers, since $\sum_A p(A)=9$ and $p(J)=0$. Apply the
implicit function theorem to this descended determinant at $r$.
The sole pole in $z$ is simple, at $p(v)$ with $p(0)=r$. Its conjugation symmetry makes it real
and positive for small real $v$. In a neighbourhood of this pole
write
$$
 F(z,v)=\frac{a(v)}{1-z/p(v)}+\text{an analytic function},
 \qquad a(0)=1/q.
 \tag{5}
$$
All analytic bounds and neighbourhoods can be chosen uniformly.
For example the determinant and cofactor are uniformly close to
their values at $u=0$ on fixed boundary circles. Cauchy estimates
and the residue formula there give the required uniform bounds on
the pole, its residue and their derivatives on smaller discs.

For $c_{n,d}$ the [three-end formula](four-row-growth.md) gives
$F_c=P/(1-K)$ after substituting $y=u^2=v/x$. Its auxiliary
determinant at zero is $(1-z^2)(1-z)$, nonzero on $|z|\le R$.
All monomials have length at least their deficit, with the same
parity. Hence this function also has one simple pole $p_c(v)$
on the annulus, with $p_c(0)=r$ and $a_c(0)=1/q$.

For the two closures use the right side of (4) of the
[trace theorem](four-row-trace.md). Its Laurent coefficients agree
with the actual counts for the desired indices $n>C'(2d+1)$.
The expression descends in the same way by the trace parity rule.
The only singular factor of its determinant expression in (4)
comes from the positive space, at the very same $p(v)$ as for $F$.
In the variables $z,v$ the derivative at fixed $u$ acts by
$2z\partial_z+v\partial_v$. Acting on $-\log(p(v)-z)$ shows that
the residue in the normalization of (5) is
$$
 a_\sigma(v)=2-vp'(v)/p(v).
 \tag{6}
$$
Both signs have this residue. Taking $d/N$ small enough ensures
that (4) of the trace theorem applies. No assertion about a common
initial range for large deficits is required.

## 2. Displacements to second order

Set $f(v)=\log(r/p(v))$ with $f(0)=0$. We claim
$$
 f(v)=\gamma v+\kappa\gamma^2 v^2+O(v^3),
 \qquad
 f_c(v)=\log(r/p_c(v))=\gamma v+\kappa_c\gamma^2 v^2+O(v^3).
 \tag{7}
$$
For the first, use $1/F$, analytic near $(r,0)$ by (5). From
the first three rank series its expansion there is
$$
 Q-vA_1-v^2 B_2+O(v^3)
$$
in the notation of [the two-term proof](four-row-asymptotic.md).
Specifically $[v^d]F=z^{-\lfloor d/2\rfloor}F_d$ with $F_d$
as in the denominator proof. Thus $[v^2]F=A_2/Q^3$ and
$B_2=(A_2-A_1^2)/Q$. These identities hold first off the pole,
then by regularity of the reciprocal. The first correction satisfies
$A_1(r)=q\gamma$.

For the second use $1-K=Q-vW-v^2W_2+O(v^3)$, with
$W(r)=q\gamma$ and $W$ as in the growth calculation. In the
folded table replace every monomial $x^h y^d$ by
$z^{(h-d)/2}v^d$. Write $R_i$ for the $v^i$ matrix, $U=(D,E)$ and
$V=(I-(R_0)_{UU})^{-1}$. Since $(R_0)_{UJ}=0$, one obtains
$$
 W_2=(R_2)_{JJ}
  +(R_1)_{JU}V(R_1)_{UJ}
  +(R_0)_{JU}V\big((R_2)_{UJ}+(R_1)_{UU}V(R_1)_{UJ}\big).
$$
At $r$, the two second-order coefficients have values
$$
 B_2(r)=(3875+141\sqrt5)/2,\qquad W_2(r)=(1691+403\sqrt5)/2.
$$
For a denominator $Q-vA-v^2B+\cdots$ with $A(r)=q\gamma$,
substitute $p=r\exp(-\gamma v-\xi\gamma^2 v^2+\cdots)$ and use
$-rQ'(r)=q$. The quadratic coefficient gives
$$
 \xi=\frac12+\frac{r^2\gamma^2-r\gamma A'(r)+B(r)}{q\gamma^2}.
$$
These evaluations give exactly (7) and the constants of (1).
The [arithmetic check](../../experiments/verification/check_four_row_scaling.py)
uses rational numbers in the basis $1,r$.

## 3. An estimate with a vanishing saddle radius

Here is the coefficient argument including the version needed for
a boundary kernel. Suppose a family $Y$ has expansion (5) with
the same uniform analytic bounds, $f'(0)=\gamma>0$ and
$a(v)=a_h v^h+O(v^{h+1})$ for fixed $h\ge0$ and fixed $a_h>0$.
All functions have real coefficients. Integrating in $z$ on
the inner circle, then moving it to $|z|=R$, gives
$$
 [z^N]Y(z,v)=a(v)\varphi^N\exp(Nf(v))+O(R^{-N}).
 \tag{8}
$$
The remainder is analytic and uniformly bounded as indicated on
a smaller closed $v$-disc. This calculation also applies to a
Laurent series converging near the inner circle.

Let $\alpha=d/N>0$. For $\alpha$ sufficiently small there is a
unique small positive $s$ satisfying
$$
 sf'(s)=\alpha,\qquad V(s)=sf'(s)+s^2f''(s).
$$
We have $s=\alpha/\gamma+O(\alpha^2)$ and
$V(s)=\alpha+O(\alpha^2)$. As $N,d\to\infty$ with
$0<d/N\le\alpha_0$ for a fixed sufficiently small $\alpha_0$,
$$
 \boxed{\displaystyle
 [z^N v^d]Y =
 \frac{a(s)\varphi^N\exp(Nf(s))s^{-d}}{\sqrt{2\pi N V(s)}}
 \left(1+O(d^{-1/2})\right).}
 \tag{9}
$$

To prove this, integrate on $v=s e^{\mathrm i t}$,
$-\pi\le t\le\pi$. For $f(v)=\sum f_j v^j$, the bound
$1-\cos jt\le j^2(1-\cos t)$ gives
$$
 \Re(f(se^{\mathrm i t})-f(s))\le
 -(\gamma s-\sum_{j\ge2}j^2 |f_j|s^j)(1-\cos t)
 \le -c s t^2
$$
for one $c>0$. The centered exponent is
$-NV(s)t^2/2+O(Ns|t|^3)$ and $a(se^{\mathrm i t})/a(s)=1+O(|t|)$
uniformly. To bound the error after replacing the exponential
by the Gaussian, interpolate linearly between the two exponents.
Their real parts are both at most $-c' d t^2$. The integrated
error is bounded by a constant times
$\int (|t|+d|t|^3)e^{-c'dt^2}\,dt=O(1/d)$.
The Gaussian integral is of order $d^{-1/2}$ and extending its
limits costs exponentially little. The error from (8) is at most
$O(R^{-N}s^{-d})$, negligible relative to the main term since
$s\gg 1/N$, $a(s)\gg s^h$, $f(s)>0$ and $r<R$. This proves (9).

For bounded $d\ge h$, direct coefficient extraction from (8) gives
$$
 [z^Nv^d]Y
 = a_h\varphi^N\frac{(\gamma N)^{d-h}}{(d-h)!}
       (1+O_d(1/N)).
 \tag{10}
$$
For $d<h$ the residue gives zero and the error is $O_d(R^{-N})$.
In particular if two series have the same pole, with amplitudes
$a_0+O(v)$ and $b_hv^h+O(v^{h+1})$ respectively, their coefficient
ratio, second over first, satisfies
$$
 \frac{[z^Nv^d]Y_2}{[z^Nv^d]Y_1}
 \ \sim\ \frac{b_h}{a_0}\,
              \frac{d(d-1)\cdots(d-h+1)}{(\gamma N)^h}
 \qquad(h\le d=o(N)).
 \tag{11}
$$
This includes bounded $d$, by (10). For $d\to\infty$ the falling
product is asymptotic to $d^h$. Taking $h=0$ and (6) proves (3).

## 4. Comparing two poles

For small $\alpha>0$ put $I_f(\alpha)=f(s)-\alpha\log s$.
The difference of two such rates with the same linear term is
analytic at zero. In fact, if
$$
 f(v)-g(v)=\delta v^L+O(v^{L+1}),\qquad L\ge2,
$$
then
$$
 I_f(\alpha)-I_g(\alpha)
    =\delta(\alpha/\gamma)^L+O(\alpha^{L+1}).
 \tag{12}
$$
Interpolate $f_t=g+t(f-g)$ for $0\le t\le1$. Uniformly the
corresponding $s_t=\alpha/\gamma+O(\alpha^2)$ is analytic near
zero. In differentiating the rate with respect to $t$ the
$s_t$ derivative cancels by the saddle equation. The remaining
derivative is $(f-g)(s_t)$. Integrating proves the assertion.
For the linear function $\gamma v$ the rate is
$\alpha-\alpha\log(\alpha/\gamma)$.

Thus for (7) the quadratic corrections to this rate are
$\kappa\alpha^2$ and $\kappa_c\alpha^2$. In (9) the other factors
are $a(s)=1/q+O(\alpha)$ and $NV(s)=d(1+O(\alpha))$.
Stirling's formula gives (1) for growing $d$ since
$N\alpha^3=o(1)$. Bounded $d$ follows from (10). This proves (2).
For $\sqrt N\ll d\le\alpha_0 N$ with $d/\sqrt N\to\infty$,
reduce $\alpha_0$ once so that $I_f-I_{f_c}\ge
(\Delta/2)\alpha^2$. The prefactor ratio is bounded, so (9)
gives decay to zero. $\square$
