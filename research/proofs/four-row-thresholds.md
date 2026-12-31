# A conditional threshold law for individual primary summands

**[PROVED, conditional implication]** This concerns open four-row
strips. It does not assume or prove an example of torsion there.
Use $d=3n-2k$, $N=(n-d)/2$ and
$r,\varphi,q,\gamma$ as in [the moving pole theorem](four-row-moving-pole.md).
Let $A_{n,d}$ and $B_{n,d}$ denote the thresholds $[p^a]$ and
$[p^{a+1}]$ of the [uniform theorem](four-row-uniform.md), (13),
for a fixed prime power $p^a$. The higher threshold omits factors
of exact order $p^a$. Write $m_{n,d}$ for the number of those
factors in integral homology of size $k$. Thus
$$
 A_{n,d}-B_{n,d}=m_{n,d}+m_{n,d+2}.
 \tag{1}
$$

Assume some $m_{n,d}$ is nonzero. Write $D$ for the first such
deficit and $L=D-2\ge4$. With $M_D$ the half-length series of
[the propagation proof](four-row-torsion-propagation.md), define
$$
 \delta=\frac{r^{-\lfloor L/2\rfloor}}{q}
          \lim_{z\to r} (1-z-z^2)^2 M_D(z)>0 .
$$
For all $L\le d=o(N)$ we have the relative asymptotic
$$
 \boxed{\displaystyle
 \frac{m_{n,d+2}}{A_{n,d}}\sim
   1-\exp\left(-\frac{\delta\,(d)_L}{\gamma^L N^{L-1}}\right)},
 \qquad (d)_L=d(d-1)\cdots(d-L+1).
 \tag{2}
$$
In particular for $d/N^{1-1/L}\to\tau\in[0,\infty)$,
$$
 B_{n,d}/A_{n,d}\ \longrightarrow\
    \exp(-\delta\tau^L/\gamma^L).
$$
Above that scale the ratio tends to zero up to a sufficiently
small positive slope, depending on the chosen prime power.

Unconditionally, **uniformly in the prime**,
$$
 \beta_{n,d}(\mathbb F_p)/\beta_{n,d}(\mathbb Q)\to1
 \qquad(d=o(N^{3/4})).
 \tag{3}
$$

## Proof

Write all generating functions in $z^Nv^d$, with $Q=1-z-z^2$.
The two thresholds satisfy the common analytic estimates of
§1 of the moving pole proof, with amplitudes $a_A,a_B$ and
pole exponents $f_A,f_B$. By (1), the first nonzero coefficient
of $F_A-F_B$ in $v$ is at $L$, equal to $z^{-\lfloor L/2\rfloor}M_D(z)$.
The difference of reciprocals $1/F_B-1/F_A$ is regular near
$(r,0)$. Its coefficient at $L$ is
$Q^2 z^{-\lfloor L/2\rfloor}M_D(z)$, positive at $r$ by the
double-pole proof for $M_D$. All lower coefficients agree.
Using $-rQ'(r)=q$ and the simple zero of the reciprocal gives
$$
 f_A(v)-f_B(v)=\delta v^L+O(v^{L+1}),\qquad
 a_A(v)-a_B(v)=O(v^L).
$$
For the amplitude use $-1/(p(v)\partial_z(1/F)(p(v),v))$.
The rate comparison (12) of the moving pole proof now gives
$$
 I_{f_A}(\alpha)-I_{f_B}(\alpha)
   =\delta(\alpha/\gamma)^L+O(\alpha^{L+1}),
 \qquad \alpha=d/N .
$$
By (9) there the ratio of prefactors tends to one as $\alpha\to0$
and stays bounded up to a small positive slope. This proves the
limits for $B/A$ for growing $d$. For bounded $d$ use (10) there.
Similarly the ordinary field and rational series agree through
deficit three by the exact rank formulas. Their exponents differ
by $O(v^4)$ uniformly in the field. The same comparison gives (3),
as $N\alpha^4\to0$.

We give the details needed for a **relative** error in (2) even
when its right side tends to zero. First replace its numerator by
$A_{n,d}-B_{n,d}$. At bounded $d\ge L$ the highest power of $N$
in the difference of the two residue expansions comes from
$a_A(0)N\delta v^L\exp(N\gamma v)$. It is
$a_A(0)N\delta(\gamma N)^{d-L}/(d-L)!$, times $\varphi^N$.
All remaining terms have degree strictly lower in $N$. This gives
the desired ratio including the falling product.

For growing $d$ with $d^L/N^{L-1}\to0$, take the saddle radius $s$
of $f_A$. On the entire circle $|v|=s$,
$$
 1-\frac{a_B(v)}{a_A(v)}e^{N(f_B(v)-f_A(v))}
  =N\delta v^L+
          O(Ns^{L+1}+s^L+N^2s^{2L}).
$$
The error is $o(Ns^L)$. The Gaussian absolute bound in §3 of the
moving pole proof integrates this error with the same factor
$O(d^{-1/2})$ as in the main term. The factor $v^L$ in the main
term adds $s^L e^{\mathrm i Lt}$, with
$e^{\mathrm i Lt}=1+O_L(|t|)$ on that circle. The outer contour
error stays exponentially smaller after division by $Ns^L$.
Hence the difference divided by $A_{n,d}$ is asymptotic to
$N\delta s^L\sim\delta(d)_L/(\gamma^L N^{L-1})$. The other regimes,
where this last quantity has a positive or infinite limit, follow
from the ratio limit already proved. Subsequence extraction covers
arbitrary sequences.

Finally $m_{n,d}\le A_{n,d-2}-B_{n,d-2}$, with the bound zero
below the first occurrence. At fixed $n$, replacing $d$ by $d-2$
raises $N$ by one. We have
$A_{n,d-2}/A_{n,d}=O(d^2/N^2)$ in the stated range. This follows
from (11) of the moving pole proof by multiplying the series for
$A$ by $v^2/z$ on the annulus, which replaces the amplitude by
$a_A(v)v^2/p_A(v)$. The factor in (2) for $d-2,N+1$ is at most
that for $d,N$. Therefore $m_{n,d}$ is negligible in (1), proving
(2). $\square$
