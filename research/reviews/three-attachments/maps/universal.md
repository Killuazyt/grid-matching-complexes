# A common denominator for arbitrary fixed right attachments and their inclusions

## Statement

Fix a field $K$. An attachment $D=(H,F)$ consists of a finite graph $H$ and edges $F$ joining its vertices to the three labelled row bits. For each positive $\ell$, identify the bits with the right boundary of $G_\ell$ and let $X_{\ell,D}$ be the resulting matching complex. Fix either a single attachment or an inclusion $D\subseteq D'$ that preserves the three bits. Both the graph and the joining set may grow.

In reduced homology over $K$, consider any of the following numbers in dimension $\ell+j-1$.

* The Betti number of $X_{\ell,D}$.
* The dimension of the image, kernel or cokernel of $X_{\ell,D}\to X_{\ell,D'}$ on homology.
* The relative Betti number of the pair $(X_{\ell,D'},X_{\ell,D})$.

For each choice, denote the number by $b_{\ell,j}$. Then $b_{\ell,j}=0$ for $j<0$ and
$$
 \sum_{\ell\ge1,j\ge0} b_{\ell,j}x^\ell t^j
   =\frac{P_{D,D'}(x,t)}{Q(x)-tR(x)}
$$
for an effectively computable polynomial with integer coefficients. Here $Q,R$ are exactly the two polynomials of the grid manuscript. Common factors may cancel. The conclusion includes ordinary integral ranks by taking $K=\mathbb Q$. The numerator may depend on the field. No assertion of freeness or a sphere decomposition for arbitrary tails is needed.

For the unjoined inclusion take $D=(H,\varnothing)$ and $D'=(H,F)$. This covers arbitrary fixed tails, including ones whose matching complexes have torsion. The proof relies on the labelled chain transitions alone.

## The attachment functor

Keep the size grading of the manuscript. A matching $\tau$ of the attachment-only graph $H\cup F$ occupies the set $R_\tau$ of boundary rows. For a labelled complex $C$ the extension $\mathcal E_D C$ has one copy of $C(R_\tau^c)$ shifted by $|\tau|$ for every $\tau$, including the empty matching. Orient the attachment edges first. The differential on $\tau z$ is
$$
 d(\tau z)=(\partial\tau)z+(-1)^{|\tau|}\tau\,dz.
$$
The first term uses the inclusions of old levels after deleting attachment edges. For a nested pair of attachments, use the same order on the common edges. The inclusion $\mathcal E_D C\to\mathcal E_{D'} C$ is then the inclusion of the copies indexed by the old matchings. Write $\mathcal E_{\rm rel}$ for the quotient.

All three functors preserve direct sums and labelled chain homotopies. Under the manuscript’s translation convention the matrices of the old differential are unchanged. The extension therefore commutes with a translation by the identity on the displayed copies, since its differential sign depends only on $|\tau|$. A homogeneous map of degree $p$, including a degree-one homotopy, acts on $\tau z$ with sign $(-1)^{p|\tau|}$. They also preserve a union of labelled chain models along a common subset of generators, when the two pieces and their intersection are subcomplexes. This follows separately for each $\tau$, including the relative functor, which keeps only new matchings. Consequently the ordinary and relative chain groups and the induced inclusion decompose simultaneously according to the same old transition paths. No assertion about the exactness of homology as a functor is being used.

## A gluing calculation with one retained vertex

Apply any one functor $\mathcal E$ above. An old path-segment model $B$ has an input vertex and an output vertex. Each is an old generator in degree zero with zero differential, with a specified mask. Its extension is a full finite chain complex. Use $V,V'$ for these two extended vertex complexes and use
$$
 A_i:H_i(V)\to H_i(\mathcal E B),\qquad
 B_i:H_i(V')\to H_i(\mathcal E B)
$$
for the two inclusion maps. In this section $A_i,B_i$ denote maps, independently of the names of the state families.

Let $P$ be the already built prefix, ending in the input vertex. Retain the subspaces
$$
 K_i=\ker\bigl(H_i(V)\longrightarrow H_i(\mathcal E P)\bigr).
$$
Gluing the segment gives a short exact sequence of complexes
$$
 0\longrightarrow V\longrightarrow\mathcal E P\oplus\mathcal E B
   \longrightarrow\mathcal E(P\cup B)\longrightarrow0,
$$
with the two inclusions taken with opposite signs. Exactness on homology gives the updated kernel at the output and the increment of the total Betti number.
$$
 \begin{aligned}
 K_i'&=B_i^{-1}\bigl(A_i(K_i)\bigr),\\
 h_i(P\cup B)-h_i(P)&=h_i(B)-h_i(V)
 +\dim(K_i\cap\ker A_i)+\dim(K_{i-1}\cap\ker A_{i-1}).
 \end{aligned}
$$
Here $h_i(P)$ and $h_i(B)$ refer to the extensions, and $h_i(V)$ refers to the already extended vertex. The kernel formula follows by testing whether a pair $(0,B_i y)$ is in the image of the signed intersection map. The increment formula follows from the dimension of the cokernel in degree $i$ and of the kernel in degree $i-1$. It also applies to adding a final piece without retaining an output vertex.

Most importantly, the update is order-preserving on the product of the subspace lattices. For an indefinitely repeated segment, if the initial subspaces are contained in their first updates, successive subspaces increase and then stabilize. A period of segments works in the same way using a full period as the update. Once stable, the homology increase per full period is constant. This argument is valid over infinite fields as well as finite fields. Mere finite dimensionality without the increasing-chain check would not suffice.

## Verifying the three families

Use the state bases and residue conventions of the manuscript. All gluings below are of labelled chain complexes along the indicated vertex only. References to closing a piece or attaching a cap mean adding the specified cells and taking this algebraic union.

### The $A_k$ family

Grow from left to right. A standard segment has input $v_{i-1}$, output $v_i$, both of mask zero, and the cells
$$
 \alpha_i,\ \beta_i,\ \gamma_i,\ r_i,\qquad
 d\alpha_i=v_i-v_{i-1},\quad d\beta_i=v_i,\quad
 d\gamma_i=v_{i-1},\quad dr_i=\alpha_i-\beta_i+\gamma_i.
$$
Their masks are $3,5,6,7$, respectively. The right cap consists of the two fillings $\mu,\nu$ of the last vertex.

* At residue zero start with a lone vertex of mask zero. The retained kernel starts at zero.
* At residue two start with $v_0$ and its filling $\beta_0$ of mask $5$. An identical copy occurs at the output of the first segment, so the initial kernel is contained in the first update.
* At residue one the exceptional first vertex has mask $2$. Start with the entire first segment and retain its output. Mapping this exceptional segment to the standard first segment by lowering the input label $2$ to $0$ preserves every differential and is the identity on the output. Thus its output kernel is contained in the kernel obtained by the standard update from zero. Order preservation makes it contained in its own next update.

All three increasing chains eventually stabilize. Their eventual increments per segment agree. To see this without assuming that the limiting kernels coincide, compare each prefix to a string of the same number of ordinary segments, with any initial segment or initial cap removed. The common remainder is a subcomplex in both, with only boundedly many omitted cells. After a fixed extension the number of omitted generators is still bounded, so the difference between the Betti numbers is bounded in each degree by the exact sequence of that pair. The final right cap also changes dimensions by a bounded amount and, after stabilization, by a constant. As $k$ increases by three the number of standard segments increases by two. The eventual increments in this three-step index agree across residues.

### The $B_k$ family

Grow from **right to left**. Start with $v_p,\gamma_{p+1},R_3,r_R$, where $d r_R=\gamma_{p+1}-R_3$. A standard segment now goes from $v_i$ to $v_{i-1}$ with $i>l$. It contains $\alpha_i,\beta_i,\gamma_i,r_i$ with the same displayed differentials as above but masks $1,2,4,7$. The exceptional $\gamma_1$ of mask $5$ when $l=1$ belongs to the final cap and never to a repeated segment.

There is a labelled chain map from the initial right cap into each new standard segment, identifying its vertex with the output vertex. On the three other cells it is
$$
 \gamma_{p+1}\longmapsto\gamma_i,\qquad
 R_3\longmapsto\beta_i-\alpha_i,\qquad
 r_R\longmapsto r_i.
$$
The difference $\beta_i-\alpha_i$ has boundary $v_{i-1}$ and is supported in mask $3$. The relation becomes $\gamma_i-\beta_i+\alpha_i=dr_i$. Therefore the initial kernel is contained in the first update, even in the relative extension. The same update applies to all subsequent segments, so stabilization follows.

After $p-l$ segments add the remaining left cap. It consists of $\alpha_l,L_6,r_L$ in all residues. In residue two include $\beta_0$ as well. In residue one include $\beta_1,\gamma_1,r_1$ as well, using $v_0=0$ in the formulas for their boundaries. These are fixed finite caps for the three residues. Each cap gives a constant final correction after the retained kernels stabilize. As before, an advance by three in $k$ adds two standard segments with the same eventual increment.

### The $C_k$ family

For $k\ge1$, choose the full-label filling of the first path vertex. The initial piece is the first vertex and this filling. A segment adds one path edge with its next vertex. The segment type is periodic with period three. After three steps the output vertex again has the initial color. Map the initial piece to this longer path by carrying the vertex to the output and its full-label filling to the original filling plus the signed sum of the three intervening edges. The new boundary is the output vertex. All edge masks are allowed by the full label on the old filling. Thus the initial kernel is contained in its update through one full period. The three-step updates stabilize. Once stabilized at one phase, the intervening single-step updates determine the other two phases and the sum of the three successive increments is the same from each phase.

There are three possible starting colors. For any two starting colors the length-$k$ colored paths overlap after deleting at most two vertices at either end and dropping the extra filling. These remaining path cells form isomorphic labelled subcomplexes of the two old states. The extensions of the complements have boundedly many generators, independent of $k$. The difference of the two Betti numbers in any fixed degree is bounded. Hence their eventual increments per three steps agree. This proves the assertion for the residue-dependent starting colors of the manuscript. The isolated case $C_0$ changes just a constant term. Reflection preserves the whole proof, with the bits interchanged.

## Image and kernel ranks

For one fixed old state $W$, let $a_i,b_i,c_i$ be the degree-$i$ dimensions of the homologies of the initial, final and relative attachment complexes, respectively. Let $u_i$ denote the image dimension. The exact sequence of the pair gives
$$
 c_i=(b_i-u_i)+(a_{i-1}-u_{i-1}),\qquad
 u_i=b_i+a_{i-1}-c_i-u_{i-1},\qquad u_{-1}=0.
$$
All old normalized degrees lie in a fixed finite range. Thus the eventual constant-increment property passes degree by degree to image, kernel and cokernel dimensions. This does not identify any integral splitting. It computes the ranks of the specified maps without replacing them by maps inferred from absolute Betti numbers alone.

## Denominator and an effective bound

For any of the quantities in the statement, write $h_i(W)$ for its normalized terminal value and
$$
 w_W(t)=\sum_i h_i(W)t^{i-a(W)}.
$$
Here $a(W)$ is the potential of the manuscript. These are ordinary polynomials. For states with $a=1$, old degree-zero homology vanishes and adding attachment edges introduces no new degree-zero generators. The relative extension has no degree-zero generators either. The top degree in $t$ is at most $\nu(H')+2$, using the larger tail for a pair. Indeed at most $3-|S|$ joining edges can avoid a cell mask $S$. The degree-two cells of the original states are all full, and the degree-one cells use at least one row.

For each of the three families and its reflection, the sequence $w_k$ satisfies $w_{k+3}-w_k=\text{constant}$ for all sufficiently large $k$. Thus its ordinary $x$-series has denominator dividing $L=(1-x)(1-x^3)$. To see this directly, the coefficient at $x^{k+4}$ after multiplication by $L$ is the difference between two successive three-step increments.

Use $W_A,W_{B,\pm},W_{C,\pm}$ for the respective $x$-series of these weights, with signs denoting the original states and their reflections. Put $J_+=J_3,\ J_-=J_6$ and $s=(x+x^2)/L$. The series of paths without a positive-time return to $J_7$ is
$$
 \begin{aligned}
 Z_{B,\pm}&=W_{B,\pm}+xs(W_{C,+}+W_{C,-}),\\
 Z_{G,\pm}&=w_{G^\pm}+xZ_{B,\pm}+xW_{C,\pm},\\
 D_\pm&=w_{J_\pm}+xw_{D^\pm}+x^2w_{E^\pm}+x^3Z_{G,\pm},\\
 N&=w_{J_7}+xW_A+x^2s\frac{D_++D_-}{1-x-x^3}.
 \end{aligned}
$$
The factors count any number of stays in the three families and the one- and three-step transitions among the two $J$-states. The potential telescopes on a path with $j$ returns, giving the factor $t^j$ times its terminal weight. First returns are independent of the fixed attachment, so the full series with its formal zeroth term is
$$
 w_{J_7}+\sum_{\ell\ge1,j\ge0}b_{\ell,j}x^\ell t^j
      =\frac{N}{1-tR/Q}=\frac{Q N}{Q-tR}.
$$
In particular the zeroth term for an absolute attachment is
$\sum_i\dim_K\widetilde H_{i-1}(\mathcal M(H);K)t^i$, with value one for an edgeless tail. For an inclusion it is the corresponding map statistic on the two tails. The three nested factors involving $s,W_A,W_B,W_C$ require at most $L^3$ in the denominator of $N$. Hence $QN$ is a polynomial. Subtract $w_{J_7}$ to obtain the statement for positive lengths only.

Here is one explicit termination bound. Let $B$ dominate the total homology dimension of every extended single-vertex complex $\mathcal E J_S$ over the eight masks and all required functors. The number of matchings of $H'\cup F'$, including the empty matching, is a simple upper bound. Each strictly increasing update raises the total dimension of the retained kernel by at least one. At most $B$ strict updates are possible, counting full periods for $C_k$. For $k\ge3B+3$ each family has passed the necessary number of segments or periods, even with the one exceptional initial segment. Thus $L W$ has $x$-degree at most $3B+6$ for every family series. In the display for $N$, clearing $Q=L^3(1-x-x^3)$ increases this degree by at most twelve. For example the $xW_A$ term adds $1+8+3$, and the nested $W_C$ term adds $2+2+3+1+1+2=11$. The term $Qw_{J_7}$ in $QN$ has $x$-degree at most fifteen. Removing the artificial zeroth term subtracts $(Q-tR)w_{J_7}$, whose $x$-degree can be sixteen because $\deg R=16$. The combined contribution is $tRw_{J_7}$, still within the same bound. Consequently $3B+18$ bounds the $x$-degree of the numerator. Direct iteration until stabilization will generally be much cheaper than this uniform bound.

The increase in generality here concerns the tail and the inclusion maps. The three-row transition theorem for the growing grid remains the input. Nothing in this proof establishes the same recurrence for growing widths or for attachments that vary with $\ell$.
