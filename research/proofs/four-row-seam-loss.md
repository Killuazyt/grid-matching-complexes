# How many open-strip classes survive closing the seam?

**[PROVED, computer-assisted]** In four rows put $d=3n-2k$, $N=(n-d)/2$,
$\gamma=20+11\sqrt5$ and $\lambda=(33+29\sqrt5)/2$.
Write $\beta=\beta_{n,d}$ for the rank of reduced homology in
degree $k-1$ of the open strip, over any field. Let $K$ be the
dimension of the kernel of the map in that degree induced by
adding the indicated edges.

**Theorem.** Uniformly over fields, as $N\to\infty$ and $d=o(N)$
the following hold.

* For the worst choice of edges incident to the last column, with
  extra vertices allowed, and $d\ge1$,
  $$
    K/\beta\sim\lambda\,d/(\gamma N).
    \tag{1}
  $$
  The maximum is attained by a separate new leaf on each last-column
  vertex. Using both end columns as the allowed attachment set
  doubles the constant.
* For the four edges closing the strip into a cylinder, or the four
  edges closing it with row reversal, and $d\ge2$,
  $$
    \boxed{\displaystyle K/\beta\sim
          (12-\sqrt5)\frac{d(d-1)}{(\gamma N)^2}.}
    \tag{2}
  $$
  At $d=1$ this loss is eventually zero.
* The intersection of the kernels of the two separate end leaf tests
  has relative dimension asymptotic to
  $\lambda^2 d(d-1)/(\gamma N)^2$ for $d\ge2$. At $d=0$ all losses
  here are zero **for even $n\ge8$**. The simultaneous leaf
  test at both ends has exceptions at $n=2,4,6$, with losses
  $1,2,2$. The single-end, intersection and seam losses at zero
  deficit always vanish in their respective domains.

Thus the map for a closing seam loses much less than the map for
disjoint leaves. Formula (2) is about the map, and permits the
target to have many additional classes. In fact its dimension is
asymptotic to $2(1+r^2)\beta$ by [the moving pole theorem](four-row-moving-pole.md),
where $r=(\sqrt5-1)/2$.

## The short even exceptions

At $d=0$ a single-end kernel vanishes by the
[boundary calculation](four-row-boundary.md). The same follows
for the intersection of those two kernels and the seam kernel.
This alone does not show that simultaneous leaves on both ends
give zero kernel. The quotient requiring all eight end vertices
to be covered is a further quotient of either single-end test.

For the latter quotient in lengths two, four and six the function
`simultaneous_leaves` in the [verifier](../../experiments/verification/check_four_row_first_loss.py)
computes the three stated losses. It retains both four-bit labels,
marking only 255 as full, and applies the three reductions for
the exact sequence in the boundary calculation. They all use
integral unit pivots, so the same ranks work over every field.
Run `python3 -B experiments/verification/check_four_row_first_loss.py`.

At length eight the five top copies of $J\boxtimes J$ in the
[uniform proof](four-row-uniform.md) already have both labels full.
For $n=2m\ge10$ use the simultaneous splitting at ten in §3 of
that proof, with eight copies of $(J\boxtimes J)[15]$ and five
of $(J\boxtimes C)[13]$. Extend to the right by $2(m-5)$ columns.
The resulting contribution in size $3m$ has dimension
$$
 8F_{m-4}+5F_{m-5}=F_{m+1}.
$$
Indeed $T^2J=J[3]\oplus C[1]$ gives the second contribution by
subtracting the $J$ term from the top in a strip two columns
longer. These summands exhaust the open top group. Their left
label is full throughout, so on these summands the simultaneous
leaf projection is just the right-end projection. This is
injective by the even boundary result.

## 1. A calculation with two independent boundaries

Use the end models, weights and matrix $\Gamma$ of the
[denominator proof](four-row-denominator.md). In particular
$J$ blocks any outside edge and $S=\Gamma^{-1}$. For a complex
with two exposed labels, consider these five integer statistics
in each homology size.

1. Dimension of the full group.
2. Kernel dimension of the quotient requiring specified rows at
   the right end to be covered.
3. Kernel dimension for the quotient requiring specified rows at
   both ends to be covered.
4. Dimension of the intersection of the two separate kernels.
5. Kernel dimension of the quotient requiring each of the four
   proposed seam edges to have at least one endpoint covered.

All quotients here act on chains first, then on homology. Each
deletes a downward-closed subcomplex. The fourth statistic uses
the two homology maps separately. The [leaf argument](four-row-boundary.md)
interprets the second and third as maximal losses. By the
[union calculation](../lemmas/union-seam.md) the fifth is precisely
the kernel dimension under the corresponding closing inclusion,
since the comparison with the quotient restricts on the old
complex to the indicated projection.

Each statistic is additive on labelled direct sums, invariant
under labelled homotopy equivalence, bounded by the full dimension
and multiplicative by convolution upon tensoring with an unlabelled
complex. The last assertion follows from the field Künneth formula
and its naturality. This includes the intersection, since after
taking a graded basis on the extra homology the two maps are direct
sums of shifted copies of the old maps.

Fix one statistic. Sum it over sizes $k$ of the ordinary length-$n$
block with both outer ends labelled, using weight $u^{2(3n-2k)}$,
and denote the result by $Y_n(u)$. Use $n\ge3$ throughout the
asymptotic problem. To compute it introduce **two separated strips**.
For ends $A,B$ and lengths $i,j\ge0$ let
$$
 D_{AB}(x,y,u)=\sum_{i,j,k}
  b_k\big((T^i A)\boxtimes(T^j B)\big)
  x^i y^j u^{2(p(A)+p(B)+3(i+j)-2k)}.
 \tag{3}
$$
Here $b_k$ is the selected statistic. Assign the exposed end of the
first factor to the right of the open strip and the second to the
left. In particular at length zero a factor is just its given end
with that label. Orientations of the columns in the second factor
are immaterial by reflection of the longitudinal coordinate. The
exponents of $u$ are nonnegative by the bounds for
$G_i(A,J)$ and $G_j(B,J)$, whose unlabelled chains are those of
the two factors. In this section $y$ is a second length variable.

We prove two identities, the second up to an analytic remainder.
Put
$$
 E(x,y,u)=S(x,u)D(x,y,u)S(y,u).
$$
For each $a$, $[u^a]E$ is a Laurent polynomial in $x,y$, with
absolute exponents $\le C(a+1)$ and coefficient norm at most
$C_1^{a+1}$ for uniform constants. Moreover
$$
 \sum_{n\ge3}Y_n(u)x^n
 =\operatorname{tr}\big(E(x,x,u)\Gamma(x,u)\big)+R(x,u),
 \tag{4}
$$
where $[u^a]R$ satisfies the same kind of bounds. Thus $E,R$
converge normally on any fixed compact annulus in the length
variables for sufficiently small $|u|$.

### The double phase calculation

Apply the phase lift of §2 of the denominator proof separately to
$i$ and $j$. The first factor is read from its end $A$ toward the
outer right label. The second is read from its outer left label
toward $B$. Fix an arbitrary final phase of the first interval
and an arbitrary initial phase of the second. Keep the initial
phase of the first as part of the row index, and the final phase
of the second as part of the column index. Thus the lifted matrix
$\mathcal D$ retains exactly the length residues prescribed by
the four phases. Multiplication on its left by a lifted ordinary
series in $x$, or on its right by one in $y$, uses the unique
intermediate phase in that variable.

Replace all complete designated blocks in the two intervals by
their complements. Write $\mathcal B$ for the resulting matrix
and $G_x=\mathcal L(\Gamma(x,u))$, $K_x=K_0(x)$, with analogous
notation in $y$. Inclusion-exclusion gives
$$
 \mathcal B=(I+G_x K_x)^{-1}\mathcal D(I+K_yG_y)^{-1}.
$$
Selected exterior products cut off ordinary pairings toward $A,B$.
Only the two pieces still carrying the outside labels need the
statistic. These are exactly the entry of $\mathcal D$ in the
middle. All other pieces give ordinary homology dimensions by the
tensor property. Equation (6) of the denominator proof accounts
for the shifts, including when a selected block reaches the outside.
Consequently the corresponding lift of $E$ is
$$
 \mathcal L(S_x)\mathcal D\mathcal L(S_y)
   =\Lambda_x^{-1}\mathcal B\Lambda_y^{-1},
 \qquad \Lambda_x^{-1}=G_x^{-1}+K_x .
 \tag{5}
$$
Here $S_x=S(x,u)$ and similarly for $S_y$. The two intervals have
independent exterior labels even when their lengths are zero.

The coefficient of degree $a$ in $\mathcal B$ is supported on
$i+j\le C(a+1)$. Indeed each complemented factor is a direct
summand of the corresponding original factor with nonnegative
exponents. For either factor, complete complementary periods give
the linear drop of [the uniform theorem](four-row-uniform.md);
there are bounded initial and final pieces. All counts are bounded
by the ordinary chain dimensions, exponential in $i+j$. For the
two inverses of $\Lambda$, the linear support bound was proved in
[the trace proof](four-row-trace.md), (3). Their coefficients have
at most exponential norm as well, by analyticity on $|x|=1$ for
small $u$ as in §1 of the moving pole proof. Equivalently use the
finite geometric expansion about the Laurent inverse at zero.
Multiplying in (5) and summing over phases proves the bounds for
$E$. For instance one can fix the two inner phases at $A,B$ and
sum over both outside phases to reconstruct each entry.

### Reassembling the two ends

Work through degree $a$ in $u$. Choose $b=O(a+1)$ larger than
every absolute exponent of $E$ through this degree. Put an interval
of length $m_0=n-2b$ between two outside pieces of length $b$.
Apply the designated-block argument of (5) of the trace proof
in this central interval. For $n>C'(a+1)$ the all-complement
term has zero ordinary homology in the range, and hence zero
statistic. The same holds for all ordinary end pairings with up to
$4b$ outside columns by the linear drop and the filtration there.
With $V_{l,r'}$ the identical middle factors as in that proof,
additivity and the tensor property give
$$
 Y_n=\sum_{l,r'}\operatorname{tr}
     \big(V_{l,r'}[x^{b+r'}y^{b+l}]D\big).
$$
Insert $D=\Gamma(x,u)E(x,y,u)\Gamma(y,u)$, and let
$E_{t,s}=[x^t y^s]E$. Moving the trace cyclically leaves
$$
 \sum_{t,s}\operatorname{tr}
 \left(E_{t,s}\sum_{l,r'}
      \Gamma_{b-s+l}V_{l,r'}\Gamma_{r'+b-t}\right)
 =\sum_{t,s}\operatorname{tr}(E_{t,s}\Gamma_{n-t-s}).
$$
Indeed $b-s,b-t$ are nonnegative with sum at most $4b$, so the
ordinary identity in (5) of the trace proof applies to the inner
sum. This proves (4) through degree $a$ at all these $n$.
The remaining coefficients have at most linear length support,
also for negative powers, by the bound on $E$. They are bounded
exponentially by the same chain dimension estimates. This completes
the proof of (4).

## 2. Extracting a scalar residue from separated strips

In the annulus of the moving pole proof the matrix $\Gamma$ has
only two simple poles in $x$ for small $u$. Let $\rho(u)$ be the
one near $\sqrt r$. Normalize its residue by
$$
 M(u)=\lim_{x\to\rho(u)}\Gamma(x,u)/\Gamma_{JJ}(x,u).
$$
This is symmetric of rank one with $M_{JJ}=1$, since the determinant
of $S$ has a simple zero and its $JJ$ cofactor is nonzero. With
$e$ the $J$ coordinate, $M=Mee^{\mathsf t}M$. Therefore
$$
\begin{aligned}
 \lim_{x\to\rho}\frac{\sum_{n\ge3}Y_n x^n}{\Gamma_{JJ}(x,u)}
 &=\operatorname{tr}\big(E(\rho,\rho,u) M\big)\\
 &=\lim_{x,y\to\rho}
  \frac{D_{JJ}(x,y,u)}{\Gamma_{JJ}(x,u)\Gamma_{JJ}(y,u)} .
\end{aligned}
\tag{6}
$$
For the second equality substitute $D=\Gamma E\Gamma$.
The right side is analytic at the two evaluation points after
division, uniformly on a neighbourhood of $u=0$. In particular
if $D_{JJ}$ vanishes below degree $2h$ in $u$, the first possible
coefficient in (6) is obtained by multiplying $[u^{2h}]D_{JJ}$ by
$Q(x^2)Q(y^2)$ and then setting $x=y=\sqrt r$.

As in the moving pole proof, the left series in (4) descends to
$z=x^2$, $v=xu^2$. Its coefficients are bounded by those of the
open strip, giving the initial germ near the inner circle, and
(4) continues it. The ratio (6) is now the ratio of the amplitudes
in (5) of that proof at $v=\rho(u)u^2$, since $z=p(v)$ along the
same zero. Thus a first term $C u^{2h}$ in (6) gives a first term
$Cr^{-h/2} v^h$ in the amplitude ratio. All real bounds in
[the coefficient estimate](four-row-moving-pole.md) are uniform.
It remains to find the leading terms in a problem about **disjoint**
ordinary strips.

## 3. One-sided and two-sided leaf tests

Let $B$ be the series in (2) of [the exact boundary proof](four-row-boundary.md).
Then $\lim_{z\to r}Q(z)B(z)=\lambda$. Let $L(x,u)$ be the loss
series for one end, over all lengths including length zero with
zero loss. The leaf test has no loss in deficit zero and
$[u^2]L=xB(x^2)$. For its version in (3) we have
$$
 D_{JJ}(x,y,u)=L(x,u)\Gamma_{JJ}(y,u).
$$
Hence the coefficient at $u^2$ in (6) is $\sqrt r\,\lambda$.
Equation (11) of the moving pole proof gives (1).

For the intersection of the two separate kernels, on a tensor
product these are kernels on the separate factors tensored with
the other whole group. Their intersection is the tensor product
of the kernels, so $D_{JJ}=L(x,u)L(y,u)$. Similarly for the
simultaneous projection the loss on a product is
$$
 L(x,u)\Gamma_{JJ}(y,u)+\Gamma_{JJ}(x,u)L(y,u)-L(x,u)L(y,u).
$$
These give the two assertions of the theorem for leaves at both
ends. In fact at $n>C(d+1)$ the simultaneous kernel on the
ordinary strip is the **sum** of the two single kernels. The sum
is always contained in the simultaneous kernel. The difference
in dimensions is an additive statistic bounded by the full rank,
vanishing on all exterior products. The all-complement argument
in (4) therefore gives zero directly, without pole extraction.

## 4. Closing the seam

On separated strips the seam kernel lies in the intersection of
the two single-end kernels, since projecting to either fully
covered end factors through the seam quotient. Thus the first
possible term of $D_{JJ}$ is $u^4$, and both strips then have
deficit one. Twist and straight give identical $D_{JJ}$ since
one of the two strips can be reflected. By (6) their amplitude
ratios agree as analytic functions, even beyond the first term.
At deficits zero and one the residue vanishes. At zero the loss
itself is zero since the single-end kernel vanishes. At one the
exponential bound follows from (10) and the sentence after it
in the moving pole proof.

For the coefficient at $u^4$ we need a little more than the
one-dimensional count. Use the signed integral basis of
[the pair calculation](four-row-pairs.md). For each odd length
$2m+1$ decompose the labelled complex $T^{2m+1}J$ so as to list
the summands with **nonzero top kernel** for the full-label
projection. Keep the state number and the unshifted size within
this state, suppressing the translation. Denote the vector of
multiplicities by $X_m$. Summands with zero top kernel cannot
contribute to the seam kernel on a product in these two top
sizes.

For $m=0,\ldots,4$ take the full certified paths and retain
the indicated summands. Let $A$ and $B'$ be the corresponding
vectors from $T^3 D_\pm$ in size five and $T^5 D_\pm$ in size
eight, each summed over both signs. For $m\ge5$ choose the
decompositions from the lower bound of the boundary proof. That
lower bound is exact. It follows that the two pure $J$ branches
and the selected disc starts followed by four-column loops account
for **every** summand with a nonzero kernel in the required size.
Indeed they are simultaneous labelled direct summands and the
kernel of their complement has dimension zero. We may therefore
take
$$
 X_m-X_{m-1}-X_{m-2}=
 \begin{cases}
  5A+4B'&m\text{ odd},\\
  4A+5B'&m\text{ even}.
 \end{cases}
 \tag{7}
$$
This prescription retains all the labelled data needed for the
kernel on products, without requiring a unique decomposition.

Write $X(z)=\sum_m X_m z^m$ and $w=(QX)(r)$. From (7),
$$
 w=(r^5+r^6)X_4+r^5X_3+
     \frac{r^5(5A+4B')+r^6(4A+5B')}{1-r^2}.
 \tag{8}
$$
For terminal states $i,j$ define $M_{ij}'$ to be the kernel
dimension for the full-union projection on their tensor product
in the sum of the two recorded sizes. Each of the 26 distinct
terminal indices occurs in just one unshifted size. The check
also verifies that neither factor has any homology above that
size. Thus the field Künneth formula uses just those top groups.
By direct sums,
$$
 [u^4]D_{JJ}(x,y,u)=xy\, X(x^2)^{\mathsf t}M'X(y^2).
$$
The nonzero entries on and above the diagonal are as follows.

| $(i,j)$ | $M'_{ij}$ |
|---|---:|
| $(1,3),(3,3)$ | 2 |
| $(1,1),(1,4),(1,5),(3,4),(3,5)$ | 1 |
| $(4,4),(5,5),(6,6),(7,7)$ | 1 |

For these indices (8) gives $w_1=1$ and $w_3=\cdots=w_7=r$.
Consequently the coefficient in the amplitude ratio at $v^2$ is
$$
 w^{\mathsf t}M'w=1+8r+10r^2=12-\sqrt5 .
$$
The extra $xy$ in the separated series evaluates to $r$ and is
cancelled by $r^{-1}$ in the change of variables in §2.
Equation (11) of the moving pole proof now proves (2). $\square$

### Exact vanishing at deficit one

Use a fixed outer buffer of at least five columns on both sides
in the central-interval expansion of §1. For sufficiently large
$n$ the all-complement term vanishes. Each nonempty selection
separates the two outer labels. Both exposed factors $T^h A$
must contribute a nonzero single-end kernel. At $u$-degree zero
this is impossible. For $J$ use the even top result, for $C$
the labelled difference $T^2J\simeq J[3]\oplus C[1]$. For either
$E$ the zero layer against $J$ vanishes, and for $D$ the degree is
odd. Thus at total $u$-degree two both factors must have degree
one, which is possible only for $D_\pm$, in size $(3h+1)/2$.

All disc kernels in this size for odd $h\ge5$ are accounted for
by the loops and base cases used in (7). Otherwise using such a
disc at a four- or six-column start in a sufficiently long odd
strip would strictly improve the already exact lower bound in
§2 of the boundary proof. The listed states for the two base
cases are $19,62,63$ and $24,110$ for one sign and $21,64,65$
and $25,112$ for the other. Every one of these rows in $M'$ is
zero. Reflection merely exchanges the two disc signs. Therefore
each selected term has zero seam loss, as claimed.

## 5. Individual rows and arbitrary attached graphs

For a nonempty row mask $U$ at the last column, the maximum loss
obeys (1) with $\lambda$ replaced by the following $\lambda_U$.
Use bits $1,2,4,8$ in row order.

| $U$ up to reflection | $\lambda_U$ |
|---|---:|
| $1$ | $\sqrt5$ |
| $2$ | $r$ |
| $3$ | $4+2\sqrt5$ |
| $5$ | $9+2\sqrt5$ |
| $6$ | $5$ |
| $7$ | $(27+5\sqrt5)/2$ |
| $9$ | $7+3\sqrt5$ |
| $11$ | $16+6\sqrt5$ |
| $15$ | $\lambda$ |

Indeed there is
a quotient map from chains covering $U$ to chains covering all
rows whose composite with the original projection is the all-row
projection. Hence the kernel for $U$ is contained in the full test
kernel. Use the same terminal vectors, replacing the loss in each
state by its loss when requiring just $U$. The sum of those losses
weighted by (8) gives the table. For a single edge closing row $i$
to row $j$, the analogue of (2) has constant
$\lambda_{\{i\}}\lambda_{\{j\}}$. On a separated product the kernel
is exactly the tensor product of the two single-row kernels, by the
exact sequence of the subcomplex missing both endpoints and field
Künneth. The same argument (3)–(6) applies to this quotient.

Finally let a disjoint graph $H$ vary with $n$, and allow arbitrary
joining edges from the last column into $H$. In the notation of
[the inclusion estimate](four-row-attachments.md), take
$j=o(n)$ degrees below the top of the disjoint union. For
$d=2j+(n\bmod 2)\ge1$, the sum of all joining kernels has dimension
at most
$$
 (1+o(1))\,\frac{\lambda d}{\gamma N}
 \dim H_{\lfloor3n/2\rfloor+t-j}(C(G_\varnothing)).
$$
Indeed apply (1) to each strip degree in the convolution of
(1) of the boundary proof, using the largest $d/N$ in the range.
Uniformity follows by taking a subsequence of maximizing indices.
The whole kernel sum lies in the common leaf kernel. The bound is
sharp by choosing $H$ edgeless with four vertices. At $d=0$
the kernel is zero. If $H$ has no reduced homology the assertion
is vacuous in every degree.

## Reproduction

The [verifier](../../experiments/verification/check_four_row_seam.py)
checks the 26 types, all 16 masks, and all 351 unordered pairs.
It uses the three integral reductions of the boundary proof, on
the tensor product with union labels in the pair case. Each
reduces by units to a zero differential, so the matrix and all
weights are independent of the original field.

~~~sh
python3 experiments/verification/check_four_row_boundary.py
python3 experiments/verification/check_four_row_scaling.py
python3 experiments/verification/check_four_row_seam.py
~~~
