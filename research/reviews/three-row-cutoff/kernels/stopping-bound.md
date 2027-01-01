# A parameter bound for the exponent search

This note is independent of the correctness of Theorems 9.3 and 9.4. It addresses the open-ended sentence in `verification.tex`, lines 232–235. All notation for the grid is as in the submitted draft. The proof uses the explicit presentation in `integral.tex`, lines 98–117.

## Claim

Let $M$ be the number of exterior matchings of the larger attachment, including the empty matching. For each prime $p$, the maximum exponent $e_p$ of a cyclic $p$-primary summand among all six groups, all lengths and all degrees satisfies
$$
 e_p\le \lfloor\log_p B_{45M}\rfloor .
$$
Here the following deliberately loose integers suffice for $N\ge1$.
$$
\begin{aligned}
 H&=(2N)^N, &
 T&=(2N+1)!\,H^{2N+1},\\
 U&=2(1+T)^{2N+1},&
 R_*&=N(4N+1),\\
 B_N&=T\,R_*!\,U^{R_*}.
\end{aligned}
$$
In particular the number of successive exponent tests per candidate prime, including the first negative test, is $O(M^5\log(2M))$. This bounds the number of tests. It gives no polynomial running-time guarantee for the test as implemented by enumeration of strips.

## A homogeneous presentation lemma

Over $\mathbb Z[u,v]$, suppose a module has at most $N$ generators of degrees $\alpha_i\in\{0,1\}$ and at most $N$ homogeneous relations of degrees $\beta_j\in\{0,1\}$. Suppose every coefficient of the presentation matrix belongs to $\{0,1,-1\}$ when written in monomials. Each torsion element of each graded piece has order **at most** $B_N$. The proof does not assert that every order divides $B_N$.

**Proof.** In degree $m\ge0$ put $u=z,\ v=1$. A homogeneous polynomial of degree $d$ then corresponds bijectively to a polynomial of degree at most $d$, with the negative-degree space understood to be zero. Write $A(z)$ for the resulting polynomial matrix, with $s\le N$ columns. It has degree at most one. In degree $m$ the source in coordinate $j$ is restricted to degree at most $m-\beta_j$, and the target in coordinate $i$ to degree at most $m-\alpha_i$.

Suppose the integral polynomial vector $y$ represents a torsion class. Thus $y=Ax^*$ with $x^*$ a rational polynomial vector satisfying all the source degree restrictions. We must clear denominators with a bound independent of $m$. Write $\rho=\operatorname{rank}_{\mathbb Q(z)}A$. The case $\rho=0$ is immediate, so take $\rho>0$.

### An integral operator

Let $\Delta_\ell$ range over the nonzero minors of size $\rho$, and let $g\in\mathbb Z[z]$ be their primitive gcd over $\mathbb Q[z]$. Every minor of any size has degree at most $N$ and coefficients bounded in absolute value by $H$, by the determinant expansion. This includes all cofactors needed below, with the empty minor equal to one.

There is an integer combination
$$
 \sum_\ell c_\ell(z)\Delta_\ell(z)=Dg(z),\qquad 1\le D\le T,
$$
using at most $2N+1$ individual terms $c_{\ell k}z^k\Delta_\ell$, with $0\le k\le N$ and $|c_{\ell k}|\le(2N)!\,H^{2N}$.

To see this, first express $g$ by a Bézout identity over $\mathbb Q[z]$. Choose a minor of maximal degree $d$. If $d=0$, constants suffice. Otherwise reduce every other coefficient modulo this minor and absorb the multiples into its coefficient. The latter coefficient has degree at most $d-1$ since the numerator after subtraction has degree at most $2d-1$. Thus $g$ lies in the rational span of the indicated shifted minors.

Take their coefficient columns, with rows of degrees $0,\ldots,2N$. The row of degree $\deg g$ is independent of the rows of higher degree since their linear functionals on a representation of $g$ have values nonzero and zero respectively. Select a basis of the higher rows, append this row, and choose a square nonsingular set of columns. Applying its adjugate to the last coordinate vector yields integral coefficients bounded by $(2N)!\,H^{2N}$, using at most $2N+1$ terms. The resulting nonzero polynomial has degree $\deg g$ and is divisible by $g$ over the rationals. Primitivity makes the multiplier an integer, positive after a sign choice. All coefficients of the resulting polynomial are bounded by $T$, so $D\le T$ and the coefficients of $g$ are bounded by $T$ too.

For a minor $\Delta_\ell=\det A_{I,J}$ let $P_\ell$ select the rows $I$, apply $\operatorname{adj}(A_{I,J})$, and insert into the coordinates $J$, using zero on the other coordinates. Then
$$
 A P_\ell A=\Delta_\ell A.
$$
Indeed the selected columns are a basis of the column space over $\mathbb Q(z)$, and the selected rows are invertible on this basis. Every entry of $P_\ell A$ is zero or a signed minor of size $\rho$, by column replacement.

Set $P=\sum_\ell c_\ell P_\ell$. Then $APA=DgA$, and $PA/g$ is an integral polynomial matrix by primitivity and the preceding minor identity. We have
$$
 \deg P\le 2N-1,\quad \deg(PA)\le 2N,\qquad
 \|P\|_\infty,\ \|PA\|_\infty\le T
$$
where the norms refer to individual coefficients. The bound for $PA$ uses the same shifted combination of minors, so there is no additional matrix-size factor.

Define
$$
 K=D I_s-PA/g.
$$
It is integral, $AK=0$, and $K$ acts by $D$ on $\ker A$. Its degree is at most $2N$ and its coefficients have absolute value at most $U$. For the last assertion, in long division of an entry of $PA$ by $g$, the absolute value of the next quotient coefficient is at most $T$ times one plus the sum of the absolute values of the preceding quotient coefficients, because the leading coefficient of $g$ has absolute value at least one. The largest quotient coefficient is thus at most $T(1+T)^{2N}$.

### Restoring the degrees

The vector
$$
 x_0=Py/g=(PA/g)x^*
$$
is a rational polynomial vector. It is integral by Gauss's lemma applied to the integral numerator $Py$ and the primitive divisor $g$. Also $Ax_0=Dy$, and $\deg x_0\le m+2N-1$. The remaining problem is that $x_0$ may fail the degree restrictions.

A rational correction $Kz'$ with $x_0-Kz'=Dx^*$ exists. For example, use $z'=(x_0-Dx^*)/D$, which has degree at most $m+2N-1$. We only need to cancel the coefficients in coordinate $j$ at exponents
$$
 m-\beta_j+1,\ldots,m+4N.
$$
All these exponents are at least $m$. It therefore suffices to allow in each coordinate of the unknown correction vector $z'$ only the exponents
$$
 \max(0,m-2N),\ldots,m+2N.
$$
Discarding lower coefficients of the displayed rational solution cannot affect the required equations. Higher coefficients are already unnecessary, and a product with $K$ can have no terms beyond the displayed output range.

This is a consistent rational linear system with an integral right hand side, at most $R_*$ rows and columns, and integral entries bounded by $U$. Choose a basic solution on independent columns and clear its denominators with a nonzero maximal-rank minor, or one for a zero matrix. Its absolute value $b$ is at most $R_*!\,U^{R_*}$. Consequently $b(x_0-Kz')$ is integral, satisfies the original source degree restrictions, and maps to $bDy$. Thus the order of the class of $y$ is at most $bD\le B_N$, as asserted. $\square$

## Applying the lemma to the strip

Use a fixed residue and a fixed orientation of any one of the three infinite families, with $m$ the segment parameter in the proof of Theorem 9.3. Use any one of the two absolute extension functors or their relative quotient. In normalized chain degree $i$, write $C_{i,m}$ for the corresponding free abelian group. The presentation in the draft gives the graded module $\bigoplus_m C_{i,m}$ generators in degrees zero and one, with the two families of relations $uz-u_0z,\ vz-v_0z$ for basis elements $z$ of $C_{i,0}$. Here $u_0,v_0$ denote the two actual maps from segment degree zero to one.

The same presentation, with the boundary columns on $C_{i+1,0}$ and $C_{i+1,1}$ appended, presents the quotient by incoming boundaries. This follows because the differential is a degree-zero module map and its source is generated in those degrees. The homology embeds in this quotient in every segment degree. It is enough to bound the torsion orders of the quotient.

At $m=0,1$ the numbers of cells before extension, summed over all chain degrees, are bounded as follows.

| Family | $m=0$ | $m=1$ |
|---|---:|---:|
| $A$ | 8 | 13 |
| $B$ | 10 | 15 |
| $C$ | 6 | 12 |

Indeed the counts are $4p+3+|I|$ for $A$, $4p-2l+7+|I|$ for $B$, and $2k$ for $C$, with the indicated synthetic indices of the draft. A basis element has at most $M$ exterior copies. The quotient presentation therefore has at most $25M$ rows and $20M+25M=45M$ columns. Each monomial coefficient is zero or a signed unit. This follows directly from the listed differentials, the formulas for $u,v$, and the exterior differential. Interior terms keep the exterior matching and exterior terms strictly decrease it.

The finitely many other terminal states have at most five cells each and use ordinary integral boundary matrices of the same height. They fit the lemma at degree zero by taking all shifts zero. In an actual strip the homology is a finite direct sum of the terminal groups with translations. A cyclic $p$-primary factor of maximal order must occur in a summand. The three map groups embed in the two absolute and the relative homology groups by exactness. This proves the claimed bound on $e_p$.

## If the total number of tests is desired

The prime list can also be bounded polynomially in size without using the very large integer $B_N$ as a bound on the number of primes. Set $L_0=3M+16$ and $d_0=(5L_0+8)M$. Corollary 9.2 locates every prime by length $L_0$. A path of that length or less visits only family indices $k\le L_0$. There are at most $6(L_0+1)+9$ underlying terminal states in that range including both orientations and the exceptional states. Each of the three extensions has at most $d_0$ cells. For every nonzero boundary matrix choose a nonzero minor of full rank over $\mathbb Q$. The primes of the corresponding homology torsion divide the product of these minors because homology embeds in the quotient by incoming boundaries. Within one complex the sum of the matrix ranks is at most $d_0$, so this product has absolute value at most $d_0^{d_0}$ by the determinant expansion. Hence at most
$$
 3(6(L_0+1)+9)\, d_0\log_2 d_0
$$
different primes need tests. Multiplying by $1+\lfloor\log_2 B_{45M}\rfloor$ gives $O(M^8\log^2(2M))$ exponent tests overall. The estimates are intentionally coarse.
