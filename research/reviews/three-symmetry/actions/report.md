# Referee report on the three involutions

## Assessment and scope

The graded character formulas and the three separate integral lattice decompositions hold, conditional on the integral labelled transitions in the first paper. I found no counterexample. The stated exceptional defect for column reversal is genuine. Below I give a complete criterion for strict inequality at every positive even excess and an elementary replacement for the spectral sequence in the defect calculation.

The group in the formulation should be an abstract four-group acting through the specified row interchange $R$, column reversal $C$ and half-turn $H=RC$. At length one the column action is the identity and the other two actions coincide. At length three there are more symmetries of the square. The calculations concern the three specified elements. The integral answers describe their separate restrictions. The obstruction at length four to a simultaneous signed permutation basis is valid.

I have used the labelled complexes, transitions, shifts and freeness proved in the first paper. The independent numerical tests described at the end were written from scratch. The implementation reports accompanying the proposed proof have not been used as evidence.

## 1. Seam functor and induction

Work in matching size, including the empty matching. Let an ordered generator have blocks $Z,x,y$ of sizes $t,q,b$. The two input differential signs are $(-1)^t$ and $(-1)^{t+q}$. A degree $a$ map acting on one input uses the corresponding powers with exponents multiplied by $a$. A deletion in any preceding block changes the exponent by $a$, which gives the required cancellation in the graded commutator. A deletion in a later block has its own sign changed by $a$. This proves the homotopy assertion for either input. The label condition is essential since all seam choices for a source term must still be allowed at every target term.

For the two identifications of the odd seam the orders before sorting are $K,V,x,H,y$ and $H,x,V,y,K$. In the first order the only crossings to obtain $V,H,K,x,y$ are $K$ with $V,H$ and $x$ with $H$. In the second they are $V$ with $H,x$ and $K$ with $x,y$. This gives precisely the two signs asserted. Transporting the basis of the right half through the involution is legitimate. Replacing its transported horizontal orders by increasing physical row order requires the corresponding permutation signs.

Translation without changing matrices changes just the last input differential sign by $(-1)^u$ on shifting the first input by $u$. The multiplier $(-1)^{ub}$ with the old degree $b$ implements the comparison. Conjugating the exchange after two equal shifts $d$ changes the Koszul exponent from $qb$ to $qb+d$ modulo two. In particular the shift contributes on a diagonal.

Use types $0,\ldots,7$ in the order $J_7,A,J_3,D,E,G,B,C$. With the potential $a$ in the first paper, a child $W[h]$ of $TY$ obeys
$$
 h+a(W)=1+a(Y)+[W=J_7].
$$
Let $P(i,j)=\lfloor(i+j)/8\rfloor$ and let $U(i,j)$ be the indicator of $i+j\ge7$ with value zero at $(1,6),(6,1),(4,4)$. The two exceptional unordered types thus have phase zero. They can have nonzero homology.

I obtain the following complete list of exceptions to $P(i,\operatorname{type}W)+[W=J_7]=U(i,j)$. The entries are triples of types $(j,i,\operatorname{type}W)$.
$$
 (1,6,2),\ (2,5,2),\ (4,4,5),\ (4,3,2),\ (4,5,2),\
 (5,1,7),\ (6,1,7),\ (7,0,7).
$$
The third coordinate 7 in the sixth and seventh triples refers specifically to the child $C_0$. For the last triple the full $C$ family is harmless.

Here is a direct verification of all vanishing claims, including independently reflected arguments. For a two-bit mask $S$, the even pairing with $J_S$ is the cone of $X(S)\to X$. The sole possible horizontal adds the shifted source and deletes to the target. At $S=3,6$, both restrictions of $D$ are unit pairs. In $G$ their cycles are the two equal generators in full homology. In $B_k$ the first inclusion gives the list $w_{i-1}$ and $w_p$, the second gives successive differences $w_{i-1}-w_i$ and $-w_l$. Each list is unimodular, also for $k=0$ and the exceptional missing vertex. Consequently the three types paired with either point are acyclic. Pairing $A_k$ with $C_0$ gives the cone of the inclusion of $A_k$ into the cone for $S=3$, or $6$ after reflection. Its quotient is a shift of the acyclic restriction of $A_k$. Pairing $E$ with $G$ gives the cone of the signed two-component base inclusion from $G$ to the cones for $5$ and $6$. The first map is an isomorphism on homology because $G(5)$ is acyclic, and the other target is acyclic. Reflection can change $6$ to $3$ and leaves $5$ unchanged. Finally $J_7$ paired with $C_k$ gives the acyclic $C_k$ itself.

The induction is valid with a universal quantifier on the second variable. For the initial first variable $J_7$, $P(0,j)=0$ and the second state is unchanged. Assuming even purity and freeness for $X$ against every $Y$, slide the odd seam to expand $TY$. Each surviving summand has size $1+a(X)+a(Y)+U(i,j)$. Slide back and expand $TX$ instead. Every shifted child pairing injects on homology as a direct summand. Since $U$ is symmetric, subtracting the shift gives the required even phase for every child except the already acyclic cases. Direct summands of free abelian groups are free. The property is also preserved by reflection of the first argument, by reflecting both arguments and varying the second. Every family and index is reached, since $s_1>0$ allows entry to the point states and each family can be advanced indefinitely.

Euler signs alone would not establish purity. They can be used once purity from the previous induction stage is available. The direct cone argument avoids that qualification altogether.

## 2. Column reversal and half-turn

Apply the same decomposition map in both identified half coordinates. Its induced seam map intertwines the exchange strictly. The homotopy inverse need only give an ordinary homology inverse, since the inverse of an equivariant group isomorphism is equivariant. Ordered pairs of distinct path copies, even if their terminal states are identical, occur in exchanged pairs. In each degree choose a basis for one and transport it to the other. This proves integral regularity of the pair.

Write $n=2m+\epsilon$. A diagonal path ending at $W$ with $j$ returns has shift $d=m+j-a(W)$. Substitution into the just-proved phases gives total size $n+2j+s$ where $s=[i\ge4+\epsilon]$. On a fixed generator with half degree $q$, the exchange contributes $(-1)^{q+d}$. A fixed seam of size $t$ and orbit count $o$ contributes $(-1)^o$ after inclusion of the Euler sign. Dividing the Lefschetz number by the sign of the pure homology degree leaves
$$
 (-1)^{m+j+\epsilon+s}\sum_S v_W(S)w_g(S),
 \qquad v_W(S)=\sum_{\mathrm{label}(x)=S}(-1)^{|x|-a(W)}.
$$
The four weights in order $C$ even, $H$ even, $C$ odd, $H$ odd are
$$
 [S=7],\qquad [S\in\{3,6,7\}],\qquad -1,\qquad
 |S\cap\{1,4\}|-1.
$$
For even length a nonempty set of available orbits cancels in the alternating sum. For odd column reversal, exchanged horizontals meet in the centre. For odd half-turn the two verticals meet and the middle horizontal pair meets. At most one of the two outer horizontal pairs is possible. The two choices are counted separately precisely when their left endpoints are free.

As a check on all three infinite rows let $p=\lfloor(2k+1)/3\rfloor$, $s_k=\lfloor(2k+2)/3\rfloor$, $b_k=s_k+1$, $c_k=\lfloor 2k/3\rfloor$, $l=[k\equiv1\bmod 3]$. In mask order $0,\ldots,7$, the normalized vectors of $A_k,B_k$ are
$$
 (-(p+1-l),0,-l,p+1,0,s_k,p+1,-p),
$$
$$
 (-(p+1-l),p+1-l,s_k,1,p+1-l,l,1,-p-2).
$$
For $C_k$ with $k>0$, use the vertex counts minus the path-edge counts and minus one full cell. There are $s_k-1$ edges of mask $3$ or $6$ and the number of colour $2$ vertices plus the number of mask $5$ edges equals $c_k$, by the three cyclic words. At $k=0$ use $e_3-e_7$. I recover the displayed table in every entry, including the sign of odd $H$ on $G$.

## 3. The row action

A reflected map sends level $S$ into level $\bar S$. Conjugating by a labelled equivalence and its labelled homotopy inverse preserves the reflected condition. The square is labelled homotopic to the identity. The interchange of horizontal bits in the next column includes the sorting sign, and the translation correction is invariant under this permutation.

In the decomposition of $TA_k$, a map from $J_a[2]$ into $A_{k+1}[1]$ must land in the degree-one cycles at $\bar a$. These vanish for $a=3,6$ since those levels are acyclic with no degree-two cells. The two point groups can only be exchanged. These assertions already hold for the transferred chain map, so the zero blocks persist under all future column operations. The square on each diagonal block is homotopic to the identity by taking the corresponding component of the whole homotopy. The point summands therefore have regular homology in every degree after any number of further steps. A regular invariant subgroup with free abelian quotient splits equivariantly. Indeed extend the identity-coordinate functional on the subgroup to a vector-valued homomorphism $\pi$ of the whole lattice and use $x\mapsto\pi(x)+R\pi(Rx)$. The quotient here is free as an ordinary homology direct summand. Iteration leaves just $A_{n-1}[n-1]$.

On this last state the homotopy square on vertices is exact, since there are no fillings within labels $0,2$ and no outgoing vertex boundaries. Its vertex matrix $M$ is integral invertible. At each of $3,6,5$ the differential on degree one is injective. Consequently the fillings $a_i,g_i$ are interchanged according to $M$, and the span of the $\beta$-fillable vertices is preserved. Under the homology involution $\rho$,
$$
 \rho w_i=-\sum_j M_{ji}w_j,\qquad
 \rho w_{i-1}=\sum_{j\in I}M_{ji}(w_{j-1}-w_j)\quad(i\in I).
$$
The second equality uses $[\beta_i-g_i]=w_{i-1}-w_i$. Identify both $v_i,w_i$ with $z^{p-i}$ and include $w_{-1}=z^{p+1}$ in residue two. The equalities force $Mv_{i-1}=(1-z)Mv_i$ for $1\le i\le p$. Thus $Mv_0=(1-z)^p Mv_p$ has degree at most $p$. Its last factor is a nonzero integer, necessarily $\sigma=\pm1$ by unimodularity. The argument also covers $p=0$. At $i=0$ in residue two the second equality gives exactly $-\sigma(1-z)^{p+1}$. Therefore the involution on this homology is $-\sigma f(1-z)$ on polynomials through degree $s_k$.

Put $u=z(1-z)$. The pairs $zu^a,(1-z)u^a$, for $2a+1\le s_k$, are integral regular modules, with one possible sign change of a basis member. Replacing the second member by the sum gives degrees $2a+1,2a$ with leading coefficients units. If $s_k$ is even append $u^{s_k/2}$. The resulting change of basis is unimodular. With $k=n-1$ there is exactly one unpaired line for $n\not\equiv2\bmod3$.

In the original row-fixed matchings no vertical survives. The middle horizontal path and the pair of outer horizontal paths contribute independently, each orbit with Euler weight $-1$. Their total is $f_n^2$, where $f_0=f_1=1,\ f_n=f_{n-1}-f_{n-2}$. This is the indicator just obtained. All other terms have zero trace. The only possible line is therefore in size $n$, with sign $(-1)^n$. In particular the argument does not infer degreewise regularity solely from a total Lefschetz number.

## 4. Integral classification and the comparison modulo two

For a free abelian group $L$ with involution $g$, put $L^\pm=\ker(1\mp g)$. The quotient $L/(L^++L^-)$ is elementary abelian and injects into both $L^\pm/2L^\pm$ via $1\pm g$. Choose integral bases on both sides lifting matched binary bases of the images. The lift exists because permutations and row additions generate the binary general linear group. The identity $2x=(1+g)x+(1-g)x$ exhibits the extra generators as $(e_i+f_i)/2$ for matched basis vectors. These and their translates give integral regular pairs. The other basis vectors are the two types of lines. Thus with rank $D$, trace $\tau$ and binary defect $\delta=\dim H(1+g\mid L/2L)$, the multiplicities are $(\delta+\tau)/2,(\delta-\tau)/2,(D-\delta)/2$.

Here is an elementary way to check every Tate step. On the finite direct sum of the chain groups over $\mathbb F_2$, take $D_0=d+N$ where $N=1+g$. This is the same differential in every total degree of the complete horizontal resolution. If the ordinary complex is acyclic, the lowest chain-degree component of a $D_0$-cycle is a $d$-cycle. Subtract a $D_0$-boundary killing it and proceed upwards. If every chain group is free over the binary group algebra, work from the highest degree down using $N$. Both procedures terminate. Applying the first to a mapping cone proves invariance under equivariant ordinary quasi-isomorphisms. Equivariant good truncation $K\leftarrow\tau_{\ge a}K\to H_a(K)[a]$ proves the pure case without any spectral sequence. Purity survives reduction because every integral homology group in question is free.

For exchange on $U^{\otimes2}$, the natural isomorphism from $\bigoplus H_q(U)$ sends a cycle $z$ to $z\otimes z$. Additivity follows because the cross term is the $D_0$-boundary of $z\otimes z'$ for cycles. A boundary maps to a boundary by
$$
 D_0(u\otimes du+u\otimes u)=du\otimes du.
$$
A projection of $U$ onto its homology representatives tensored with itself gives an equivariant quasi-isomorphism. In zero differential the diagonal basis proves bijectivity. Naturality holds for the actual maps of complexes, and therefore for the inclusions in the odd half-turn calculation.

### Even length

Projection to the covering quotient $Q$ is equivariant. In its kernel, filtering by total half degree leaves the augmented simplex on a nonempty available row set for each noncovering pair. This proves ordinary acyclicity of the kernel.

The proposed spectral sequence computation is correct. In the filtration taking $N$ first, only even sums of half degrees remain, so the first differential is zero. For a qualifying $x$, write $\pi$ for the tensor projection. A lift of $d\pi(x\otimes x)$ is $\pi(dx\otimes x)$ under $N$. Applying $d$ to the lift gives $\pi(dx\otimes dx)$. Every surviving off-diagonal pair is a norm. The remaining diagonal coefficients are squares, equal to the original coefficients over the binary field. This gives the projected half differential on the second page. The support in at most two adjacent half degrees forbids higher differentials. The two bounded-width filtrations used in the proposed proof converge degree by degree.

There is a shorter proof, valid for any bounded labelled half. Let $A=W\otimes W$, let $K$ be the span of noncovering pairs, and let $B\subset W$ be spanned by the cells $x$ for which $S(x)\cup rS(x)\ne7$. Put $L=B\otimes W+W\otimes B$. The based subcomplexes $K,L$ contain exactly the same fixed basis tensors. The two maps
$$
 A/K\ \longleftarrow\ A/(K\cap L)\ \longrightarrow\ A/L=(W/B)^{\otimes2}
$$
have kernels consisting in each degree entirely of free orbits. Both induce isomorphisms for $D_0$. Hence the defect of a pure diagonal block is $\dim H(W/B)$. This proof has no possible higher differential.

For even $C$, precisely the full-mask cells remain. In each state they have one degree. For even $H$ the surviving masks are $3,6,7$. In $A_k$, the projected relations have independent $\alpha_i$ coordinates among $2p+2$ lower cells. In $B_k$ the two end relations hit the two remaining lower cells and the $p$ internal relations project to zero. In $D,E,G,C_0$ a unit pair cancels. In $C_k$ for $k>0$ the surviving path edges and the last filling give $s_k$ classes. The point states contribute one precisely when their mask qualifies. All these ranks equal the absolute values of the indicated weight sums.

### Odd length

For $C$, discard in the quotient all sectors with a horizontal edge by retaining the subcomplex with no horizontals. Every removed basis orbit is free. The two central verticals form a trivial-action augmented complex with one homology generator. The exchange computation gives $\dim H(W)$.

For $H$, write $U_i=W(7-i)$ for $i=1,4$. Include $W^{\otimes2}$ at the empty centre and each $U_i^{\otimes2}$ tensored with the augmented edge joining the two horizontal choices in that orbit. All faces and half differentials stay inside. Every fixed central pair requires exactly the indicated restriction on both transported halves, so the quotient has only free orbits. The intersections of the two added complexes lie in the empty-centre piece. Their intersections with that piece are $U_i^{\otimes2}$. Thus the kernel of the sum onto the union is the direct sum of these intersections, including when they overlap each other. Both augmented-edge pieces are ordinary acyclic. Exactness and the natural exchange calculation give the sum of the dimensions of kernel and cokernel of
$$
 H(U_1)\oplus H(U_4)\longrightarrow H(W).
$$
The groups for $J_7,A_k$ have zero source. For $J_3,E$ there is one isomorphism, for $D$ both sides vanish, and for $G,B_k$ there are two isomorphisms onto the same target. For $C_k$ the target vanishes. The sum of component counts in the two proper restrictions for $k=3u,3u+1,3u+2$ is respectively $2u+1,2u+1,2u+2$. The case $C_0$ gives one point directly. This again yields the absolute signed entries.

## 5. A sharp exception criterion and the generating functions

In each degree the diagonal defects add. The signs agree except for $C$ at even length and even excess. For $n=2m$ and excess $e=2j$, the only positive entry before the common parity factor comes from $J_7$. Its multiplicity is $d_{m,j}$ in the return formula. Therefore
$$
 \delta_C(2m,2j)=2d_{m,j}-(-1)^{m+j}\tau_C(2m,2j).
$$
Strict inequality $\delta_C>|\tau_C|$ holds **exactly when** $j\ge1$ and $m\ge10j+2$ in this case. Indeed all $d_{m,j}>0$ for $j\ge1,m\ge10j$ by inserting one-step loops in a shortest return. The first possible negative contribution after the last return is two steps later at $A_1$. Thereafter a return two steps before the end always supplies such a contribution. For $j=0$ the only terminal $J_7$ occurs at $m=0$.

At $m=10j+2$, put $D=2^j5j(5j+1)/2$. The first three coefficients of $R/(2x^{10}Q)$ are $1,5,15$, so $d_{m,j}=D$. The negative weight is exactly $2^j$. Hence $\delta=D+2^j$ and $\tau=(-1)^j(D-2^j)$. The cases $n=24,44$ at excesses $2,4$ are the first two instances.

The proposed terminal-prefix series also check out. A history ending at $J_7$ has series $D_*=Q/(Q-uR)$. Entry to $J_3$ costs $2z^2s(z)$ followed by arbitrary loops of lengths one and three. Relative to the resulting series $J_*$, the positions $D,E,G$ have factors $z,z^2,z^3$. Entry to $B_0$ costs $z^4$ and entry to $C_0$ costs $z^4(1+2zs(z))$. Staying $k$ more steps in a family costs $z^k$. Entry to $A_k$ from $J_7$ costs $z^{k+1}$. The substitutions for the signs give the claimed length and excess variables. The row trace series including the formal empty grid is $(1-x)/(1+x^3)$.

At length four a hypothetical common signed permutation basis has one line fixed by all three elements. Indeed a size-two orbit contributes zero or two fixed lines to any involution, and the first two defects are one. On that line $R,C$ have signs $+,-$, forcing $H$ to be negative. But $\tau_H=\delta_H=3$ forces every $H$-fixed line to have positive sign. This is a contradiction.

## 6. Reproduction and selected outputs

All accompanying scripts use Python 3.9 or later and only its standard library. Run ordinary Python with assertions enabled from this directory.

    python3 verify.py
    python3 direct.py
    python3 row.py 24
    python3 verify.py {1..44}

The first command enumerates the eight discrepancy triples, checks the signs of 2,116 affine bilinear coefficients in each parity, tests the return criterion, the fixed support, the fixed Euler sums and the four rational multiplicities through length 150, and compares the proposed path answer against independent matrices at selected lengths. The last command extends the matrix comparisons of $C,H$ to every length through 44. The row comparison runs through length 24.

The raw calculation in *direct.py* builds all matchings through length five, uses signed edge permutations and computes ordinary boundary matrices. The second calculation appends all admissible new edges before the old ones. It eliminates equal-label units and performs integral source changes preserving the levels. Two-cell summands with different masks are retained. Identical resulting matrices can be counted with multiplicity. No state names, purity assertions, Tate dimensions or character entries enter that calculation. It computes the rank by joining all ordered pairs of reduced halves, with a separate whole-grid continuation through length 24. Column actions use the even covering quotient or the full odd central matching matrices on the diagonal components. Every exchange and chain identity is checked over the integers. Over the odd prime 101 the two eigenspace Betti numbers give the trace as a difference of integer dimensions. This works without a trace bound because the two eigenspaces split after localizing at 101 and homology is free. Over the binary field, elimination follows the images of actual cycles under $1+g$ modulo the boundary span.

The calculation in *row.py* transports reflection through each integral basis operation, including the section and projection of every cancellation. It orders blocks by strong components of the directed action together with both directions of each boundary incidence. Blocks admitting a two-colouring with equal colours along boundary edges and opposite colours along action arrows are regular on homology after every continuation. They can be dropped for trace and defect calculations. The diagonal blocks of the remaining triangular action give exact traces and an upper bound on the defect by the elementary rank inequality for triangular matrices. The program checks that this bound equals the lower bound $|\tau|$ in every tested degree. No row polynomial formula is used.

Here each ordered pair is (trace, defect). Degrees are sizes.

| Length | Size | Rank | $R$ | $C$ | $H$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | $(-1,1)$ | $(1,1)$ | $(-1,1)$ |
| 3 | 3 | 5 | $(-1,1)$ | $(-1,1)$ | $(1,1)$ |
| 4 | 4 | 9 | $(1,1)$ | $(-1,1)$ | $(3,3)$ |
| 24 | 24 | 102761 | $(1,1)$ | $(-191,191)$ | $(285,285)$ |
| 24 | 25 | 1044576 | $(0,0)$ | $(836,836)$ | $(308,308)$ |
| 24 | 26 | 5048 | $(0,0)$ | $(-28,32)$ | $(-56,56)$ |

The last column-reversal lattice has two trivial, thirty sign and 2,508 regular summands. At length 30 in size 32 the independent rank is 3,604,032 and the column pair is $(308,652)$. At length 44 in sizes 46 and 48 the column pairs are $(58626,124254)$ and $(216,224)$.
