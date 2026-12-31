# Losses for every partial permutation seam

**[PROVED, computer-assisted]** Use
$d=3n-2k$, $N=(n-d)/2$, $\gamma=20+11\sqrt5$ and
$r=(\sqrt5-1)/2$. A seam $S$ is a nonempty matching between
the two end columns of the open four-row grid. Write $(i,j)\in S$
when row $i$ on the right is joined to row $j$ on the left.
In size $k$ over any field write $\beta$ for the open homology
dimension and $K(S)$ for the kernel of the inclusion into the
graph with these edges. Define
$$
 U(S)=\sum_{e\in S}K(\{e\})\ \subseteq\ K(S).
$$
Rows 1 and 4 are outer and rows 2 and 3 are inner. Let $g(S)$
be the number of outer-to-outer edges. Let $\delta(S)=1$ for
the two full permutations $2413,3142$ in one-line notation,
and zero otherwise. Set
$$
 \lambda_1=\lambda_4=\sqrt5,\qquad
 \lambda_2=\lambda_3=r,\qquad
 c(S)=\sum_{(i,j)\in S}\lambda_i\lambda_j-\mathbf1_{g(S)=2}.
$$

**Theorem.** Uniformly over fields as $N\to\infty$ and
$2\le d=o(N)$,
$$
 \begin{aligned}
 \frac{\dim U(S)}{\beta}
   &\sim c(S)\frac{d(d-1)}{(\gamma N)^2},\\
 \frac{\dim K(S)}{\beta}
   &\sim \big(c(S)+2r\delta(S)\big)\frac{d(d-1)}{(\gamma N)^2}.
 \end{aligned}
 \tag{1}
$$
Thus only two permutations produce a further leading contribution
beyond the span of the separate one-edge kernels. In fact for
$|S|\ge2$ the first line holds with $U(S)$ replaced by
$V(S)=\sum_{A\subsetneq S}K(A)$. Thus for the two exceptional
permutations, horizontal closure using all four edges kills a further
$\sim 2r\beta d(d-1)/(\gamma N)^2$ independent classes modulo
everything killed by proper submatchings. For full
permutations the four possible constants in the second line are

| Condition | Constant |
|---|---:|
| $g=2$ | $12-\sqrt5$ |
| $g=1$ | $(23-3\sqrt5)/2$ |
| $g=0$, $\delta=0$ | $10-2\sqrt5$ |
| $g=0$, $\delta=1$ | $9-\sqrt5$ |

We prove an exact identity for the two separated strips used to
obtain these asymptotics.

## 1. The matching between two disjoint strips

Take two disjoint ordinary strips with $2m+1$ and $2l+1$ columns,
$m,l\ge0$, and mark one end on each. In this section $K(S)$ and
$U(S)$ refer to adding the edges between the marked ends, in the
sum of the two top sizes. For $F_0=0,F_1=1$ the Fibonacci numbers,
put
$$
 f_i(m)=
 \begin{cases}
 F_{m+1}+2F_m & i=1,4,\\
 F_m & i=2,3 .
 \end{cases}
$$
Then, in all lengths,
$$
 \begin{aligned}
 \dim U(S)&=\sum_{(i,j)\in S} f_i(m)f_j(l)
               -\mathbf1_{g(S)=2} F_{m+1} F_{l+1},\\
 \dim K(S)-\dim U(S)&=
     \delta(S)(F_m F_{l+1}+F_{m+1}F_l).
 \end{aligned}
 \tag{2}
$$
If either length is even both kernels vanish in the sum of the
top sizes. Indeed the seam projection factors the projection
requiring every vertex at either one marked end to be covered.
Use the [even boundary result](four-row-boundary.md).

For odd lengths use the 26 terminal types and the decompositions
$X_m$ of [the seam calculation, §4](four-row-seam-loss.md).
A terminal type is given by its state number $i$ and its unshifted
top size $a_i$. A summand where the relevant full-end kernel
vanishes makes zero contribution by factorization. On the
remaining summands use the following table. The middle column
$A_i$ lists the rows for which requiring coverage of that
single row has nonzero kernel. Each such kernel has dimension one.

| $i$ | $A_i$ | Multiplicity in $X_m$ |
|---:|---|---:|
| 1 | $1,4$ | $F_{m+1}$ |
| 3 | $1,4$ | $F_m$ |
| 4 | $4$ | $F_m$ |
| 5 | $1$ | $F_m$ |
| 6 | $2$ | $F_m$ |
| 7 | $3$ | $F_m$ |
| Other types | empty | not needed |

The short checks give the multiplicities through $m=4$ and the
single-row kernels. None of the six states occurs in either disc
vector in (7) of the seam calculation. Hence the six indicated
multiplicities continue by the Fibonacci recurrence.

In state 1 the two outer rows give the same line since the
entire top group has rank one. In state 3 they give independent
lines over every field. In the certificate's zero-based numbering,
write $e_i$ for its basis cells. The cycles
$$
 e_{10}+e_{19}-e_{22},\qquad e_5+e_{15}-e_{18}
$$
avoid rows 1 and 4 respectively. The coordinate cocycles at cells
10 and 5 pair with them by the identity matrix. For one edge on a
separated product its kernel is the tensor product of the two
single-row kernels. This follows by Künneth on the inclusion of
the subcomplex avoiding both endpoints. Consequently all nonzero
one-edge lines in a terminal pair are independent, except that
two outer-to-outer edges give one common line for the pair $(1,1)$.
This gives the first line of (2).

## 2. Finite check of the extra term

On separated strips one may reflect either strip in its row
coordinate and exchange the two strips. These operations preserve
the proposed formulas, interchanging $m,l$ when necessary. It
therefore suffices to compute the second line of (2) for one
representative in each orbit. In each representative and for
every ordered pair of terminal states $i,j$, the
[verifier](../../experiments/verification/check_four_row_partial_seams.py)
finds the following kernel dimension in size $a_i+a_j$,
$$
 \#\{(a,b)\in S:a\in A_i,\ b\in A_j\}
 -\mathbf1_{i=j=1,\ g(S)=2}
 +\mathbf1_{\{i,j\}=\{1,3\}}\,\delta(S).
 \tag{3}
$$
Multiplication by the multiplicities in the table and summation
give the second line of (2). In particular for $m+l>0$ the two
exceptional full seams have strictly larger kernel than the span
of the kernels from **all proper subsets**, since every proper
subset has zero extra term in (2).

Here are the details behind (3). In the tensor product $C$ of
the two terminal states let $P$ be the subcomplex of terms
missing both endpoints of some proposed edge. Write $Q=C/P$.
The seam is a matching, so the [union quotient](../lemmas/union-seam.md)
computes the desired map as the projection to $Q$.
Set $k=a_i+a_j$. Both factors have zero homology above their
recorded top sizes, by the finite check. Thus $H_{k+1}(C)=0$
and the kernel dimension equals
$$
 \dim H_k(P)-\dim H_{k+1}(Q).
$$
For each group it suffices to use the indicated size and its
two neighbours, cutting off the larger sizes and quotienting
out the smaller ones. The verifier builds the direct sum of
these two three-size windows, with the boundaries of $P$ and
$Q$ separately. It checks the differential, and integral unit
pivots reduce the result to a zero differential in every case.
The orbit counts for one through four edges are $3,13,16,7$.
There are $39\cdot26^2=26{,}364$ ordered tests.

## 3. Passing to the open strip

Apply §§1–2 of [the seam calculation](four-row-seam-loss.md)
separately to $\dim K(S)$, $\dim U(S)$ and, when $|S|\ge2$,
$\dim V(S)$. Partial unions delete
downward-closed subcomplexes exactly as full unions do. These
statistics are additive under labelled direct sums, invariant
under labelled homotopy equivalences and multiplicative by
convolution upon tensoring with an unlabelled complex. For $U,V$
the last fact follows by taking a graded basis of the extra
homology, giving the same decomposition for every submatching map.
All three statistics are bounded by the full homology dimension.

On the separated strips the first possible contribution in
$D_{JJ}$ is $u^4$, and then both lengths are odd with their top
groups. Formula (2) gives this coefficient exactly, since the
proper-submatching span equals $U(S)$ on those products. For
$Q(z)=1-z-z^2$ the series of $F_{m+1}$ and $F_m$ are $1/Q$ and
$z/Q$. Thus multiplying the separated generating functions by
$Q(x^2)Q(y^2)$ and taking $x=y=\sqrt r$ replaces $F_{m+1}$ by
one and $F_m$ by $r$, apart from the common factor $xy=r$.
Since $1+2r=\sqrt5$, this gives the claimed constants after
the $r^{-1}$ change of variables in §2 of that proof.
The [moving-pole estimate, (11)](four-row-moving-pole.md)
proves (1). $\square$

## Reproduction

Run after the ordinary boundary and seam checks. The verifier uses
Python 3.9+ and only standard-library and project modules.

~~~sh
python3 -B experiments/verification/check_four_row_partial_seams.py
~~~

Measured wall times were 8.81 seconds with Python 3.12.14 and
15.14 seconds with Python 3.9.6. Peak resident sizes were
28,508,160 and 24,428,544 bytes, respectively.
