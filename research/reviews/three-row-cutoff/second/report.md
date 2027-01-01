# Anonymous mathematical referee report on the uniform bounds

## Material reviewed and verdict

I read the supplied 337-line *uniform.tex*, together with the definitions and supporting arguments in *states.tex*, *continuations.tex*, *exterior.tex*, *integral.tex*, *effective.tex* and *sharp.tex*. The line references below identify the supplied version. I separately tested the proposed replacement of the interpolation argument by the dimension of specialized integral syzygies, including the suggested further reduction to the length bound $6M+16$. The assessment uses the texts and new calculations from definitions. It does not depend on other reports, external publications or existing verification programs.

**No essential error found in the supplied §§9.7–9.8.** The determinant method gives the claimed uniform bound on the order of each primary factor. The interpolation proof for the mixed coefficients works. The proposed stronger proof also works. In fact the elementary dimension argument and the state simplifications justify **$6M+16$ for the numerator and detection bound**, independently of the exponents. I recommend the stronger proof. It uses only one indeterminate and it makes the role of the degree-zero generators explicit.

The order lower bound in *uniform.tex* 172–192 applies to the class of general presentations in the chart lemma. Neither optimality of the cutoff for grid attachments nor optimality of an attachment exponent bound follows from that example. The text correctly limits its claim.

## 1. Uniform order bound in §9.7

### One integer for the low degrees, lines 26–88

Use the ordinary total grading with $u,v$ of degree one. All torsion here means torsion of the underlying abelian groups. In degree $m\ge1$ every basis shift, zero or one, contributes exactly one coordinate modulo multiplication by $u$. The map on quotients is $A(0,1)$. The two free modules admit injective multiplication by $u$, so the kernel comparison gives
$$
0\longrightarrow K_{m-1}\xrightarrow{u}K_m\longrightarrow
\ker A(0,1)\longrightarrow C_{m-1}\xrightarrow{u}C_m .
$$
This proves lines 42–51, including $m=1$ when some coordinates were absent in degree zero.

For a free basis of $L_m$, projection to a full-rank row minor is injective on its rational span. The torsion of the quotient by $L_m$ consists exactly of the classes represented in this span. Their projected classes inject into the finite cokernel of the square basis minor, of order $e_m$. If an integer kills the torsion of $C_m$, it sends each torsion class of $C_{m-1}$ into the torsion of this kernel. Multiplying by $e_m$ therefore kills it. Descending proves lines 53–62. The harmless extra factor $e_0$ is convenient in the determinant.

The kernel of $K_m\to L_m$ is $uK_{m-1}$ because $u$ acts injectively on the free target. The quotient is free abelian, so each chosen basis lifts and the combined shifted lifts form an integral basis of $K_d$. The chosen coordinate blocks are disjoint by their distinct $u$-exponents. All additional terms of a lift have larger exponent than its diagonal block, proving triangularity at 64–71.

At 73–85 let $r=\operatorname{rank}B_d$. Projection to the $r$ chosen independent rows is injective on the rational image. The kernel lattice is primitive since its quotient is a subgroup of a free abelian group. Completing its basis to one of $F_d$ gives the determinant as the stated product of the projection determinant and the index of the projected image. The order of the torsion of $C_d$ divides that index by the same projection argument. Expanding along the coordinate rows gives a maximal nonzero minor of $B_d$ up to sign. Thus the order of the torsion in degree $d$ divides $D$, a fact stronger than merely bounding its exponent. At $d=N-1$ there are at most $N^2$ columns and at most $2N$ signed entries per column. The determinant estimate in lines 86–88 follows directly. This also covers zero rank and $N=1$ using the empty determinant convention.

### Descent from larger degrees, lines 90–137

The determinant of a nonzero order-$\rho$ minor is homogeneous because every contributing term has the same total shift difference. Specialization at $(Z,1)$ preserves a nonzero homogeneous polynomial. Its coefficient content $h$ is at most $2^\rho\rho!\le (2N)^N$. For an unselected column the Cramer relation has total degree $\deg\Delta+\beta_j$. Replacement coefficients forced to have negative polynomial degree vanish. If there is such a column, $\rho+1\le N$. The specialized relations after multiplication by suitable powers of $v$ give a basis in the generic kernel since their coordinates outside the minor form a nonzero scalar diagonal matrix. With no extra columns the generic kernel vanishes. Hence rational multiplication by $u-Zv$ is injective in the range actually used.

For a torsion class at degree $m>d$, each evaluated representative is in the rational column span. Solving on the chosen rows and using the adjugate clears denominators on *all* rows, by injectivity of that projection on the rational image. Thus $\Delta(Z_i,1)$ kills its image over the polynomial ring. A single $h$ suffices since each $h g(Z_i)$ divides $h\prod_i g(Z_i)$.

The product divisibility at lines 122–130 is valid even with torsion and zero divisors in the module. After the first $j-1$ divisions, evaluate the remaining equality at $(Z_j,1)$. The factors already removed act by $Z_j-Z_i$. Each is monic up to sign in the earlier independent variable $Z_i$, on a cokernel defined over the ring omitting that variable and then extended polynomially. It therefore acts injectively on this module. The residual element evaluates to zero and is divisible by the next $u-Z_jv$. The final division begins in degree $d+1=N$, so the hypotheses on the evaluation quotient apply throughout. This argument does not require a general assertion about intersections of principal multiples of a module.

The product is injective after passing to the rational function field by the successive one-factor assertions. The element $y$ then vanishes there. Consequently every polynomial coefficient of $y$ is torsion in $C_d$, so $Dy=0$. The multivariable polynomial $U$ is primitive and an integral combination of its coefficients equals one. Thus $Dh$ works in all degrees and is at most $(2N)^{N(N+1)}$.

### The grid presentations and number of tests, lines 139–170

I checked the presentation against *integral.tex* 28–117 and the cell lists in *states.tex* 47–67, 159–182, 314–328, 366–379. For $A,B$, taking $p=l+m$ for all $m\ge0$ includes the artificial intervening indices. The generator coverage at $m\ge2$ needs those intervening indices, which the manuscript supplies. The right extension has split image, also on the exterior copies. In the three-term exact sequence in *integral.tex* 108–109 the first image is primitive by the split first coordinate. Surjectivity at the other end and the affine ranks then give exactness integrally. Induction on the degree generates all relations from the displayed degree-one relations.

The old cell counts at $m=0,1$ are as follows. The three columns use residues $0,1,2$ for $A,B$, and $k_0=1,2,3$ for $C$.

| Family | First | Second | Third |
|---|---:|---:|---:|
| $A$ | 3, 8 | 8, 13 | 4, 9 |
| $B$ | 7, 12 | 10, 15 | 8, 13 |
| $C$ | 2, 8 | 4, 10 | 6, 12 |

The bound of $25M$ generators, $20M$ lengthening relations, and $25M$ incoming boundaries follows. There is no summation of two old contributions into a coefficient of size two. The formulas for the two maps use distinct named cells within each column, and exterior deletion changes the exterior matching while old differentials preserve it. The relative quotient just omits some terms. The isolated states can be considered in degree zero using their ordinary constant matrices. Homology embeds in chains modulo incoming boundaries. The three integral map groups embed respectively in the appropriate source, target and relative homologies by exactness, as in *effective.tex* 38–55.

In a direct sum the maximal $p$-power order is the maximum over the summands. There is no inference that the product of the prime powers for all primes is itself at most $T_{45M}$. For that product one can instead multiply the chart integers. The sum of the presentation sizes over the chain degrees of any fixed family, residue, orientation and extension is at most $(25+45)M$. This controls the sum of their logarithmic bounds by $O(M^2\log(2M))$, across boundedly many such choices. Each occurring prime contributes $e+1\le2e$ exponent tests. The last negative test and the prime-detection step in *effective.tex* 24–36 are consistent with this estimate. The coarser length $6M b(45M)+16$ bounds the observation needed for the series. It need not be the number of tests.

### Order example and scope, lines 172–192

The presentation has $3r$ generators and $3r+1$ relations. The two constant systems eliminate the vector $b$ and give $t_i=r^i x_0$. The two recurrences imply $u^r x_0=0$ and $u^r x_0=r^{r^2}v^r x_0$. The proposed assignment satisfies every relation over $\mathbb Z/r^{r^2}$. Evaluation does not need to respect the grading to give an abelian group map from the degree-$r$ part. In fact the map splits off the cyclic subgroup generated by $v^r x_0$, since its generator maps to one and is killed by $r^{r^2}$. For a power of two $r$ this is a single primary factor. Its logarithm has order $N^2\log N$ with $N=3r+1$. If a bound for every large size is desired, take the largest power of two at most $(N-1)/3$. It is within a fixed factor of $N$. I see no overclaim in the restriction at line 191.

## 2. The interpolation version of §9.8 in the supplied source

**Lines 217–258.** The localization at $(p)$ is a discrete valuation ring, even with countably many independent indeterminates. Every nonzero element is a power of $p$ times a unit and every nonzero ideal has a least valuation. Flatness carries finite $p$-group logarithmic orders to lengths. The mixed module is killed by $p^{a+e}$. A homogeneous lift of $f$ on the generating free module exists by choosing representatives of the same shifts, so the new presentation also has shifts zero or one. It can have arbitrarily large integer coefficients. The kernel comparison for first differences does not need a height bound. Multiplying a relation among columns by $v$ leaves its evaluated vector unchanged. Thus the images in the fixed specialized kernel are nested and the integers $D_k$ are nonincreasing.

**Lines 260–274.** Taking the quotient by the image $E$ of the torsion gives the construction on the free quotients because $f$ takes torsion to torsion. For the resulting modules $\bar S,\bar T$ one has
$$
0\to \bar T/p^e\bar T\to W/E\to\bar S/p^a\bar S\to0 .
$$
The injectivity of the first arrow uses that multiplication by $p^a$ on $\bar S$ is injective. The corresponding assertion for $S$ itself could be false. The text takes the free quotient at exactly the required point. The formula for $\lambda$ follows, and telescoping the first differences cancels the rank terms from $k=N$ onward. The signs of the two $\ell_*$ terms in line 273 are correct.

**Lines 276–301.** After base change the $m$ evaluations are simultaneously onto. Each generator has all polynomials through degree $m-1$ available, and the pairwise differences of the interpolation points are units. The excess of the source rank is at most $\operatorname{rank} S_0\le N$. For a surjection $X\to Y$ of these modules, the kernel on free quotients surjects onto $Y_{\rm tor}/\operatorname{im}(X_{\rm tor})$ by taking representatives. Thus at most $N$ elements are needed for this discrepancy. A maximal minor of the specialized matrix has valuation at most $N\log_p(2N)$. The order ideal of the torsion, equivalently the product of the nonzero Smith factors over the valuation ring, divides that minor. In particular the same exponent kills the torsion of every one of the evaluated summands. The missing length is therefore at most $N^2\log_p(2N)$ for each of $S,T$.

The commuting square of evaluation maps on the two torsion submodules and their images in $W$ passes that bound to $m\ell_*-\ell_m$. This direction of the inequality is correct even if evaluation kills extra elements of $E_m$. The order bound at degree $d$ controls $\ell_d$. It follows that every partial sum of $D_k$ starting at $N$ is at most $4N^2\log_p(2N)$. If a defect were positive at $\eta(N)$, monotonicity would make the number of positive terms larger than this bound. Thus the stated affine range is valid.

**Lines 304–337.** The chain-level epimorphism
$$
(s,t)\longmapsto (s\bmod p^a,\ f(s)+p^at\bmod p^{a+e})
$$
has the indicated kernel on the *free chain groups*. It sends boundaries onto boundaries since it is onto in the next chain degree. Passing to quotients by incoming boundaries therefore gives the claimed $W$ even when those quotients have torsion. Applying the same kernel calculation for the first time after quotienting would be unjustified, but that is not the argument given. The signed target shift of $\delta$ in *effective.tex* 44–55 makes the map a chain map. Exterior deletion commutes with the segment maps, so all maps are homogeneous in the segment degree.

The homology identity for $\lambda_i$ follows by subtracting the length of the outgoing image, namely $\operatorname{length}Y_{i-1}-\lambda_{i-1}$. The common-interior argument applies to mixed coefficients using the cellwise decomposition in *effective.tex* 104–118. For each fixed coefficient choice, boundedly many extra cells suffice. No uniform bound in $a,e$ on the size of that difference is needed to force equal slopes. The summation and numerator shifts are checked separately below.

## 3. Stronger one-point argument and the linear length bound

The following is an independent validation of the proposed replacement. It also proves the stronger dimension estimate in terms of degree-zero rows.

### Generic multiplication over a valuation ring

Let the homogeneous presentation have arbitrary integer coefficients and shifts in $\{0,1\}$. Write $s$ for the number of columns, $\rho$ for the rank over $\mathbb Q(u,v)$, and $I$ for a set of $\rho$ independent rows. Let $g_0$ be the number of those rows of degree zero. Fix a prime $p$ and put $\mathcal O=\mathbb Z[Z]_{(p)}$, with residue field $\mathbb F_p(Z)$. The assertion is that multiplication by $u-Zv$ on the cokernel after base change is injective from degree $k-1$ to $k$ as soon as $k\ge g_0+1$.

In degree $k$, the lattice $K_k=\ker B_k$ is primitive. Its reduction modulo $p$ embeds in the reduction of the free source and has dimension $\operatorname{rank}_{\mathbb Z}K_k$. Dehomogenization at $(Z,1)$ is injective as a map of $\mathbb F_p$-spaces on each homogeneous coordinate. Denote the resulting space of polynomial vectors by $U$. Projection of the rational column image to the selected rows is injective by the rank condition, including on the homogeneous degree-$k$ image. Consequently
$$
\dim_{\mathbb F_p} U\ \ge\
\sum_{j=1}^s (k+1-\beta_j)-\sum_{i\in I}(k+1-\alpha_i).
$$
If its span over $\mathbb F_p(Z)$ had dimension $t<s-\rho$, some $t$ coordinates $J$ would give an injective projection on that span and hence on $U$. The retained coordinate polynomials have dimensions at most $k+1-\beta_j$. Subtracting the two bounds gives
$$
0\ \ge\ \sum_{j\notin J}(k+1-\beta_j)-\sum_{i\in I}(k+1-\alpha_i)
\ \ge\ (s-t)k-\rho k-g_0\ \ge\ k-g_0 .
$$
This is impossible for $k\ge g_0+1$. The alternative coarser inequality using only $k+1$ in each projected coordinate likewise proves the proposed threshold $\max(1,\sum\beta-\sum_{i\in I}\alpha_i)$.

The rank of $A(Z,1)$ over $\mathbb Q(Z)$ is $\rho$, since rank minors are homogeneous. Choose $s-\rho$ evaluated integral syzygies independent after reduction in the residue field. Their unit minor makes their $\mathcal O$-span a direct summand of $\mathcal O^s$ of rank $s-\rho$. It lies in $\ker A(Z,1)$ of the same rank and thus equals it. Indeed the quotient of the latter by this span is a torsion submodule of a free module. If $s=\rho$ the evaluated kernel is already zero. No equality with the *entire* kernel of the matrix reduced modulo $p$ is required. That larger kernel can jump in dimension. The kernel comparison now gives the asserted injectivity. For finite $p$-group graded pieces the length difference is the constant evaluated length for $k\ge g_0+1$, so the length function itself is affine for **$m\ge g_0$**.

### Applying this argument to the mixed coefficient modules

The presentation of $W$ in lines 217–239 is of full row rank over the rational function field because the added mixed relations have triangular diagonal blocks $p^a I,p^e I$. For the coarser shift-sum estimate the additional columns have exactly the shifts of the generating rows. Their contributions cancel. Each original presentation has at most $20M$ lengthening relations and $15M$ incoming boundaries of shift one, giving the proposed threshold $70M$ and hence $210M+16$. This estimate is valid. The following reductions give the stronger bound.

1. **Remove duplicate old cells.** For the inclusion or projection use the identity lift of every common exterior matching and named old cell. Its mixed relation $(p^a s,-f(s))$ has a private coefficient $-1$ on the corresponding target generator. Substitute that generator by $p^a$ times the source generator. This preserves homogeneity and all remaining shifts, with arbitrary integer coefficients allowed in the one-point argument. For the inclusion retain the source rows on the smaller exterior and the target rows on the difference. For the projection retain all source rows. For $\delta:C\to\Sigma A$, the relative and smaller exterior supports are disjoint to begin with. The same counting works for a single coefficient ring. Thus a given exterior matching contributes rows from at most one copy of the old state in each chain degree.

2. **Remove private unit pivots in A and B.** Only segment degree zero matters for $g_0$. At a full mask use incoming boundaries of the old degree-two generators. Each $r_i$ has its private coordinate $\beta_i$, and in B the two end relations have private coordinates $L_6,R_3$. For the inclusion take the incoming columns of the source for a common exterior matching and of the target otherwise. For the projection take the source columns. For $\delta$ take them in the corresponding disjoint supports. Their old terms have signed unit coefficients at the selected rows. Exterior deletion keeps old degree two, so cannot itself occupy a selected old-degree-one row. Equivalently, sorting by exterior size gives the expected triangular matrix. The eliminations leave at most four rows per exterior matching for A and three for B in any single chain degree. In detail the full-mask old-degree-one counts after the eliminations are $2,4,3$ for A and $2,3,3$ for B in the three residues. Proper masks have at most three such rows already. The other old degrees are bounded by two in A and three in B. The degree shift on $\Sigma A$ changes which old degree a fixed matching contributes, without changing these upper bounds.

3. **Remove no-join copies in C.** For $k\ge1$ take all exterior matchings using no joining edge. They form a subcomplex, preserved by the two segment maps and all three exterior maps including $\delta$. Each full old $C_k(7)$ is a bounded acyclic complex of free groups, hence contractible. Filtering the no-join subcomplex by exterior size gives acyclic subquotients, over each coefficient ring as well. This works for the two absolute complexes and the relative complex. Comparing the short exact sequences $0\to T_e\to Y\to S_a\to0$ for the no-join part, the whole, and the quotient shows first that the no-join $Y^0$ is acyclic and second that $Y/Y^0$ is the mixed pullback for the two quotient complexes. The end maps are onto the quotients since the original subcomplexes are degreewise spanned by subsets of the basis. In particular a $\delta$ term from deleting the last joining edge can disappear in the quotient without causing any exactness problem. This argument must be made at the chain level before replacing $Y_i$ by its quotient modulo boundaries. With those copies removed, the same degree-zero and degree-one presentation applies by exterior matching. Every remaining mask is proper. At segment degree zero the old path has one, two or three vertices of distinct colours. At most two are present, with at most one edge, and no full-mask filling. Hence $g_0\le2M$ in C. The isolated state $C_0$ stays separate.

4. **Translate to a numerator bound.** The three estimates are $g_0\le4M,3M,2M$ for A, B, C respectively. They apply to both chain degrees in the homology length formula. The chain-length correction remains affine, also in the no-join quotient. For A and B the segment parameter is $\lfloor2k/3\rfloor$, and for C it is $\lfloor(k-1)/3\rfloor$. Thus every $k\ge6M+1$ lies in the affine range. By the common interiors in *exterior.tex* 136–151 and the mixed comparison in *effective.tex* 104–118, the three-step increment is the same for each residue in a given family. One can use the original C spaces for that comparison, since the quotient preserves their homology.

If a family has constant three-step increment for $k\ge K$, multiplying its series by $(1-x)(1-x^3)$ leaves degree at most $K+3$. The two successive increments entering the coefficient at $K+4$ are already equal. With $K=6M+1$ this gives $6M+4$. In *exterior.tex* 172–201 the three nonconstant family multipliers have degrees $12,12,11$. The isolated and constant-term corrections have degree at most sixteen. Thus the numerator degree is at most **$6M+16$**. The needed single coefficient series obey this estimate as well. Free ranks already satisfy the smaller estimate in *exterior.tex*. The two divisions by $1+t$ and the differences in *effective.tex* 80–90, 120–130 preserve the $x$-degree bound. A nonzero numerator requires a nonzero coefficient within the bound because the denominator has constant coefficient one in $x$. All occurring elementary divisors and the least annihilators are detected there. This controls the observation length, without a running-time claim.

### Sharpness of the one-point lemma

For unrestricted presentations the threshold $g_0+1$ for the injectivity step is sharp. Take degree-zero generators $x_1,\ldots,x_r$, impose
$$
u x_1=0,\qquad v x_i=u x_{i+1}\quad(1\le i<r),\qquad v x_r=0,
$$
and reduce modulo $p^a$ on every generator. This presentation has full row rank and $g_0=r$. At degree $m$ the classes $u^m x_j$ for $m<j\le r$ are a basis over $\mathbb Z/p^a$. Indeed every monomial $u^{m-b}v^b x_i$ reduces to $u^m x_{i+b}$ if the index is at most $r$, with indices at most $m$ killed by the left relation. For independence, map that monomial to the coordinate indexed by $i+b$ if $m<i+b\le r$ and to zero otherwise. Every defining relation is respected. The length is therefore $a\max(r-m,0)$. The multiplication step at $k=r$ still has a nonzero kernel. This general example supplies no lower bound on the best grid cutoff.

## 4. Minor editorial requests and independent tests

* At *uniform.tex* 27–31 one could say “torsion as abelian groups” and explicitly give $u,v$ degree one if the chart lemma is to be read independently.
* If the interpolation proof is retained, at 288–291 it would help to identify the torsion length with the valuation of the maximal determinantal ideal over the valuation ring. This is a standard immediate consequence of Smith reduction. It avoids a possible confusion between torsion order and exponent.
* At 311–316 I would add that surjectivity in the next chain degree sends the source boundaries onto the target boundaries. This clarifies why the passage to chains modulo boundaries respects the displayed presentation.
* At *verification.tex* 246–249 refer to the sharper cutoff theorem in addition to the order theorem. The latter reference is correct for the original version, but leaves the stronger observation bound unmentioned.

Two new standard-library scripts accompany this report. Running **python3 -B stress_uniform.py** tests the low-degree determinant construction, the common integer on further degrees, specialized maximal minors and first differences for 160 reproducible small mixed presentations. The examples include projections, arbitrary additional target relations, free generators with nonconstant images, scalar coefficients and unequal coefficient exponents. A separate identity-map example on a presentation of $\mathbb Z[u,v]/2$ gives length $m+1$ instead of the naive $2(m+1)$. The sharp one-point examples were checked for $r=1$ through 8. The Hadamard assignments were checked for $r=2,4,8,16,32$. Running **python3 -B state_bounds.py** enumerates all initial masks and residues and verifies the old cell counts and private-pivot bounds. These finite tests are ancillary. The arguments above establish the estimates for arbitrary indices and arbitrary exponents.
