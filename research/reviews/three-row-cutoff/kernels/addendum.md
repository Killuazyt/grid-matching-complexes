# Sharper stopping bounds from two affine charts

This addendum supersedes the quantitative bounds in `stopping-bound.md`. The two-chart argument below works over the integers. It uses the explicit linear presentation in the draft and elementary polynomial algebra. It also constructs an integer annihilating the torsion without a search over exponents.

## Result

For a fixed pair of attachments with $M$ larger exterior matchings, let $e_p$ denote the exponent of $p$ in the least simultaneous annihilator of Theorem 9.4. Then
$$
 e_p=O\!\left(M^2\log(2M)/\log p\right).
$$
The total number of successive exponent tests over all candidate primes, counting the last negative test at each prime, is $O(M^3\log(2M))$. These estimates concern the number of tests, with no polynomial running-time assertion.

## A lemma on linear presentations

Take at most $N$ generators of degrees $\alpha_i\in\{0,1\}$ and at most $N$ relations of degrees $\beta_j\in\{0,1\}$ over $\mathbb Z[u,v]$, where $N\ge1$. The homogeneous presentation matrix $A(u,v)$ has entries with monomial coefficients $0,\pm1$. A nonzero entry in position $ij$ has degree $\beta_j-\alpha_i$. Define
$$
 H_N=(2N)^N,\qquad T_N=(2N+1)!\,H_N^{\,2N+1}.
$$
In each degree every torsion element of the cokernel has order at most
$$
 \max\{T_N^3,(2N^2)!\}.
$$
A single positive integer of size at most $T_N^3((2N^2)!)^{2N}$ annihilates all torsion of this cokernel. Neither numerical upper bound is itself asserted to be an annihilator.

### Integral solutions after dehomogenizing

Here is the only polynomial calculation needed. Write $A_0(z)=A(z,1)$, and assume its rank $\rho$ over $\mathbb Q(z)$ is positive. Rank zero is immediate. Let $g$ be the primitive integer gcd of the nonzero $\rho$-rowed minors $\Delta_j$, computed over $\mathbb Q[z]$. Then
$$
 \sum_j c_j(z)\Delta_j(z)=D_0g(z),\qquad
 c_j\in\mathbb Z[z],\quad \deg c_j\le N,\quad 1\le D_0\le T_N.
$$
Indeed $g$ lies in the rational span of $z^k\Delta_j$ for $0\le k\le N$. To obtain this from Bézout, choose a minor of largest degree $d>0$, reduce all other multipliers modulo that minor and absorb the multiples into its multiplier, whose resulting degree is at most $d-1$. Constant minors only require constants when $d=0$.

In the matrix of coefficient columns of these shifted minors, take a basis of the rows of degree greater than $\deg g$, and append the row of degree $\deg g$. This last row is independent of the others by the representation of $g$. Select an invertible square submatrix on these rows. Its size is at most $2N+1$ and its entries have absolute value at most $H_N$ by the determinant expansion of each minor. Its adjugate applied to the last coordinate vector produces an integer combination vanishing on the higher rows, with coefficient of degree $\deg g$ equal to the nonzero determinant. It is a rational multiple of $g$, hence an integer multiple by primitivity. A sign choice makes it positive and its size is bounded by the absolute determinant, at most $T_N$.

For $\Delta_j=\det (A_0)_{I,J}$, embed the adjugate on inputs $I$ and outputs $J$, with zero elsewhere, to get a matrix $P_j$ of the reverse size. Then $A_0P_jA_0=\Delta_j A_0$ by the basis of columns indexed by $J$ over $\mathbb Q(z)$. Every entry of $P_jA_0$ is zero or a signed maximal-rank minor by column replacement. Hence for $P=\sum c_jP_j$,
$$
 A_0 P A_0=D_0g A_0,\qquad P A_0/g\in\mathbb Z[z]^{s\times s},
$$
where $s$ is the number of columns. Put
$$
 K=D_0 I_s-P A_0/g.
$$
This is an integral polynomial matrix of degree at most $2N$, with $A_0K=0$ and $Kw=D_0w$ whenever $A_0w=0$, including Laurent polynomial vectors.

If $y_0$ is integral and $y_0=A_0x^*$ for a rational polynomial vector $x^*$, the vector $x_0=Py_0/g$ is polynomial because it equals $(P A_0/g)x^*$. It is integral by Gauss's lemma since $g$ is primitive and $Py_0$ is integral. It satisfies $A_0x_0=D_0y_0$. All operators and $D_0$ depend only on the presentation.

### Gluing at the correct degrees

Let a homogeneous integral vector $y$ represent a torsion class in degree $m$. Thus there is a homogeneous rational polynomial solution of $Ax=y$, with components of degrees $m-\beta_j$, where a negative degree requires zero. In the first chart put $y_0=y(z,1)$ and take the integral solution $x_0$ just constructed. It need not satisfy the component degree bounds.

Apply the same calculation in the second chart with $A_\infty(w)=A(1,w)$ and $\widetilde y_\infty(w)=y(1,w)$. This gives $1\le D_\infty\le T_N$ and an integral polynomial vector $\widetilde x_\infty$ solving
$$
 A_\infty\widetilde x_\infty=D_\infty\widetilde y_\infty.
$$
In the first coordinate define the integral Laurent vector
$$
 (x_\infty)_j(z)=z^{m-\beta_j}(\widetilde x_\infty)_j(1/z).
$$
Its highest exponent in coordinate $j$ is at most $m-\beta_j$. Homogeneity gives
$$
 (A_0)_{ij}(z)=z^{\beta_j-\alpha_i}(A_\infty)_{ij}(1/z),\qquad
 (y_0)_i(z)=z^{m-\alpha_i}(\widetilde y_\infty)_i(1/z),
$$
so $A_0x_\infty=D_\infty y_0$.

Now $w=D_\infty x_0-D_0x_\infty$ is an integral Laurent kernel vector. Split it into its nonnegative and strictly negative parts, $w=w_++w_-$. Neither part need itself lie in the kernel. The single identity $Kw=D_0w$ gives
$$
 x=D_0D_\infty x_0-Kw_+
   =D_0^2 x_\infty+Kw_-.
$$
The first expression proves integrality and absence of negative exponents, as well as $A_0x=D_0^2D_\infty y_0$. The second bounds the highest exponent in coordinate $j$ by
$$
 \max\{m-\beta_j,\,2N-1\}.
$$
For $m\ge2N$ this is $m-\beta_j$ in every coordinate, including the case $m=2N,\ \beta_j=1$. Homogenization gives a solution in the original degree. Thus the fixed number $D_0^2D_\infty\le T_N^3$ kills torsion in all these degrees.

For each $0\le m<2N$, the ordinary coefficient matrix in degree $m$ has at most $N(m+1)\le2N^2$ rows and columns. Its entries belong to $\{0,\pm1\}$. Choose a single nonzero maximal-rank minor $b_m$ in absolute value, using $1$ for rank zero. Any integral vector in the rational column span can be expressed on the selected independent columns with denominators dividing $b_m$, by restriction to the selected rows. Hence $b_m\le(2N^2)!$ kills all torsion in this degree. A common annihilator is
$$
 D_0^2D_\infty\prod_{m=0}^{2N-1} b_m .
$$
The bound on the order of a *single* homogeneous torsion element uses the maximum of the separate bounds, not this product. This proves the lemma.

## Applying the lemma

Fix one family, residue, orientation and one of the two absolute or the relative extensions. Write $C_{i,m}$ for its group in normalized chain degree $i$ and segment degree $m$, and $c_{i,m}$ for its rank. By the presentation in `integral.tex`, lines 98–117, the graded quotient by incoming boundaries has a presentation with
$$
 r_i=c_{i,0}+c_{i,1}\quad\text{rows},\qquad
 s_i=2c_{i,0}+c_{i+1,0}+c_{i+1,1}\quad\text{columns}.
$$
Indeed, retain the two relations per degree-zero generator and add the boundary columns on the generators of the next chain group in segment degrees zero and one. The differential is linear over $\mathbb Z[u,v]$, so these generate its full image. The listed cells and extension formulas show that each monomial coefficient is $0,\pm1$. Homology embeds into this quotient in every segment degree.

At $m=0,1$ respectively the unextended cell counts are at most $8,13$ for $A$, $10,15$ for $B$ and $6,12$ for $C$, as calculated in `stopping-bound.md`. Each cell contributes at most $M$ copies, so $r_i\le25M$, $s_i\le45M$. We may therefore take $N=45M$ in the bound for individual orders. The remaining exceptional states have at most five cells, so their usual boundary matrices satisfy the same bound by taking shifts zero. Terminal direct sums and the embeddings of the three map groups by exactness prove
$$
 e_p\le\left\lfloor \log_p\max\{T_{45M}^3,(2(45M)^2)!\}\right\rfloor .
$$
The logarithm of this maximum is $O(M^2\log(2M))$.

To bound the combined number of tests, use $N_i=\max\{r_i,s_i\}$ separately and omit zero presentations. Since
$$
 \sum_i N_i\le\sum_i(r_i+s_i)\le70M,
$$
the logarithm of the product of the above common annihilators over all normalized degrees is at most
$$
 O\left(\sum_i N_i^3\log(2N_i)\right)=O(M^3\log(2M)).
$$
The number of families, residues, orientations and extension choices is an absolute constant. The same argument, or ordinary boundary minors, treats the finitely many exceptional states. Their product therefore gives a common annihilator $L$ for all six groups with $\log L=O(M^3\log(2M))$. Every candidate prime found in the actual initial scan occurs in an integral group, so
$$
 \sum_{p:e_p>0}(e_p+1)\le 2\sum_p e_p\le 2\log_2 L.
$$
This is the asserted bound on the total number of exponent tests.

## A one-chart cross-check

There is also a way to get the same order bound with a single chart. Since $x_0-D_0x^*$ is a kernel vector, it equals $K(x_0-D_0x^*)/D_0$. Discard powers below $\max(0,m-2N)$ inside this last application of $K$. This cannot change any output coefficient of exponent at least $m$. Thus a rational kernel vector exists with no powers below that cut and with all coefficients above $m-\beta_j$ in coordinate $j$ equal to those of $x_0$. Solve directly for such a vector $w$ by $A_0w=0$, prescribing its high coefficients from $x_0$. The remaining unknowns are only the coefficients from the cut to $m-\beta_j$, with at most $N(2N+1)$ unknowns in total and entries $0,\pm1$ in the system. Clearing a basic solution by a maximal-rank minor gives $b\le (N(2N+1))!$, and $b(x_0-w)$ is a valid integral solution for $bD_0y_0$. This independently confirms the order of magnitude of the individual bound.
