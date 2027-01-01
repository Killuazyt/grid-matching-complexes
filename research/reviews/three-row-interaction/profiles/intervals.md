# Exact simultaneous minima for separated intervals

The common algebraic input, including the coefficient convention and elementary column bound, is proved in [foundations.md](foundations.md) and [review.md](review.md).

This strengthens the isolated-layer theorem. It allows a constant nonzero array on each of several disjoint intervals of coefficient exponents. The final interval may extend to infinity. All comparisons concern the non-affine part of the Hilbert lengths. Prescribing their affine parts as well is a different problem.

## Statement

Let $W$ be a finitely presented graded module over $\mathbb Z[u,v]$ with $b_0,b_1$ generators and $c_0,c_1$ relations in degrees zero and one, respectively, and no other degrees in the presentation. Assume its homogeneous components are finite abelian $p$-groups. Write
$$
 f_j(m)=\log_p|(W/p^jW)_m|,\qquad
 \mu_{h,j}=f_j(h-1)-2f_j(h)+f_j(h+1)\quad(h,j\ge1).
$$
Prescribe the columns $(\mu_{h,j})_{h\ge1}$ by a sequence of nonempty intervals $[a_i,z_i]$, $1\le i\le t$, in the positive integers. We require $a_{i+1}\ge z_i+2$, allow $z_t=\infty$, and put a fixed nonzero finitely supported vector $\nu_i\in\mathbb N_0^{(\mathbb N_{>0})}$ on each interval. The columns outside the intervals vanish. Define
$$
 B_i=\sum_h h\nu_i(h),\quad r_i=\sum_h\nu_i(h),\quad
 r_i^*=\begin{cases}r_i&z_i<\infty,\\0&z_i=\infty,\end{cases}
 \qquad B=\sum_i B_i,
$$
$$
 N=\max_{1\le i\le t}\left(\sum_{k\le i} B_k+\sum_{k\ge i} r_k^*\right),
 \qquad q=\max_i(B_i+r_i).
$$

**Theorem.** The minimal attainable presentation sizes under componentwise comparison are exactly
$$
 \boxed{(b_0,b_1,c_0,c_1)=(N-g,g,N-g,q),\quad 0\le g\le N-B.}
$$
The constructed module is killed by $p^{z_t+1}$ for a finite last interval, or by $p^{a_t}$ for an infinite last interval. These exponents are optimal. A module killed by $p^d$ has constant columns for $j\ge d$, and the prescribed array changes at the stated final step. A nonzero array constant from $j=1$ needs a nonzero module, hence exponent at least $p$. For the identically zero array, use the empty presentation.

The proof uses the following elementary consequences of the two-variable relation calculation. Let $X=W_0$, $X_j=X/p^jX$ and $C_j=H^0_{(u,v)}(W/p^jW)_0$. If $R_j\subseteq X_j^2$ is the relation with $ux=vy$ in degree one, then $C_j$ is the subgroup of states on zero-to-zero paths in $R_j$. Put $T_j=R_j\cap C_j^2$. Its two projections are surjective. At a level $j$ in interval $i$,
$$
 \ell C_j=B_i,\qquad \ell T_j=B_i+r_i.
$$
Indeed the discrepancy is $\ell(v^m C_j)=\sum_h\nu_i(h)(h-m)_+$, so the second axis of $T_j$ has length $B_i-\ell(vC_j)=r_i$. Outside the intervals $C_j=0$.

## Lower bounds

Use $L$ for the free abelian group of degree-one rows. After imposing the constants on the degree-zero rows, the degree-one columns generate a subgroup
$$
 Q\subset X^2\oplus L
$$
where $(x,y,z)$ represents the relation $ux-vy+z=0$. Write $Q_j$ for its image in $X_j^2\oplus L/p^jL$. Thus $R_j=\{(x,y):(x,y,0)\in Q_j\}$. A combination contributing only to degree-zero generators must kill the shifted coordinates separately at each monomial. This is why one first changes coefficients in $Q$ and then imposes the zero third coordinate.

Let $m_n(X)$ be the number of factors of exact order $p^n$ in $X$. At the start of an interval the coefficient reduction to $a_i-1$ kills $C_{a_i}$. For $a_i=1$ interpret level zero as zero. Thus $C_{a_i}\subseteq p^{a_i-1}X/p^{a_i}X$ is elementary. If the interval is finite, let $l_i=z_i-a_i+1$. The map given by multiplication by $p^{l_i}$ from level $a_i$ to $z_i+1$ also kills $C_{a_i}$, since any graded map takes irrelevant torsion into irrelevant torsion. Consequently the only possible supporting cyclic factors of $X$ have order exponents in that interval, yielding
$$
 \sum_{n=a_i}^{z_i}m_n(X)\ge B_i .
$$
For an infinite last interval just use the reduction kernel. This gives $b_0\ge d_p(X)\ge B$, and $c_0\ge b_0$ follows from finiteness of $X$. Moreover $T_{a_i}$ is elementary and embeds in $Q_{a_i}$, whose generator count is at most $c_1$. Hence $c_1\ge B_i+r_i$ for every $i$.

We prove that the number of available generators above any finite interval satisfies
$$
 b_1+\sum_{n>z_i}m_n(X)\ge \sum_{k\ge i}r_k^* . \tag{1}
$$
Set $P=X\oplus L$ and pass to the discrete valuation ring $\mathcal O=\mathbb Z[Z]_{(p)}$, with residue field $k=\mathbb F_p(Z)$. Denote scalar extensions by the same letters. Consider
$$
 \phi:Q\to P,\quad(x,y,z)\longmapsto(x-Zy,z),\qquad
 \phi_j:Q_j\to P/p^jP,
 \qquad Y=\phi(Q).
$$
Here $Q_j$ always denotes the image of $Q$ in the reduced ambient group. Put $Q_0=0$. The map $\phi_j$ is injective whenever $C_j=0$. At the last level $z_i$ of a finite interval its kernel is a $k$-space of dimension $r_i$. To check these assertions, clear denominators of a kernel vector and compare coefficients in the polynomial identity $\sum_n(x_n-Zy_n) Z^n=0$ with all third coefficients zero. Localization is injective on the original polynomial module since a polynomial nonzero modulo $p$ acts injectively on every successive $p$-layer. The coefficient pairs trace a zero path and thus belong to $T_j$. At $j=z_i$, multiplication by $p$ to the next level kills $C_j$, so $C_j$ and $T_j$ are elementary. The generic map from $T_j$ to $C_j$ is onto over $k$, by full row rank already at $Z=0$. The kernel therefore has dimension $\ell T_j-\ell C_j=r_i$. This argument uses flatness of the scalar extension for each finite layer. The ambient multiplication by $p$ at the right endpoint is followed by reduction to the original layer to see that $p C_j=0$.

Define
$$
 V_j=\operatorname{im}\big(Y\cap p^{j-1}P\longrightarrow p^{j-1}P/p^jP\big),
 \qquad h_j=\dim_k V_j.
$$
For consecutive indices, multiplication by $p$ loses at most $m_j(X)$ dimensions on $V_j$. For a finite interval $[a,z]=[a_i,z_i]$ of length $l=z-a+1$, the image of $p^l:V_a\to V_{z+1}$ therefore has dimension at least $h_a-\sum_{n=a}^z m_n(X)$. There are also $r_i$ independent directions modulo this image. To see this, lift a basis of $\ker\phi_z$ to triples $\rho_u\in Q$. Their images $\phi\rho_u$ lie in $Y\cap p^zP$. Dependence modulo $p^l V_a$ would give
$$
 \phi\left(\sum_u c_u\rho_u-p^l\rho\right)\in p^{z+1}P
 \quad\text{with }\rho\in Q,\ \phi\rho\in p^{a-1}P,
$$
for coefficients $c_u\in\mathcal O$ with at least one unit. As $\phi_{a-1}$ and $\phi_{z+1}$ are injective, we have $\rho\in p^{a-1}(X^2\oplus L)$ and the triple in parentheses lies in $p^{z+1}(X^2\oplus L)$. But $l+a-1=z$, contradicting independence of the chosen basis modulo $p^z$. Hence
$$
 h_{z+1}\ge r_i+\max\left\{0,h_a-\sum_{n=a}^z m_n(X)\right\}.
$$
Start at interval $i$ with the bound $h_{z_i+1}\ge r_i$, propagate to the end of the last finite interval, and use $h_{j}\le b_1+\sum_{n\ge j}m_n(X)$. This proves (1). Adding the lower bounds from all intervals through $i$ gives $b_0+b_1\ge N$.

## Simultaneous construction

For each interval $i$ take $B_i$ degree-zero generators of order $p^{a_i}$, grouped in strings having $\nu_i(h)$ strings of length $h$. Write a string as $x_1,\ldots,x_h$. Associate to it one pair $F=(x_1,0)$ and $h$ pairs of type $I$, namely $(x_{k+1},x_k)$ for $1\le k\le h$, with $x_{h+1}=0$. Thus $B_i$ distinct second coordinates serve as targets at interval $i$.

Distribute the pairs across $q$ columns, processing the intervals in order. In the current interval use distinct columns for all its pairs. Call a column pending if the most recent pair in it has type $F$ from a finite interval. Assign the $F$ pairs to previously nonpending columns and use pending columns first for the $I$ pairs. The numbers of pending columns after successive intervals satisfy
$$
 w_0=0,\qquad w_i=r_i^*+(w_{i-1}-B_i)_+.
$$
They are bounded by $\max r_i$ because $B_i\ge r_i$. Therefore $q\ge2\max r_i$ guarantees enough nonpending columns at each step. The total number of slots suffices by definition of $q$. Iteration gives $w_t=\max_i(\sum_{k\ge i}r_k^*-\sum_{k>i}B_k)=N-B$. In the infinite last interval a new $F$ needs no further target.

We now specify a power $p^d$ multiplying each pair in a column. Its second parameter is $n=a_i-d$. Process each column in order. For a first assignment use preceding values $d'=-1$, $n'=0$, $l'=1$. For subsequent assignments let $l'$ be the length of the preceding assigned interval. Use the rules
$$
 \begin{aligned}
 I&\quad d=d'+l',\quad n=a_i-d,\\
 F&\quad n=n'+1,\quad d=a_i-n .
 \end{aligned}
$$
Because successive assigned intervals are separated by a zero level, each new $d$ is at least $d'+l'$ and $n\ge n'+1$. Sum the resulting scaled pairs within each column. All $d$ are nonnegative and all $n$ are positive.

For each final pending column whose last pair is at finite interval $i$, append a distinct extra target with coefficient $p^{d+l_i}$. In $N-B-g$ columns use a new degree-zero generator $y$ of order $p^{z_i+1}$ in the second coordinate. In the remaining $g$ columns use a new degree-one generator $y$ in the shifted coordinate. In the latter case the single column forces $p^{z_i+1}y=0$ because its unshifted part is killed by $p^n$ and $d+l_i+n=z_i+1$. Thus no additional degree-one relations are needed. Diagonal order relations on all degree-zero generators give exactly the four desired counts.

### Verification

Every target coordinate, including a shifted coordinate, occurs in just one column. At coefficient exponent $j$ the order exponent of a scaled pair at interval $i$ equals
$$
 \min\{n,(j-d)_+\}.
$$
An $I$ pair has a target of that same order. For an $F$ pair compare its order to those of the targets in its column.

* Before $a_i$, the order exponent is at most $n-1$. Either $n=1$ and the pair vanishes, or the preceding assigned pair has type $I$, parameter $n'=n-1$ and lower valuation $d'$, so its target has at least the same order.
* After a finite $z_i$, a following assigned pair must have type $I$ with valuation $d+l_i$ and larger parameter $n$. Its target has order at least $p^n$ since $j\ge z_i+1=d+l_i+n$. If there is no following pair then the extra target supplies the same order.

Thus at any level outside the intervals each column has order equal to the order of its projection onto the second and shifted coordinates. Their disjoint supports imply that this projection is injective on $Q_j$. There is no nontrivial path from zero back to zero in $R_j$.

Suppose $a_i\le j\le z_i$ and let $U_i$ be the elementary span of the current states $p^{a_i-1}x$. In a column containing a current pair, multiplication by $p^{n-1}$ kills every earlier contribution by the strict increase of $n$. For a finite current interval it also kills every later contribution and any extra target since $n-1+d+l_i=z_i\ge j$. There are no later contributions or extra targets on a column containing a pair from an infinite last interval. Thus precisely the desired current pair on the elementary states is recovered. In particular $U_i\subseteq C_j$.

Conversely, suppose a combination of columns has zero shifted coordinate and second coordinate in $U_i$. This holds separately in each column by disjointness of targets. A column without a current pair makes zero contribution by the preceding order comparison. For a current $I$ pair, the target must lie in its elementary subgroup, so its coefficient is divisible by $p^{n-1}$. For a current $F$ pair all targets of the column vanish. The previous $I$ target has order $p^{n-1}$, unless $n=1$, when divisibility is automatic. Thus the entire pair lies in the desired current relation. In particular its first coordinate belongs to $U_i$. Every path ending at zero stays there by backward induction, and the restriction is precisely the prescribed list of strings. This proves that all displayed tuples occur. To verify that no other tuple is minimal, take any feasible $(b_0,b_1,c_0,c_1)$. Choosing $g=\max(0,N-b_0)$ gives $g\le N-B$ and $g\le b_1$. The corresponding displayed tuple is componentwise no larger because $c_0\ge b_0$ and $c_1\ge q$. The displayed tuples are mutually incomparable. This proves the theorem.

**Onsets alone.** If the only prescribed datum on each interval is a constant positive least affine starting index $s_i$ and all other levels have index zero, the minimum formulas follow by taking $B_i=s_i$ and $r_i=1$. Both quantities are lower bounds for every competing nonzero column, including if that column changes shape within the interval. In detail use $B_i\ge s_i$ at the first level for the state and relation bounds, and $r_i\ge1$ at the last level of each finite interval for (1). Thus the least total number of generators is $\sum_i s_i+1$ when the last interval is finite, and $\sum_i s_i$ when it is infinite. The least number of degree-one relations is $1+\max_i s_i$. All these minima are simultaneous.

**Scope.** The proof determines all four sizes when successive distinct nonzero columns have an intervening zero level. Adjacent changes can reuse states. The general onset problem for degree-one columns is treated in [arbitrary.md](arbitrary.md). The interval endpoints are used in both the lower bound and the construction.
