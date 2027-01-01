# Independent referee report on fixed exteriors

## Verdict

I accept the mathematical conclusions of the theorem and corollary in `exterior.tex`, conditional on the eight labelled chain transitions. One sentence in the chain proof is false under the paper's grading convention. The repair is local and does not change any conclusion. In particular, the common denominator works for the six indicated statistics over every field and, with composition lengths, over every $\mathbb Z/p^a$. The two torsion conclusions hold for absolute and relative homology. The stated degree estimates are conservative.

I used the supplied state definitions, conventions and return calculation. No geometric realization, desuspension, splitting of the map on integral homology or lower bound on the grid length is necessary here.

## Required correction

**Lines 51–54.** Keep the Koszul sign for a homogeneous map. Replace the assertion about translations with the following sentence.

> Under our unsigned translation convention, the identity on the underlying generators gives a natural chain isomorphism $E(C[r])\cong E(C)[r]$, since the exterior differential depends only on the size of the exterior matching.

In `chains.tex` 22–24 a shift leaves the differential matrix unchanged. Take $C=J_0$, one exterior edge $e$, a generator $z$ and $r=1$. Both complexes have $d(ez)=z$. Multiplication by $(-1)^{r|\sigma|}$ fixes $z$ and negates $ez$, so is not a chain map over the integers. This example also applies to an exterior edge internal to $H$.

## Reconstruction of the proof

**Lines 3–33 and 37–56.** Use a common ordering of the exterior edges, preceding a grid orientation. A basis vector is exactly a compatible pair of matchings. Deleting an exterior edge enlarges the allowed grid level. This proves the total complex formula even at $n=1$. For the relative functor the basis consists of the pairs whose exterior matching is absent from the smaller attachment. Any deletion landing in the smaller attachment is zero. In particular the relative complex is degreewise free over the integers. This description proves preservation of sums and intersections of based subcomplexes, including preservation of the particular gluing sequences used later. I would write “sums and intersections of subcomplexes spanned by basis subsets” in place of “unions” to make the algebra unambiguous.

For a degree-$p$ labelled map, the two horizontal coefficients in the graded commutator agree before the subtraction, since $p|\sigma|=p+p(|\sigma|-1)$. The vertical terms give exactly the lift of the old commutator. Thus one obtains the maps and the inverse homotopies simultaneously for both attachments, their inclusion and the quotient. The integral equivalence survives coefficient change by tensoring the maps and homotopies. No flatness is required. Computability over an arbitrary field reduces to arithmetic over its prime subfield, since the matrices have integral entries.

**Lines 60–94.** Write $X_i=H_i(V)$, let $f_i$ be the map into the prefix, and set $g_i=(f_i,-a_i)$. The extended chain sequence of the intersection, direct sum and union is exact on each basis pair. Its homology sequence gives
$$
0\longrightarrow\operatorname{coker}g_i\longrightarrow
 H_i(P_0\cup B)\longrightarrow\ker g_{i-1}\longrightarrow0.
$$
Here $\ker g_i=K_i\cap\ker a_i$. Also $(0,b_i y)\in\operatorname{im}g_i$ exactly when $b_i y\in a_i K_i$. This gives both formulas, also over finite local rings, without a splitting. For a fixed repeated segment the update is a monotone self-map on submodules. Once an iterate equals its predecessor every subsequent one is identical. Each strict increase adds at least one unit of length. This applies separately in every degree. An input vertex has at most $M$ total generators, or total length $aM$ over the local ring, so the indicated stabilization bound holds.

**Lines 96–128.** The initial inclusions are valid in all residues.

* In family A, the zero residue starts with no kernel. The residue-two filling maps to the identical output filling. For residue one, replacing the initial label 2 by 0 respects all differentials and decreases the label. The induced map fixes the outlet. This puts the initial kernel inside the output kernel of a single ordinary segment and hence in its own update. The final piece consists of the last vertex and the two end fillings.
* In family B the ordinary segment is entered from the right. The proposed map respects the masks since $1\cup2=3$ in bit notation, and $d(\beta_i-\alpha_i)=v_{i-1}$. The boundary of the image of the relation is $\gamma_i-\beta_i+\alpha_i$, as required. The exceptional $\gamma_1$ in residue one occurs only in the final piece. Even at $p=l$ the two end pieces meet in precisely one vertex.
* In family C put the full filling at the first vertex. The old filling plus the three consecutive oriented edges bounds the output vertex. The mask 7 permits all three terms. The argument is valid for every starting color and its reflection. The separate state $C_0$ has no bearing on stabilization.

**Lines 130–150.** For $k=3m,3m+1,3m+2$, the numbers of ordinary segments in both A and B are respectively $2m,2m,2m+1$. In C, for $k\ge1$, the number of complete periods is $\lfloor(k-1)/3\rfloor$. The end pieces are fixed within each residue. One may trim to a common based interior of A or B in each triple. For C one deletes the filling and trims at most a bounded number of end edges and vertices to align the periodic words. After extension the relative chain length of either trimmed pair stays bounded independently of $m$. The long exact sequence therefore bounds the difference in each homology length. Distinct eventual increments would force a difference growing linearly in $m$, a contradiction. Reflection needs its own weights when the attachment lacks symmetry.

The image length formula follows from
$$
c'_i=b'_i-u_i+a'_{i-1}-u_{i-1}.
$$
The homology groups below degree zero are zero. Induction from $u_{-1}=0$ preserves the same uniform threshold for the increments. Subtraction gives the kernel and cokernel lengths.

**Lines 154–166.** With $a(W)=1$, the original degree-zero generators already bound using old cells, and an exterior matching of positive size cannot introduce a degree-zero generator. A relative extension omits the empty exterior matching. These arguments also work over the integers. When $a(W)=0$, all normalized cells have nonnegative degree. If $m_*$ is the maximum exterior matching size, the normalized exponents in each weight are at most $m_*+2$. Telescoping the shifts gives the excess as the number of returns plus the exponent of the terminal weight. This proves the vanishing in negative excess, including for the integral groups used in the corollary.

If $w_{k+3}-w_k$ is constant for $k\ge K$, the coefficient of $x^d$ in $L W$ equals
$$
(w_d-w_{d-3})-(w_{d-1}-w_{d-4})
$$
and vanishes for $d\ge K+4$. Thus $\deg_x LW\le K+3$. This proves the bound in the manuscript with $K=3B_*+3$.

**Lines 167–191.** The one-step loop at a J-state swaps the orientations. The three-step loop preserves them. If $Y_\pm$ are the two actual continuations from $J_\pm$, they satisfy
$$
Y_\pm=U_\pm+xY_\mp+x^3Y_\pm.
$$
Only their sum is needed, since the A exit supplies equal multiplicities. Consequently no second denominator for the orientation difference enters. In the B family the exit contributes both C orientations whereas the direct G exit preserves the orientation. This verifies all terms of the displayed no-return expression. The first-return factor computed independently is
$$
(2x^2s)\frac{x^3}{1-x-x^3}x(1+2xs)(xtc)=tR/Q.
$$
After any complete returns the remaining path starts at the same $J_7$. Its formal length-zero weight is $w_{J_7}$, which need not be 1. Removing exactly that coefficient gives $QN-(Q-tR)w_{J_7}$.

To audit the degree estimate, write $D=1-x-x^3$, $S=x+x^2$ and $W=\widehat W/L$. The following table lists the polynomial multiplier of each family numerator in $QN$, ignoring integer multiplicities.

| Occurrence | Multiplier | Degree |
|---|---|---:|
| A stop | $xL^2D$ | 12 |
| B stop or direct C stop | $x^6SL$ | 12 |
| C stop through a B exit | $x^7 S^2$ | 11 |

The other terms in $QN$ have degree at most 15. The subtracted term has degree at most 16. Thus $3B_*+18$ is valid. In the manuscript's table-free proof, “from $xQW_A$” can be read as an example of the maximum. It is not unique. The preceding finite threshold and these polynomial products are also an explicit algorithm for the numerator.

**Lines 194–223.** The universal coefficient theorem applies to finite free augmented chains and their relative quotients. For a prime $p$, an integral cyclic summand $\mathbb Z/p^e$ contributes $\min(a,e)$ to the mod-$p^a$ lengths in its own degree and one degree higher. A free summand contributes $a$ only in its own degree. There is no lost contribution at excess $-1$ by the integral vanishing above. Hence the first difference minus rational rank is precisely $(1+t)T_a$. Each coefficient at fixed $n$ has finite $t$-support. Evaluating at $-1$ coefficientwise proves divisibility of the finite polynomial after clearing the common denominator in $\mathbb Z[x,t]$. The monic divisor $1+t$ introduces no denominators and does not increase the $x$-degree. Subtracting consecutive tails gives the exact exponent series, with the additional bound $3(a+1)M+18$ from the original estimates.

For the prime detection claim, the mod-$p$ minus rational series is coefficientwise nonnegative and detects exactly the presence of $p$-torsion somewhere at a given length. Its order in $x$ agrees with the order of its numerator because the denominator has constant term 1. This proves the claimed finite testing range. The corollary does not by itself bound integral torsion exponents independently of the length, or identify integral kernels and cokernels of maps.

## Optional stronger degree bounds

Write $a=1$ for field coefficients and $b=aM$. The first improvement needs only a change of constants. The next two are independent refinements of the path and segment arguments. I would keep the original proof if brevity takes priority.

### A two-unit saving at no cost

The number of ordinary A or B segments is exactly $\lfloor 2k/3\rfloor$. For C the number of complete periods at $k\ge1$ is $\lfloor(k-1)/3\rfloor$. Thus $K=3b+1$ already works simultaneously. This proves $\deg_x P'\le 3b+16$.

### A shorter stabilization proof for C

Fix an orientation and a homology degree $i$. Let $E$ denote any of the three extension functors. Put $V_c=EJ_c$, $U=EJ_7$ and $W_{dc}=EJ_{d\cup c}$ for the incoming oriented pair $d\to c$. For $t\ge0$, define $K_t(c)$ at the final vertex of the unique length-$t$ path ending in color $c$, with the full filling at the first vertex. Here length counts edges. The initial kernel is
$$
K_0(c)=\operatorname{im}(H_i(U)\to H_i(V_c)).
$$
The path with a new edge, modulo the old path and new vertex, has complex $W_{dc}[1]$. Writing $f,g$ for the maps on homology from $W_{dc}$ to $V_d,V_c$, the connecting map of that pair gives
$$
K_{t+1}(c)=g(f^{-1}K_t(d)).
$$
Since $U\subseteq W_{dc}$, the three initial kernels are included in their first updates. The three-component sequence therefore increases. All $K_t(c)$ lie in $\operatorname{im}g$. The quotient of this image by $K_0(c)$ is a quotient of a submodule of $H_i(W_{dc}/U)$. The matching basis of $W_{dc}/U$ uses one joining edge in the unique row outside $d\cup c$. The three incoming pairs count disjoint sets of such matchings.

Let $M_r$ count the exterior matchings in the larger attachment using exactly $r$ joining edges. The total length of possible increases is at most $aM_1$ in each degree. Once the entire triple stays unchanged, it is fixed. Thus the three-step increment is constant for $k\ge aM_1+1$. It is the sum of the three one-edge increments, independent of the starting color. Since $M_1\le M-1$, the threshold for C is at most $b$. Together with the unmodified A and B argument this yields
$$
\deg_x P'\le 15+\lceil 3b/2\rceil .
$$

### A further bound from the endpoint maps

The proof here is longer. It records how a nonstationary update can use the shared edge of a segment.

For an ordinary A or B segment let $V=EJ_0$, $X=H_i(V)$, and $Y$ be the homology of the extended segment in degree $i$. Write $f,g:X\to Y$ for the input and output maps and $K_{s+1}=g^{-1}(fK_s)$. Let $W=EJ_{\operatorname{mask}(\alpha)}$ and $U=EJ_7$. Set
$$
J=\operatorname{im}f\cap\operatorname{im}g,\qquad
D=\operatorname{im}\big(H_i(W)\longrightarrow X\xrightarrow{f}Y\big).
$$
The map defining $D$ is unchanged with $g$ in place of $f$, since the connecting edge supplies a homotopy. In particular every $y\in D$ has one preimage $z$ satisfying $fz=gz=y$.

Split off the two endpoint subcomplexes $P,P'$, each consisting of its vertex and its private filling among $\beta,\gamma$. Their sum is direct. In the segment modulo $P\oplus P'$ the only remaining cells are $\alpha,r$ with $dr=\alpha$. The copies of $U$ on these two cells form a contractible subcomplex. The quotient is $(W/U)[1]$. The long exact sequence for the segment relative to $P\oplus P'$ consequently gives a surjection
$$
H_i(W/U)\longrightarrow
 \operatorname{im}(H_i(P)\to Y)\cap\operatorname{im}(H_i(P')\to Y).
$$
Explicitly, take the connecting map, project to the first summand and map to $Y$. Every common image has two lifts whose signed difference is in the kernel, proving surjectivity. The image of $H_i(W)$ under this construction is precisely $D$, by taking a cycle on $\alpha$. The intersection on the right contains $J$. Therefore
$$
q:=\operatorname{length}(J/D)\le\operatorname{length} H_{i-1}(U).
$$

For $s\ge1$ put $L_s=gK_s\subseteq J$. Then $K_s=g^{-1}L_s$. Suppose $L_{s+1}\subseteq L_s+D$. For $x\in K_{s+2}$ choose $y\in K_{s+1}$ with $gx=fy$. Write $gy=l+d$ with $l\in L_s,d\in D$ and choose $z$ with $fz=gz=d$. Now $y-z\in K_s$, and $d=gy-l\in L_{s+1}\subseteq fK_s$. Hence $gx=f(y-z)+d\in fK_s$. This proves $K_{s+2}=K_{s+1}$. The images of $L_s$ modulo $D$ can grow strictly at most $q$ times. Allowing the first and last updates, the number of strict kernel updates is at most $q+2$. It is also at most $\operatorname{length}X$. The chain groups of $V$ in degree $i$ and $U$ in degree $i-1$ count disjoint matching sets. Thus
$$
\operatorname{length}X+q\le b,\qquad
\#\{\text{strict updates}\}\le d_*:=\left\lfloor\frac{b+2}{2}\right\rfloor.
$$
This reasoning works in each degree and for the relative functor as well. It gives the A and B threshold $\lceil3d_*/2\rceil$. With the preceding C threshold at most $b$, a simple uniform degree bound is $b+16$.

One may obtain a still smaller C threshold as follows. For a color $c$, let $I_c,O_c$ be the incoming and outgoing images of the two edge complexes on $H_i(V_c)$. Each $K_t(c)$ lies in $I_c$. Its next effect depends only on $K_t(c)\cap O_c$. These intersections also form a monotone autonomous three-component sequence. Modulo $K_0(c)$, their length is at most that of $H_{i+1}(V_c/(W_{\rm in}+W_{\rm out}))$. Indeed $W_{\rm in}\cap W_{\rm out}=U$ on the matching basis. In $V_c/U$ the two edge subcomplexes modulo $U$ have direct sum, so any common image in homology is obtained by projecting the boundary from the quotient by this sum. The map $H_i(V_c)/K_0(c)\to H_i(V_c/U)$ is injective. The quotient basis here has exactly two joining edges avoiding $c$, and the three colors count disjoint sets. Thus the intersection sequence stabilizes by $aM_2$ and the original kernels by $aM_2+1$. Combining the two bounds gives
$$
\min(aM_1,aM_2+1)\le\lfloor b/2\rfloor
$$
since the empty exterior matching is in neither set. The path threshold in vertex count is consequently at most $d_*$. The combined estimate is
$$
\boxed{\deg_x P'\le
15+\left\lceil \frac32\left\lfloor\frac{aM+2}{2}\right\rfloor\right\rceil.}
$$
The same field bound transfers to the prime-detection corollary. For the exact exponent series use $a+1$ in the bound because two consecutive tail series are subtracted. None of these refinements is needed for the original theorem.

## Independent computation

The accompanying Python program uses only the standard library. Its log records five finite tests. It enumerates actual graph matchings for the short lengths, separately constructs terminal states according to the given transitions, and computes integer Smith factors of the corresponding boundary matrices. The state calculation retains the shift and reflection of each summand. It does not use the increment algorithm to generate the test data. As a check on its sparse Smith implementation the script also compares 100 fixed-seed matrices against the gcds of all minors.

The coefficient tests use $\mathbb Q,\mathbb F_2,\mathbb F_3,\mathbb F_5,\mathbb Z/9,\mathbb Z/27$. A nonzero Smith entry $z$ contributes $a-\min(a,v_p(z))$ to the image length over $\mathbb Z/p^a$. The integral torsion of $H_i$ is exactly the torsion of $\operatorname{coker}d_{i+1}$, because the quotient by $H_i$ is free. For an inclusion $A\subseteq B$, the code independently computes image length as
$$
\ell Z_i(A)-\ell\operatorname{im}d_{i+1}^B
 +\ell\operatorname{im}d_{i+1}^{B/A}.
$$
This follows by projecting $\operatorname{im}d_{i+1}^B$ to $B/A$. Its kernel is $Z_i(A)\cap\operatorname{im}d_{i+1}^B$. The results agree with the long exact sequence and the predicted prime-power first differences.

Number exterior vertices from 0. Write $f_r$ for the edge from row $r$ to exterior vertex $r$, with rows numbered $0,1,2$. For $P_3$ use the path $0\!-\!1\!-\!2$.

| Smaller attachment | Larger attachment | $M$ | Direct check through $n$ | Terminal check through $n$ |
|---|---|---:|---:|---:|
| $K_6,f_0$ | $K_7,f_0,f_1,f_2$ | 548 | 3 | 24 |
| $K_6$, no joins | $K_7$, no joins | 232 | 2 | 24 |
| $P_3,f_0$ | $K_7,f_0,f_1,f_2$ | 548 | 3 | 18 |
| $P_3,f_0$ | $P_3,f_0,f_1,(2,0)$ | 10 | 4 | 128 |
| $P_3,f_0$ | $P_3,f_0,f_1,f_2$ | 12 | 4 | 48 |

All direct and terminal results agreed in the overlapping ranges. In every test, the largest observed nonzero $x$-degree after multiplication by $Q-tR$, taking the maximum over statistics, was 16. This is a finite observation. In the last test the target is literally the grid with one additional column, and the answer matched the shifted bare series through 48. For the no-join $K_7$ case the order-three factors matched the bare grid multiplicities shifted by two degrees through 24.

For the first pair at $n=1,j=2$, the coefficient dependence is visible in the image.

| Coefficients | Source | Target | Relative | Image | Kernel | Cokernel |
|---|---:|---:|---:|---:|---:|---:|
| $\mathbb Q$ | 16 | 2 | 2 | 0 | 16 | 2 |
| $\mathbb F_3$ | 16 | 3 | 2 | 1 | 15 | 2 |
| $\mathbb Z/9$ | 32 | 5 | 4 | 1 | 31 | 4 |
| $\mathbb Z/27$ | 48 | 7 | 6 | 1 | 47 | 6 |

For the third pair at each of $n=1,2,3$ the target and the relative pair each have a single order-three factor at $j=2$. At $n=3$ the raw target has 46,736 matching generators and the quotient has 46,209. This test exercises both relative torsion and the contribution one degree above a torsion class.

The short direct tests compare graph chains with the terminal computation. The long tests use the assumed state transitions. These experiments supplement the proof and do not establish any infinite recurrence on their own.
