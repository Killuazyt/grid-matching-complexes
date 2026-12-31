# A joint cut criterion for every odd prime

**[PROVED, internal review]** Let $M_V$ be the matching complex of a
complete graph on $n$ points. For any fixed size and coefficient ring
let $Q(V)$ be the intersection of the kernels of all edge cuts in
reduced homology.

**Theorem.** If $p$ is an odd prime and $n$ is a quadratic nonresidue
modulo $p$, then $Q(V)=0$ over every field of characteristic $p$.
With integral coefficients $Q(V)$ has no $p$-primary torsion.
The theorem applies in every homological degree.

**Proof.** The [chain homotopy for avoiding a point](complete-cuts.md)
gives $J_iQ(V)=0$ for each $i$, where $J_i=\sum_{j\ne i}(i\,j)$.
We work in any $S_V$-module killed by these operators.

For a list $\lambda$ of positive integers put $m=|\lambda|$ and let
$\ell$ be its length. Fix a permutation on $m$ labels with these cycle
lengths, including the designated fixed points. Define $K[\lambda]$
in the integral group ring by summing its images over **all injections**
into $V$, leaving the other points fixed. Thus $K[\lambda]=0$ when
$m>n$.

On our module $K[\lambda]$ acts by a scalar $P_\lambda(n)$, an integer
polynomial. For a list of $m$ ones this is the falling factorial
$n(n-1)\cdots(n-m+1)$. If one part is $a+1\ge2$, use the recurrence

$$
 P_{a+1,\nu}=
 -\sum_{b=1}^{a-1}P_{b,a-b,\nu}
 -\sum_{c\in\nu} c\,P_{a+c,\nu\setminus c}.
$$

Here the second sum counts parts with multiplicity. Start with a
permutation of type $(a,\nu)$ on $m-1$ labels. Mark one point on
its $a$-cycle. After each injection right multiply the resulting
permutation by $J_i$ at the image $i$ of the marked point. This acts
as zero. A partner outside the injection inserts one new point on
that cycle, yielding exactly $K[a+1,\nu]$ after summation. A partner
on the same cycle splits it, once for each distance $b$. A point on
another cycle of length $c$ joins the two cycles in $c$ ways.
This proves the recurrence by induction on $m$.

The degree of $P_\lambda$ is at most $(m+\ell)/2$. When $m+\ell$
is even its coefficient at that degree vanishes if any part is even.
If $\lambda_j=2h_j+1$ for every $j$ the coefficient is

$$
 \prod_j(-1)^{h_j}\operatorname{Cat}_{h_j},\qquad
 \operatorname{Cat}_h=\frac{1}{h+1}\binom{2h}h .
$$

Indeed the second sum in the recurrence has strictly smaller degree
bound. In the first sum only splittings into two odd parts can
contribute to the top degree, giving exactly the Catalan recursion.

Put $p=2h+1$. The polynomial $P_{(p)}$ has degree $h+1$ and leading
coefficient $c=(-1)^h\operatorname{Cat}_h$ prime to $p$. To determine
it modulo $p$ evaluate it at squares. On the ordinary Specht module
of shape $(d^d)$ the last Jucys–Murphy element $J_{d^2}$ acts as
zero by the [tableau content rule](https://arxiv.org/pdf/math/0503040v3).
The last box is forced into the corner of content zero. Every $J_i$
is conjugate to this element for $n=d^2$. Thus $K[(p)]$ acts by
$P_{(p)}(d^2)$. Each $p$-cycle appears $p$ times in this ordered sum.
On the integral Specht lattice the action therefore takes values in
$p$ times that lattice, so $p\mid P_{(p)}(d^2)$ for all positive $d$.

There are $h+1$ square residues, including zero, giving

$$
             P_{(p)}(x)\equiv c(x^{h+1}-x)\pmod p .
$$

But $K[(p)]$ acts as zero in characteristic $p$. For a nonsquare $n$
its scalar is a unit, forcing our module to vanish. This applies to
$Q(V)$ over a field and to the subgroup of the integral $Q(V)$ killed
by $p$. $\square$

For $n=d^2\ge m$ these polynomials evaluate to the normalized
rectangular characters studied by
[Stanley](https://arxiv.org/abs/math/0109093v2). At $p=3$ the
argument specializes to the quadratic identity in the cut proof.
The statement gives a necessary condition for a nonzero common kernel.
It allows torsion detected by a cut.
