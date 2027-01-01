# Independent mathematical audit of the uniform cutoff

## Part I. Public argument, §§9.7–9.8

I used the mathematical source at revision `f2c3644d5b09a23bc815b37199492f1272580816`. The checked-out revision had a different hash but the top-level paper TeX files agreed. The line numbers below refer to that requested revision. I wrote this part before reading the proposed shorter cutoff. I used no other review, external source, or pre-existing test. My independent finite check is `check_base.py`. The proofs here do not rely on the finite tests.

**Verdict.** The stated bound $3M+16$ is valid, including for the mixed lengths needed to count the integral kernel, image and cokernel. The primary order and common annihilator bounds also hold. I found no fatal or substantive gap in these sections. Two short clarifications about early cancellations and the meaning of the mixed coefficients are given below.

### Definitions and dependencies

The grading is size. An exterior matching $\sigma$ of the larger exterior contributes an old chain in size $i-|\sigma|$, using old cells whose masks are contained in the set of unoccupied rows. For a suspended target, replace that old degree by $i-1-|\sigma|$. The number $M$ counts all exterior matchings, including the empty one and the joining edges. The smaller set is a down-set in the larger set. Each deletion increases the allowed mask, a fact needed for removing any family of subcomplexes compatible with mask inclusions.

I checked the horizontal and vertical sign conventions of `chains.tex` 54–91, the state lists of `states.tex` 33–95, 159–210, 314–328 and 366–379, the labelled transition multiplicities used for summation, and the exterior convention of `exterior.tex` 39–60. In the extension the old differential is multiplied by $(-1)^{|\sigma|}$, and the other differential is exterior deletion. The latter is the identity on an old chain followed by the level inclusion. Degree-zero labelled maps commute strictly with these deletions. Ordinary translations keep the matrices unchanged. The usual signed suspension used for the connecting map is a separate operation. No geometric realization or extra hypothesis on the exterior is used in this part.

The segment parameter in `integral.tex` 28–117 is valid also for the auxiliary values that are never attained by a strip. For $k=3q+\lambda$, the three actual values of $m$ in A and B are $2q,2q,2q+1$. The auxiliary value $m=0,\lambda=2$ is allowed in the lists, although the first actual value is one. In C one fixes $k_0=1,2,3$, writes $k=k_0+3m$, and treats $C_0$ separately.

The left and right maps commute. In A both composites on the two right cells give $\mu-\alpha_{p+2},\gamma_{p+2}$. In B the exceptional left rule in residue one gives $d(\gamma_2-\alpha_1)=0$ and sends $d r_1$ to $d r_2$. The left and right replacements commute even at $p=l$, because the newly introduced segment is ordinary. In C the new filling has boundary the fourth vertex and the right extension fixes that replacement. The column supports decrease labels. In all families the right map has a split image, the chain ranks are affine for every mask, and from degree two each cell is reached by a single cell using one of the two maps. In particular the last three edges of C when $k_0=1,m=2$ come from the three edges at $m=1$. For each chain degree the complex with arrows $(v,-u)$ and $(u,v)$ is exact in segment degrees at least two. Indeed the first image is primitive by the split component, has the required rank by affineness and is contained in the kernel. Induction on homogeneous relations gives the stated presentation in degrees zero and one.

### The two affine starting indices, uniform.tex 23–88

Write $\Delta=\sum\beta-\sum\alpha$. For $k\ge1$, multiplication by $u-Zv$ on the two free modules is injective. Its cokernels in degree $k$ have all coordinates present, with induced map $A(Z,1)$. A diagram chase in these short exact sequences gives precisely the quotient of $\ker A(Z,1)$ by evaluations of degree-$k$ syzygies as the kernel on $W$. Over the DVR the length of the cokernel of the evaluated matrix is independent of $k$, and the matrix has row rank $r$ in the fraction field by finiteness in degree $k$. The flat extension takes each composition factor $\mathbb F_p$ to the residue field $\mathbb F_p(Z)$.

The integral kernel is primitive because its quotient is the image in a free group. Its image modulo $p$ thus has dimension $(s-r)(k+1)-\Delta$. Homogeneous evaluation as polynomials is injective coordinatewise over $\mathbb F_p$. If the span over the rational function field had dimension $q<s-r$, then projection onto $q$ suitable coordinates gives both
$$
(r+1)k\le rk+b,\qquad (s-r)(k+1)-\Delta\le(s-r-1)(k+1).
$$
Thus failure of full rank forces $k\le b$ and $k+1\le\Delta$. In all other cases a unit minor gives a rank-$s-r$ primitive submodule in the evaluated kernel, hence equality. This includes $s=r$. One must reduce the integral kernel, because the kernel of the reduced matrix may be larger. The printed argument makes this distinction. First differences are therefore constant from the step ending at $b+1$, or from that ending at $\max(1,\Delta)$. These give the claimed affine starting indices. In the extremal example the index assignment kills both endpoint relations and identifies the interior ones. The surviving $v^m x_i$ are independent and the length is $\max(0,b-m)$.

### Mixed coefficients and the three maps, uniform.tex 90–138 and effective.tex 38–125

Write the split exterior basis of the larger extension as $A\oplus C$, with upper-right differential $\delta$. Then $d_A\delta+\delta d_C=0$. The correct target is $\Sigma A$, with differential $-d_A$. An off-diagonal term can only delete an exterior edge, since the old differential keeps the same matching. A lift of a relative cycle in the second summand proves that its induced map is the connecting map. The kernels of inclusion, projection and this connecting map in size $i$ are respectively the kernel, image and cokernel of the original homology inclusion in that same size. For the last one, only the **target** of the connecting map is shifted.

For any of the three chain maps, the pair presentation of $Y_i$ is exact before reducing the incoming boundaries. Every compatible pair lifts by first choosing an integral lift $s$ of its first coordinate and then dividing the difference of the second coordinate and $f(s)$ by $p^a$ modulo $p^e$. A kernel element has the form $(p^a x,-f(x)+p^e y)$. This calculation uses freeness at the chain level. Since the surjection is a chain map onto every degree, the incoming image is exactly the image of the two incoming images upstairs. Hence the same presentation descends to the modules of chains modulo boundaries, which can have torsion. The two families of mixed columns suffice on homogeneous generators because $f$ is linear. If $W_i=Y_i/\operatorname{im}d_{i+1}$, then
$$
\ell H_i(Y)=\ell W_i+\ell W_{i-1}-\ell Y_{i-1}.
$$
Indeed the outgoing image in degree $i-1$ has length $\ell Y_{i-1}-\ell W_{i-1}$. The last chain length is affine by the short exact sequence with outer terms $T_e,S_a$.

For the exact sequence $0\to T_e\to Y\to S_a\to0$, lifting $s$ with $ds=p^a u$ gives the connecting class of $f(u)$ modulo $p^e$. All $p^a$-killed source classes arise in this way. On actual strips where $e$ bounds the target's primary exponent, reduction is injective on the primary subgroup. No such bound is needed on auxiliary states to prove the affine estimate. If $J_i$ counts the resulting image length, the adjacent terms are $J_i+J_{i-1}$, giving the series factor $1+t$. Subtracting $J$ from the length of the source subgroup killed by $p^a$ then counts the corresponding subgroup in the **integral** kernel. Taking $2K_a-K_{a-1}-K_{a+1}$ counts factors of exact order $p^a$, with the stated endpoint conventions. This argument does not identify reduction of a kernel with a kernel after reduction.

A labelled chain equivalence gives a commuting square for each map, including $\delta$, and hence a morphism of the short exact sequences for $Y$. A homology isomorphism on the two outer complexes gives one on the middle. This proves the requisite decomposition on terminal states and the compatibility with translations. The same comparison works for an acyclic subcomplex in each of the two inputs. Degreewise splittings guarantee exactness after coefficient reduction. Filtering by exterior size has associated graded complexes the removed old lists, with a possible sign change, so acyclicity is preserved.

For the inclusion and projection the common matchings carry identical lists in source and target. Choose identical homogeneous lifts there and use the mixed column with a target unit to eliminate each shared target generator. In the projection a source belonging to the smaller exterior maps to zero. For the connecting map the source matchings are the relative ones and the target matchings the smaller ones, so they are disjoint. In every case at most one copy of any matching in one old degree remains in a fixed chain degree. Eliminating a degree-zero or degree-one pivot by a homogeneous substitution preserves all remaining column degrees.

### Cell counts and pivots, uniform.tex 139–196

In A the full-mask pairs form a direct sum of disks. In B the two lists accompanying a single vertex have difference bounded by $K_i$, giving a split three-term exact complex when both are present. The successive differences have disjoint unit pivot sets. In particular $\gamma_1$ of mask 5 in residue one is skipped in $f_i$. In each list the left action increments the index and the right action fixes it. Hence all removed vectors in A and B are imposed by degree-zero relations. These lists are nested under enlargement of the allowed mask. In C every removed matching has full mask and remains full under deletion. Its entire old complex is acyclic, including over all the indicated coefficients.

Here is the raw count in segment degree zero after the listed acyclic removals and **before** incoming pivots. Each triple lists old degrees $0,1,2$. The last column is the full mask.

| Family and residue | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| A0 |100|100|100|110|100|100|110|010|
| A1 |100|100|200|220|100|110|220|031|
| A2 |100|100|100|110|100|110|110|020|
| B0 |100|000|100|010|110|010|010|021|
| B1 |100|000|110|020|110|020|020|042|
| B2 |100|000|110|020|110|010|020|031|
| C1 |000|000|000|000|100|100|100|000|
| C2 |000|100|100|210|000|100|100|000|
| C3 |000|100|100|200|100|210|210|000|

For B, $d r_R$ has a unit at $R_3$. For residue one, $d r_1$ has a unit at $\beta_1$. Both rows are untouched by the removed lists. These incoming columns may always be taken on the retained side. Their exterior terms have old degree two, so they cannot hit a selected row of old degree one. Even for a retained target column in an inclusion, substitution at a common matching only rescales a row of that same old degree. In the connecting case there is no shared matching to substitute. This yields $b\le 2M$.

For C1 and C2, two vertices at segment degree zero occur only together with their edge, whose boundary removes one. The exterior terms have old degree one and do not hit a selected vertex. Thus $b\le M$. For C3 the proper restrictions of $(241)^{m+1}$ are free modules on the within-block cells of segment degree zero and at most one between-block edge type of degree one per matching. The mixed columns contribute exactly the same degrees as their corresponding generators. In the degree sum difference only the degree-one incoming boundary columns survive. A common target incoming column is redundant since
$$
(0,d_Tf(s'))=p^a(d_Ss',0)-(p^a d_Ss',-f(d_Ss')).
$$
This identity is at chain level and uses the mixed relations in the receiving degree. It is valid even if a deletion lands outside the relative set. Thus $\Delta\le M$, giving affineness from $M-1$ since $M\ge1$.

### Summation and recovery, uniform.tex 198–208

In A and B the step $k\mapsto k+3$ adds two segments, and in C it adds one. The estimates above give a constant three-step increment on each residue for $k\ge 3M+1$. To prove the constants equal, compare the three terms at $3q,3q+1,3q+2$ with the common interiors in `exterior.tex` 138–153. In A and B these contain $2q$ ordinary segments. In C they begin at color 4 after skipping $1,0,2$ vertices, respectively. For fixed $p,a,e$, inclusion into the full complexes differs by bounded chain length even for the mixed complex, because the map only uses exterior coordinates and the two outer complexes differ by boundedly many cells. The long exact sequence bounds the differences in each homology length. Different eventual slopes in $q$ would contradict this. The same reasoning treats reflections. For coefficient map groups the recursion $u_i=b_i+a_{i-1}-c_i-u_{i-1}$ with $u_{-1}=0$ transfers the bound. The normalized lower degree follows from the terminal potential and the absence of size-zero homology where that potential is one, also for the mixed complex by exactness.

For any terminal family weight series $W$ put $L=(1-x)(1-x^3)$. The coefficient of $x^n$ in $LW$ is the difference between three-step increments starting at $n-3$ and $n-4$. Hence if the common increment begins at $K$, then $\deg_x LW\le K+3$, here $3M+4$. Write $S=x+x^2,D=1-x-x^3,Q=L^3D$. The first-return series is $tR/Q$ by multiplying $2x^2 S/L,x^3/D,x(1+2xS/L),xt(xS/L)$. The potential changes by one precisely on returns after accounting for the length translation. Summing the two orientations makes a single factor $D^{-1}$ valid even though the one-step loop reverses orientation.

Expanding the series without returns, the multipliers in $QN$ of $LW_A, L(W_{B,+}+W_{B,-}), L(W_{C,+}+W_{C,-})$ are respectively
$$
xL^2D,\qquad x^6SL,\qquad x^6S(L+2xS).
$$
All have degree twelve. The other positive-length contributions from isolated states have degree at most fifteen. Removing the artificial constant term leaves the extra contribution $tR w_{J_7}$, of degree at most sixteen. Therefore $\deg_x P'\le\max(16,K+15)=3M+16$.

The ordinary coefficient length determines the cyclic counts through the universal coefficient sequence, with the adjacent-degree factor $1+t$. The mixed calculation gives the integral map counts by another such factor. Division by $1+t$ cannot enlarge the $x$-degree, because each coefficient is an exact polynomial multiple in $t$. The rational ranks satisfy the field bound. Since the denominator has constant $x$-term one, the first $3M+16$ positive lengths determine every numerator and detect all nonzero elementary divisor series. The integral groups suffice also for ordinary coefficient map lengths, which follow from homology lengths of the two spaces and the pair by the recursion above. When referring to recoverability of the auxiliary mixed series, the exponent $e$ should retain its meaning in `effective.tex` as a bound on the primary torsion of actual targets. The affine bound itself needs no such restriction.

### Orders and simultaneous annihilator, uniform.tex 215–348

For $C/p^a C$ the newly added columns have precisely the generator degrees, so $\Delta$ is the original relation degree sum and is at most $N$. The differences of successive lengths count rank plus the number of cyclic factors of order at least $p^a$. At each fixed degree the limit is the free rank. Taking second differences commutes with this pointwise limit. Exact cyclic counts and free rank are affine from $N-1$, with nonnegative integer slopes. Any one nonzero there is positive at $N$, proving finiteness and giving the asserted decomposition by the structure theorem for finitely generated abelian groups.

For $m\ge1$, the snake argument with multiplication by $u$ gives the printed quotient of $\ker A(0,1)$ by $L_m$. Projection to a full-rank minor of an integral basis of $L_m$ embeds the torsion in the cokernel of that minor, since a torsion representative belongs to the rational span of $L_m$. If an integer kills torsion in $C_m$, multiplying it by $e_m$ kills torsion in $C_{m-1}$. The additional $e_0$ is harmless. The lifted bases for the $L_m$ give a basis for $K_d$ by the split exact sequences with kernel $uK_{m-1}$. Their selected coordinate matrix is triangular in increasing $u$-exponent and has determinant of absolute value $\prod e_m$. Stacking the independent rows of $B_d$ and this coordinate projection gives a nonzero determinant because the projection is injective on the rational kernel. Expansion along the coordinate rows gives an actual maximal minor. Completing a basis of the primitive kernel proves the stated product formula, and projecting the rational image proves that the other factor is divisible by $|\operatorname{Tor} C_d|$. Empty minors and rank zero obey the same conventions. The determinant bound follows from the product of column absolute sums. The decomposition for $m\ge N-1$ transfers annihilation at $N$ to all later degrees.

The maximum raw counts at segment degrees zero and one are $(8,13),(10,15),(6,12)$ in A, B and C. Thus $25M$ generators, $20M$ extension-map columns and $25M$ boundary columns suffice over all chain degrees of any fixed choice. The isolated states have at most five cells. The largest map relation uses the filling in C and its three extra path edges, with five terms including the original generator. Incoming boundaries use at most three old terms and $|\sigma|\le\lfloor\log_2 M\rfloor$ exterior deletions. All three homologies embed in chains modulo incoming boundaries. The three integral map groups embed by exactness in these homologies. Direct sums preserve the bound, and $\sum N\le70M$, $\max N\le45M$ give the logarithmic estimate after multiplication over the boundedly many choices.

Finally, in the example $H^tH=rI$ gives $t_i=r^i x_0$, whence $u^r x_0=r^{r^2}v^r x_0=0$. Evaluation as printed respects both relations on $ux_0$ and every endpoint relation. The resulting image of $v^r x_0$ is one modulo $r^{r^2}$, proving exact order. This is a primary order since $r$ is a power of two. The example concerns abstract presentations only.

### Independent finite check

Run `python3 -B check_base.py`. It constructs cells and their maps directly, checks differentials, labels, compositions, integral unit pivots, coverage, affine counts, inclusions of all masks and the table above. It passed 360 family, residue, segment and mask cases with $0\le m\le4$, including auxiliary indices. The comparison uses maps into the next two segment degrees. These computations are checks on the formulas, not a substitute for the general arguments.

## Part II. Independent challenge to the shorter cutoff

I read the specified `further.md` only after completing Part I. All line references here are to that note. I did not inspect its accompanying script.

**Verdict.** I find the proposed bound
$$
\max\{16,\lfloor 3M/2\rfloor+14\}
$$
valid for the six series in question, including the auxiliary mixed lengths used in the proof. I found no counterexample, including the small exteriors and the artificial segment degrees. The one omitted explanation worth making explicit is why the rational free-rank series also inherits the *new* bound when the preceding field theorem still states a larger one. A one-line argument is given below. Part III gives an optional, slightly shorter cutoff with a separate proof.

### Lines 3–21. Which relations can actually be omitted

At each fixed total chain degree take presentations of the two chain modules, before imposing incoming boundaries. Their lifts into the presentation of the mixed quotient exist because all generators and image elements are homogeneous, and a lift can be replaced by its homogeneous component of the correct degree. One mixed relation per source generator and one per target generator cancels precisely their degree sum. This remains true if one of the chain modules is zero.

When $y'=f(x')$ is a common chain generator of the next chain degree, the note's relation for $(0,d_Q y')$ holds in the direct sum of chain modules. For arbitrary lifts it is an equality modulo the two sets of chain relations. The source-boundary column and mixed columns alone, modulo those relations, suffice. This works for projection because any deletion landing in the smaller exterior is sent to zero. The degree-one relation of a common target list is itself a consequence of the identical source relation and mixed columns with exact identity lifts. The latter proof uses no target incoming columns, so there is no circularity. Deleting the target boundaries first and the target relations second is sound. For counting $b$, elimination of a common target generator and its mixed pivot removes a row and a column of the same degree.

In the connecting map the target is signed and suspended. A target matching might have an old chain degree different from a source matching of the same size. However, **the matching sets are disjoint**, which is the exact reason that neither $b$ nor $c$ acquires a second contribution by duplication in that case. The argument would require revision for an arbitrary map with overlapping matchings and nonidentity lifts.

### Lines 23–43. Acyclic quotients, including the exceptional ends

In A, at mask 3 the pairs $(a_i,v_i)$ exhaust the restriction. At mask 7, differences and the last element of the $a_i$ give the $\alpha_i$ and $\mu$, and the added $d r_i$ then have distinct unit coordinates at $\beta_i$ for $i\ge1$. They leave $\beta_0$ precisely in residue two. Both shifts on $a_i$ follow by expanding their sums, including $v\mu=\mu-\alpha_{p+1}$. Both shifts on $r_i$ are the ordinary index shifts.

In B, the extra $r_R,d r_R$ have pivots $r_R,R_3$. Only in residue one is the extra pair $r_1,d r_1$ needed, and only then is its $\beta_1$ coordinate unused by the $f_i$. The added $r_1$ is also independent of the $h_i$ because these start their sums at two in that residue. The differential of $h_i$ is $a_i-f_i$, even at $i=l$. Thus after an integral change of basis these are actual disks and give degreewise primitive sublattices.

The two potentially problematic maps are $v r_R$ and $u r_1$. In the longer complex $p+1>l$, so $h_{p+1}-h_p=r_{p+1}$ is defined even if the old $p=l$. In residue one the longer complex has $p+1\ge2$, so $h_2-h_1=r_2$ also exists at the shortest index. No old degree-two cells survive. The removals persist under every enlargement of mask and hence under all exterior deletions, including those changing side in the connecting map. The size filtration and the short exact sequence for the mixed complex give the claimed homology isomorphism. Compatibility with the vertical column operation is unnecessary, since the state decomposition is performed before these replacements.

### Lines 45–64. Quotient positions and generator degrees

I checked every table entry against the original lists. For clarity, the following table gives the offsets of the two list lengths from $m$ in each family and residue. The first and second positions concern old degrees zero and one. A dash denotes no list in any degree and 0 means a list of length $m$, empty only initially.

| Family and residue | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| A0 | 1– | 1– | 1– | –– | 1– | 10 | 11 | –1 |
| A1 | 1– | 1– | 2– | –– | 1– | 11 | 22 | –2 |
| A2 | 1– | 1– | 1– | –– | 1– | 11 | 11 | –2 |
| B0 | 1– | –– | 10 | –1 | 11 | –1 | –1 | –1 |
| B1 | 1– | –– | 11 | –2 | 11 | –2 | –2 | –2 |
| B2 | 1– | –– | 11 | –2 | 11 | –1 | –2 | –2 |

For A the last position $\nu$ moves to the previous last position via $v\nu=\gamma_{p+1}$. In residue two at mask 7, $u\beta_0=\beta_1$ becomes $\gamma_1$ since $\alpha_1$ and $d r_1$ vanish there. At mask 5 the $\beta$-list itself supplies the next position. In B, at mask 3 the right action on $R_3$ becomes $\beta_{p+1}$, and at mask 6 the left action on a present $\beta_l$ is $\gamma_{l+1}$. At masks 5 and 7, $u\gamma_1=\gamma_2-\alpha_1$ becomes $\gamma_2$ in residue one. Mask 7 in residue two gives $u\beta_0=\gamma_1$. These checks include the cases $m=0$ with one or no ordinary entries. The other positions follow from ordinary index shifts.

The list of length $m+2$ is the positive-degree ideal $(u,v)$ with degrees lowered by one. A relation $av+bu=0$ forces $u\mid a$ by reduction modulo $u$, then $(a,b)$ is a multiple of $(u,-v)$. This proves the presentation integrally. Lists of lengths $m,m+1$ are the free modules generated in degrees one and zero. In residue zero incoming boundaries are the only possible degree-one columns contributing to $c$ after the mixed cancellations. In residues one and two only the list relations can contribute. At a fixed total chain degree the table permits at most one such column per matching after the omissions above. In particular A1 at mask 6 has two length-$m+2$ lists but they occur at **different** total chain degrees. This proves $c\le M$. Both adjacent chain quotients satisfy the same estimate, and the chain-length correction is affine. The resulting homology lengths are affine from $M-1$.

### Lines 66–86. Path components and the artificial zeroth degree

Removing the no-join part first is essential. After this step the old complexes at all remaining masks are induced forests. Sending vertices to their components and edges to zero is a natural chain projection. Its kernel is integrally split in each degree and acyclic over any coefficient ring, since the edges of a forest give a basis for the subgroup of vertex chains with sum zero on each component. It commutes with both shifts and with all enlargements of mask after assigning zero at a discarded full mask. The exterior filtration and mixed short exact sequence transfer this equivalence.

For one allowed color every new period contributes a single occurrence. For two colors each length-three period contains two selected vertices. Appending three positions adds exactly one run start, counted by a selected vertex preceded by the omitted color. Prepending three positions adds exactly one run end by the reversed argument. This proves the positional rule even if a run is extended at the end. The first words $4,12,241$ give the specified sets of masks, including two distinct runs at mask 3 for $241$ and no runs at missing singleton colors.

For $k_0=3$, write the word as $(241)^n$, $n\ge1$. At mask 3 the first run is the first 2, intermediate runs are $1,2$ crossing a block boundary, and the last run is the final 1. The $j$-th 2 goes to run $j$, and the $j$-th 1 to run $j+1$. These give multiplication by $v,u$, respectively, from a free module generated in degree one to one generated in degree zero. At masks 5 and 6 the two colors stay in their own block and the index is unchanged. The virtual zeroth degree therefore has one entry at mask 3 only. All maps of free chain modules extend. Any two compositions agreeing in positive degrees agree in degree zero because multiplication by $u$ is injective in a free target. This is a statement about the integral chain modules before forming $Y$. It makes no assertion of injectivity on homology or after the mixed quotient. The isolated state $C_0$ is unaffected.

A proper matching now has exactly one old homological position if its allowed mask is nonempty. At a given total chain degree its free generator may contribute to $b$, or the incoming boundary of that generator may contribute to $c$, but it cannot do both. This remains true after the suspension because matching sets are disjoint there. The full-mask empty matching is absent. Thus $b+c\le M-1$ and both are nonnegative. If $c\le1$, the second affine index is zero. If $c\ge2$, then $2\min(b,c-1)\le b+c-1\le M-2$. This proves the stated $H$ for all $M$, including $M=1$.

### Lines 88–94. Endpoints, denominator and the free rank

The arithmetic at the first few exterior sizes is as follows.

| $M$ | A, B start in $m$ | C start in $n$ | $K$ | Stated degree bound |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 1 | 16 |
| 2 | 1 | 0 | 2 | 17 |
| 3 | 2 | 0 | 3 | 18 |
| 4 | 3 | 1 | 5 | 20 |
| 5 | 4 | 1 | 6 | 21 |

For even $M=2h\ge2$, $K=3h-1$, and for odd $M=2h+1\ge3$, $K=3h$. In both cases $3H+1=3h-2$. For $M=1$ there are no proper masks and the isolated path state causes no exception. The common-interior argument applies to the original models, which have the same lengths as the reduced ones at all actual indices. The degree cost is exactly the upper estimate $K+3+12$ from Part I together with the isolated correction of degree at most sixteen.

**Suggested clarification.** To pass from the new single-coefficient estimate to the rational field estimate without using the old, weaker bound, fix a prime and use
$$
F_{\mathbb Q}=\lim_{a\to\infty}(F_a-F_{a-1})
$$
coefficientwise in each of the two absolute and the relative series. Indeed, for every fixed length and size, the two adjacent torsion contributions vanish from this difference eventually. Multiplication by the fixed polynomial $Q-tR$ commutes with coefficientwise limits, so the rational numerator satisfies the same uniform degree bound. The exact-sequence recursion gives map ranks. Alternatively one can choose a prime outside the already established finite set of torsion primes. This resolves the only place where relying silently on the old numerical field estimate could produce a weaker conclusion. The subsequent coefficient extractions and divisions by $1+t$ are exactly those checked in Part I.

### Further finite checks

The following checks were written independently of the tests referenced by the note. All run with the Python standard library and with assertions enabled.

* `python3 -B check_refinement.py` passed 576 refined quotient cases, 13,696 cellwise inclusion checks, 5,292 presentation counts and the cutoff arithmetic for $1\le M\le10{,}000$.
* `python3 -B check_mixed.py` compared its integer elimination with direct enumeration in 180 finite groups, then checked 1,472 two-term examples with nontrivial cyclic groups and varying exponents. It compared raw and reduced mixed lengths in 1,134 cases and computed 2,907 refined mixed complexes with 756 checks of vanishing second differences. It uses the negative differential in the suspended target and directly compares lengths with and without the common target incoming columns for inclusion and projection. The 14 nested exterior pairs include the empty graph, repeated joins to a single boundary vertex, joins sharing an exterior endpoint, disjoint joins, internal edges, equal attachments and a smaller attachment with no edges.
* The finite cases check the signs, counts and transitions. The proof of the bound for arbitrary attachments rests on the preceding arguments.

## Part III. Optional improvement by shifting the list degree

The same reasoning gives the slightly smaller bound
$$
\boxed{\max\{16,3\lfloor M/2\rfloor+13\}}.
$$
This is an independent upper bound. I make no claim of optimality.

**Uniform free lists.** For A and B, use segment degree $n=m$ in residue zero and $n=m+1$ in residues one and two. For actual states $n=\lceil 2k/3\rceil$. Every nonempty type of list now has length $n$ or $n+1$ by the table above. These are the degree components of $R(-1)$ or $R$, where $R=\mathbb Z[u,v]$. In the last two residues we initially have only the positive-degree parts of those modules.

**Extension through the artificial zeroth degree.** A homogeneous degree-zero map on positive-degree parts of finite direct sums of $R$ and $R(-1)$ extends uniquely to the full free modules. On $R(-1)$ there is nothing to add. On the positive-degree part $(u,v)$ of $R$, let $a,b$ be the images of $u,v$ in a free target $G$. They satisfy $va=ub$. Since $v$ acts injectively on $G/uG$, there is a degree-zero $z$ with $a=uz$. Then $b=vz$ by injectivity of $u$, so set $1\mapsto z$. This proves existence and uniqueness. Uniqueness also gives compatibility with compositions. In particular the differentials, inclusion, projection and signed connecting map extend, with all their identities. The common copies remain identical. Construct the mixed complex from these free chain modules after extension. At every positive degree it is exactly the required one.

**Counting.** All chain modules are free in this indexing. Only incoming boundaries of degree-one generators contribute to $c$ after mixed cancellation. At most one such column per matching occurs in a fixed chain degree, by the common-copy omission for inclusion and projection and disjointness for the connecting map. At the empty matching the only surviving list in A or B is of old degree one and has length $n+1$ in **every** residue. Its generator has degree zero. Consequently $c\le M-1$, giving affine homology lengths from $n=\max(0,M-2)$ in A and B. This argument uses no nontrivial estimate on $b$ in those families.

**Conversion.** Leave C unchanged, so $H=\max(0,\lfloor(M-2)/2\rfloor)$. Put
$$
K=3H+1=\max(1,3\lfloor M/2\rfloor-2).
$$
For $M\ge2$ put $h=\lfloor M/2\rfloor$. Then $\lceil 2K/3\rceil=2h-1\ge M-2$. For $M=1$ the A and B threshold is zero and C has no proper copies. Thus the three families have common three-step increments on each family from $K$. The degree bound is $\max(16,K+15)=\max(16,3\lfloor M/2\rfloor+13)$. The rational and integral extractions just established preserve it.

For a finite cross-check, `python3 -B check_reindex.py` verified 38 maps out of the truncated free summands, including the old differentials and the mask inclusions, and checked the threshold arithmetic through $M=100{,}000$. The same 14 nested exterior pairs passed 756 second-difference checks at the new starts and 126 mixed common-increment checks across the three residues.
