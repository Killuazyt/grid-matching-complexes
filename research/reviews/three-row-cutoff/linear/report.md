# Independent mathematical review

## Scope and verdict

I reviewed both subsections of `uniform.tex` with SHA-256 `79a0616b848350b389fb08ee2a3f6f86176e4b858abfa5beff62e2673e4805dc`. I checked the necessary segment, coefficient and summation conventions in the mathematical text. I did not use the verification section, other reviews, project code or external sources.

**The original claims pass this review.** I found no counterexample or gap affecting the cutoff $6M+16$, either affine starting index, the small-degree minor, the stated primary order bound, the logarithmic upper bound or the asymptotic example. The separate proof in `strengthening.md` also establishes $3M+16$ under the same hypotheses. An exploratory further reduction is independent of these conclusions. This report concerns the two subsections and their mathematical inputs, not a certification of every theorem in the manuscript.

## Affine stabilization and its endpoint

The grading uses $\deg u=\deg v=1$. Localizing $\mathbb Z[Z]$ at $(p)$ gives a flat discrete valuation ring with residue field $\mathbb F_p(Z)$. Tensoring a finite abelian $p$-group takes each composition factor to one copy of that residue field. In degree $k\ge1$, evaluation at $(Z,1)$ on each shifted free summand has image the entire coefficient ring and kernel the multiples of $u-Zv$. This also covers a summand born in degree one at $k=1$. The snake lemma gives the stated kernel and a cokernel independent of $k$.

The integral kernel is saturated since the target is free. Finiteness of the degree-$k$ cokernel gives the required rational rank, so its kernel reduces to a space of dimension
$$
 (s-r)(k+1)-\sum\beta_j+\sum\alpha_i.
$$
Dehomogenization is injective with the indicated component degree bounds. The rational rank of the evaluated presentation is $r$, since its cokernel is a quotient of a torsion module. The rank over $\mathbb F_p(Z)$ of the evaluated **integral syzygies** is at most $s-r$, as all larger minors already vanish in characteristic zero. If it is smaller, projection to independent coordinates gives both $k\le b$ and $k+1\le\sum\beta_j-\sum\alpha_i$. Outside either necessary condition a unit minor splits off a rank-$s-r$ submodule. The evaluated kernel has that rank, and the quotient by a direct summand sits in a free module, so it vanishes. This also handles zero kernel. A constant first difference at every $k\ge k_0+1$ gives affineness beginning at $k_0$. Both stated start indices have the right shift.

For the attaining example every monomial reduces to $v^m x_{i-a}$, interpreted as zero when $i-a<1$. For $j>b-m$, the relation $v x_b=0$ multiplied by $u^{b-j}v^{m-1-b+j}$ kills $v^m x_j$. The coordinate map with index $i-a$ kills all relations and separates the remaining classes. Thus the length is exactly $\max(0,b-m)$, which cannot be affine starting at $b-1$. Here the second starting index is also $b$.

## Application to the six groups

The interpolation in the segment parameter includes $p=l$ even in residue two. In $A,B$ the maps commute, including their exceptional columns when $m=0$, and the right map is split injective on each allowed copy. In $C$ a three-vertex shift preserves the colours. In all cases the two images cover the basis from $m=2$ on. Affine ranks and a primitive first image then give the short exact presentation sequence in the preceding section. Consequently adding incoming boundaries for generators in degrees zero and one is sufficient.

Before taking incoming boundaries, the map to the mixed complex has the indicated kernel by freeness of the integral target. It is a surjective chain map. Its preimage of the incoming boundaries is the sum of its kernel and the incoming boundaries of the inputs, which justifies imposing the two types of relations after the quotient. There is no assumption that the chain groups after taking boundaries are free. Writing $B_i$ for the incoming boundaries within $Y_i$, one has
$$
 \ell H_i(Y)=\ell(Y_i/B_i)-\ell B_{i-1}
 =\lambda_i+\lambda_{i-1}-\ell Y_{i-1}.
$$
The last length is affine by the exact sequence with outer terms $T_e,S_a$.

For inclusion and projection the identity lift at a common matching eliminates the target generator. For the connecting map the index sets of the relative source and the absolute target are disjoint. Suspension changes the selected old degree by one, and its minus sign preserves every unit pivot. After this step there is at most one old list per exterior matching. At $m=0$ in $A,B$ the maximum full-mask degree-one raw counts are five and six. The old incoming boundaries eliminate $\beta_i$ for $i\ge1$, and in $B$ also $L_6,R_3$. The remaining maxima are four and three. Proper masks satisfy the bound directly. Ordering by exterior size makes pivot terms from deletions triangular. Thus $b\le4M$.

In $C$ the no-join subcomplex is acyclic. Filtering by exterior size reduces it to shifted copies of the full acyclic old complex, which is free and contractible. The same filtration works for either absolute extension and the relative one, and coefficient reduction preserves the contraction on the graded pieces. The three chain maps preserve the selected subcomplexes. The short exact sequence for mixed coefficients passes the acyclicity and quotient identification to $Y$. The remaining proper masks have at most two vertices and one edge in the initial path. In particular the mask $3$ in the word $241$ can have two isolated vertices. The stated bound $b\le2M$ remains correct.

## Shifts and summation

In residues $0,1,2$ of $k=3q+\lambda$, the segment degrees of $A,B$ are $2q,2q,2q+1$, and those of $C$ are $q-1,q,q$ for positive $k$. Hence $k\ge6M+1$ suffices simultaneously in the original proof. Increasing $k$ by three adds two segments or one period respectively. The common interior can be compared before any quotient. It loses boundedly many generators for fixed attachments and coefficients. Its mixed extensions still have bounded differences by their short exact sequences. Bounded differences between affine progressions force equality of their slopes in $q$.

For a sequence with common three-step increment from $k=K$, the coefficient of $x^n$ after multiplying by $L=(1-x)(1-x^3)$ is the difference of increments at $n-3$ and $n-4$ for $n\ge4$. It vanishes from $K+4$ on. Thus the family numerator degree is at most $K+3$. With $D=1-x-x^3$, $S=x+x^2$, the extra multipliers $xL^2D,x^6SL,x^7S^2$ have degrees $12,12,11$. Terms without these family numerators have degree at most sixteen, including the artificial constant-term correction. This gives $6M+16$.

The suspension raises the size by one and multiplies the target series by $t$. The length deficit in the coefficient exact sequence is $J_i+J_{i-1}$. Reduction modulo $p^e$ injects on integral primary torsion for a common exponent $e$, so the image length subtracted in the kernel formula is the correct integral one. The universal coefficient formula and the connecting-image formula both divide by $1+t$, which cannot increase the $x$-degree. Successive differences, including $K_0=0$ and $K_{e+1}=K_e$, preserve the bound. The existence of a common exponent is already available independently. Normalization $Q(0)=1,R(0)=0$ then detects every nonzero series and recovers the numerator from the claimed finite range.

## Eventual decomposition and common minor

For $C/p^a C$, the extra relation degrees cancel the generator degrees, so the second affine start is at most $N-1$, independent of the prime and exponent. The differences of lengths at successive powers count free rank plus the number of primary factors of depth at least $a$. Their pointwise limit is the free rank. Passing to second differences uses only three degree values at once and is valid. Each exact count is affine on the same range and has nonnegative integer slope. Any type occurring anywhere on the range occurs at $N$, hence only finitely many occur. This proves the asserted abstract direct-sum decomposition. No canonical splitting of the multiplication maps is needed.

For $m\ge1$, quotienting by multiplication by $u$ gives all coordinates in $A(0,1)$. The torsion in $\ker A(0,1)/L_m$ consists of classes represented in the rational span of $L_m$. Projection to any independent row set for its basis matrix is injective there, so the projected square determinant $e_m$ kills these classes. Descending through $u:C_{m-1}\to C_m$ therefore multiplies an annihilator at degree $m$ by $e_m$. The harmless extra factor $e_0$ avoids a special case in the determinant argument. No use of the all-coordinate assertion is made at $m=0$.

The exact kernel of $K_m\to L_m$ is $uK_{m-1}$, since multiplication by $u$ is injective on the free target. Lifting bases and shifting them to degree $N$ gives an integral basis of $K_N$. Distinct source degrees select disjoint coordinates, with $u$-exponents $N-m$. Ordering by these exponents gives triangular determinant $\prod_m e_m$. Appending the coordinate rows to independent rows of $B_N$ and expanding produces a nonzero maximal-rank minor. Extending the basis of $K_N$ is legitimate because the quotient is free. Its determinant factors into the stated product and the projected image index. Projection is injective on the rational image, so the index is a multiple of $|\operatorname{Tor} C_N|$. This proves that one minor works simultaneously, even when some ranks vanish. The column norm estimate gives $D\le B^{N(N+1)}$.

## Constants and order example

The maximum total initial and next cell counts are $(8,13)$, $(10,15)$, $(6,12)$ in the three families. The presentation uses at most $25M$ rows, $20M$ extension relations and $25M$ incoming columns. The longest extension column consists of the old filling, the new filling and three edges. Each boundary uses at most three old terms and at most $\lfloor\log_2 M\rfloor$ exterior deletions. The smaller isolated states satisfy the same estimates. The order bound with $N=45M$ follows because the three homologies embed in the chain quotients and the three map groups embed in the homologies. A direct sum cannot increase the maximum primary exponent. For the common annihilator, summing the actual maxima of row and column counts over chain degrees gives at most $70M$ per fixed choice. Taking the product over the bounded number of choices gives the asserted logarithmic estimate.

The signed-matrix example has $3r$ generators and $3r+1$ relations. The constant relations give $t_i=r^i x_0$. The last linear relation and the chain relations give $r^{r^2}v^r x_0=0$. Evaluation modulo $r^{r^2}$ sends this element before multiplication to one, so its cyclic subgroup has that order and splits off in degree $r$. Since $r$ is a power of two, this is a single primary factor. The lower bound matches the upper logarithmic order for general presentations with monomial coefficients in $\{0,\pm1\}$. It does not claim sharpness for grid attachments.

## Independent check of the replacement cutoff

The details of the replacement are in `strengthening.md`. The key points are the simultaneous availability of two compatible fillings at the full $B$ mask, the degree-zero generation of the removed lists, and the redundancy of the target incoming column in the common part of a mixed presentation. In $B$ the homotopy joining the two fillings uses $r_L$ and only $r_j$ with $j>l$. Its boundary is exactly the difference of the two fillings. In residue one neither an exceptional $\gamma_1$ nor an exceptional $r_1$ enters this list. The pivots are disjoint and the quotient is free in each chain degree. In family $C$ at $k_0=3$, the edge crossing between blocks is the only degree-one generator type per matching. It contributes at most once after deleting redundant target boundaries. These arguments give the required starts $2M$ and $M$, hence $K=3M+1$ and numerator degree $3M+16$.

## Editorial observations

For clarity one may add the rank comparison for reduced integral syzygies explicitly and state that the modular evaluation in the final example splits the cyclic subgroup. The abstract's older asymptotic inspection bound remains true but understates either linear cutoff. None of these points changes the proof.
