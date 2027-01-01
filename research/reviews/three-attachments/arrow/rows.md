# Sharp natural summands when only selected rows are available

## Statement

Let $U=\mathcal M(P_3\square P_\ell)$, with $\ell\ge4$. Number the rows by bits $1,2,4$ from top to bottom. Fix a **nonempty** row mask $R\subseteq7$. Join any subset of the rows of $R$ in the last column, by any collection of edges, to any disjoint finite simple graph $H$. Write $T=\mathcal M(H)$, let $X$ denote the resulting matching complex and let $i:U*T\hookrightarrow X$ be the inclusion with the joining edges omitted in the domain. The graph $H$ and the joining edges may vary. The length and the allowed mask remain fixed.

Use the following generating functions, writing $R_{\rm poly}$ for the polynomial named $R$ in the grid classification.
$$
\begin{aligned}
L&=(1-x)(1-x^3),&
s&=\frac{x+x^2}{L},&
b&=s+\frac1{1-x},&
u&=\frac{x^2s}{1-x-x^3},\\
W&=\frac{R_{\rm poly}}{Q}
=\frac{2x^{10}(1+x+x^2+4x^3+5x^4+3x^5+x^6)}
 {L^3(1-x-x^3)} .
\end{aligned}
$$

Define the five suffix series by the following table.

| Allowed mask $R$ | $S_R(x)$ |
|---|---|
| $7$ | $1$ |
| $5$ | $1/(1-x^3)$ |
| $3,6$ | $1/(1-x)+u$ |
| $1,4$ | $1+xb+(1+x^2)u$ |
| $2$ | $1+xb+2u/(1-x^3)$ |

Put
$$
d_{\ell,j}(R)=[x^\ell]S_R(x)W(x)^j,\qquad
A_R=\bigvee_{0\le j\le\lfloor\ell/10\rfloor}
\bigvee^{d_{\ell,j}(R)}S^{\ell+j-1}.
$$

**Theorem.** There is a based map $s_R:A_R\to U$, independent of $H$ and of the joining edges, such that $i(s_R*1):A_R*T\to X$ is the inclusion of a homotopy wedge summand. The section, a left inverse, and a complementary splitting can be chosen naturally in the based homotopy category for all inclusions fixing the grid. The join of the empty wedge, viewed as a point, is contractible. If $H$ is edgeless use $A_R*T=A_R$. For a nonempty realization of $T$ each sphere $S^{\ell+j-1}$ contributes a space of type $\Sigma^{\ell+j}T$.

With any fixed coefficient group, the image of $i_*$ contains the indicated homology of $A_R*T$ as a direct summand. Its entire image equals this summand after adjoining $|R|$ isolated vertices to $H$ and joining them privately to the respective rows. Additional joining edges preserve this equality if all the specified private edges are retained. Thus the formula is sharp for the incoming image with isolated vertices allowed.

**Compatibility of the incoming maps.** One can choose a single indexed sphere decomposition $\omega:\bigvee_{i\in I}S^{d_i}\to U$ and subsets $I_R\subseteq I$ for all seven masks so that $s_R$ is the restriction of $\omega$ to $I_R$. If $R\subseteq R'$ then $I_{R'}\subseteq I_R$. Section 5 proves that the optimal left inverses can be made natural under enlargement of the allowed mask for $4\le\ell\le10$ and fail to admit that extra naturality for every $\ell\ge11$.

The proof uses the labelled transitions of Sections 3–4 and the realization argument of Section 6 of *Matching complexes of three-row grids*. The unsuspended starting argument in [report.md, Section 4](report.md) suffices for $\ell\ge4$. A separate derivation below uses exactly the suspended realization of the original manuscript.

## 1. The arrow that controls all allowed attachments

Let $P_R\subset U$ consist of matchings that fail to cover all rows of $R$ in the last column. Base $U$ at an edge in the first column, so the same point belongs to every $P_R$. Put $V_R=U/P_R$ and $q_R:U\to V_R$. A useful form of the conclusion is the equivalence of arrows
$$
q_R\simeq
\left(A_R\vee B_R\xrightarrow{\mathrm{id}_{A_R}\vee0} A_R\vee C_R\right)
\tag{1}
$$
for finite wedges of spheres $B_R,C_R$. The image here is determined by the labelled inclusion $P_R\to U$.

For a labelled realization $Y$ define
$$
P_R(Y)=\bigcup_{a\in R}Y(7\setminus\{a\}),
$$
where $a$ ranges over individual bits. This is the union of all levels whose masks fail to contain $R$. Intersections of the displayed subcomplexes are levels. Thus a zigzag of level equivalences induces equivalences on these unions and on their quotient arrows by gluing. The construction commutes with based wedges. For the manuscript's suspended realization the basepoint arc lies in every proper union used here, so the corresponding quotient arrow is $\Sigma^3q_R$.

Consider one terminal state $Y$ reached on a path with $j$ positive-time returns to $J_7$. Put $d=\ell+j-1$. The shift before the common topological adjustment is $\ell+j-a(Y)$ by the potential in Section 7. In what follows the degrees are unsuspended. Add three everywhere if using the original suspended model. Each ordinary state is contractible or a wedge of $d$-spheres. Its proper union $P_R(Y)$ contains no cells labelled $7$.

For $A_k,B_k,D,G$, the proper cells lie in degrees $d-1,d$. For $E,J_S$ only degree $d$ can occur. For $C_k$ with $k\ge1$ they lie in degrees $d,d+1$ and are a subforest of a path. For $C_0$ there is at most one cell, of degree $d$. In the two-degree cases every boundary column is zero, a signed unit vector, or the difference of two unit vectors. This remains true when a level excludes the exceptional vertex of $A_k$ or a zero vertex is used in $B_k$. A differential of a retained generator cannot use a deleted vertex.

Every such matrix is totally unimodular. In a square minor, expand along a column with at most one nonzero entry. If no such column exists, each column has a $+1$ and a $-1$, so the sum of the rows vanishes. Induction gives determinants in $\{0,1,-1\}$. In particular the image of each cellular differential is primitive, meaning that the quotient by that image is torsion-free. The path subforest for $C_k$ has no top cycles.

It follows that $P_R(Y)$ is a wedge of spheres in degrees $d-1$ and $d$, allowing either family to be empty. Indeed the attaching maps between the two adjacent degrees are classified by their degree matrices by Hurewicz, since the bottom sphere dimension is at least two. Changing integral bases in source and target acts by wedge self-equivalences. Smith reduction gives only identity or zero entries, so the mapping cone splits into the asserted spheres. The subforest case has only the degree-$d$ spheres.

The inclusion $P_R(Y)\to Y$ is therefore determined by its map in degree $d$. Lower spheres map trivially, and maps between wedges of $d$-spheres are classified by the integer matrix in degree $d$. The following calculation proves separately that the **image of this inclusion** is primitive. Total unimodularity of individual differentials alone would not prove that.

## 2. Primitive images and the row table

Write $\rho_R(Y)$ for the rank of the cokernel of
$\widetilde H_d(P_R(Y);\mathbb Z)\to\widetilde H_d(Y;\mathbb Z)$.
For $A_k,B_k$ put $b_k=1+\lfloor(2k+2)/3\rfloor$ and $e_k=\mathbf 1_{k\equiv2\bmod3}$. The entries for the named states before reflection are

| $Y$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $A_k$ | $b_k$ | $b_k$ | $1$ | $b_k$ | $e_k$ | $1$ | $0$ |
| $B_k$ | $0$ | $e_k$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $C_k,D$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $E$ | $0$ | $0$ | $0$ | $1$ | $0$ | $0$ | $0$ |
| $G$ | $0$ | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $J_3$ | $1$ | $1$ | $1$ | $0$ | $0$ | $0$ | $0$ |
| $J_6$ | $0$ | $1$ | $0$ | $1$ | $0$ | $1$ | $0$ |
| $J_7$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |

For reflection across the middle row use
$\rho_R(\overline Y)=\rho_{\overline R}(Y)$, interchanging the columns $1,4$ and $3,6$. In particular the $A_k,B_k,G$ rows are unchanged, and $\overline E$ contributes at $1$ alone.

### The family $A_k$

Use the notation of the state tables. Write $\lambda=k\bmod3$, $p=\lfloor(2k+1)/3\rfloor$, and let $I$ be $\{1,\ldots,p\}$ except that it also contains $0$ if $\lambda=2$. For each vertex $v_i$, let $a_i$ and $g_i$ be the fillings at masks $3$ and $6$, respectively. The ordinary homology has basis
$$
w_i=[g_i-a_i]\quad(0\le i\le p),\qquad
w_{-1}=[\beta_0-a_0]\quad(\lambda=2).
$$
The relations are $[\beta_i-a_i]=w_{i-1}$ for $i\in I$. They follow from eliminating $\beta_i$ using the full-label relations for $i\ge1$.

For a singleton $R$, the union is a single level at $6,5$ or $3$. None has top homology. At $5$ a possible residual vertex occurs one degree lower and contributes nothing to the image.

For $R=3$ the union is $Y(6)\cup Y(5)$. The $g_i$ fill all vertices. The other edges give the independent cycles $\beta_i-g_i$, whose images are $w_{i-1}-w_i$ for $i\in I$. These are exactly the consecutive differences in the ordered basis. Their span is the kernel of the primitive functional sending every $w_i$ to $1$. Thus the cokernel is $\mathbb Z$, including the case $k=0$ with no differences.

For $R=6$ use $Y(3)\cup Y(5)$ with fillings $a_i$. The images are $w_{i-1}$ for $i\in I$, spanning a coordinate sublattice that omits exactly $w_p$. For $R=5$ use $Y(3)\cup Y(6)$, giving $w_0,\ldots,w_p$. This omits only $w_{-1}$ when it exists. For $R=7$ all the displayed basis cycles are present. All the images are primitive.

### The family $B_k$

Set $l=\mathbf 1_{\lambda=1}$, $a_i=\sum_{h=l}^i\alpha_h$, $g_i=\gamma_{i+1}$, and use $a_0=0$ if $l=1$. The same symbols $w_i$ denote the basis obtained by the two end relations and by eliminating $\beta_i$ for $i\ge1$ as in Section 4. At mask $3$ the cycles $\beta_i-a_i$ for $i\in I$ and $R_3-a_p$ map to $w_{i-1}$ and $w_p$. This is the full basis. At $6$ the cycles $\beta_i-g_i$ and $L_6-g_l$ map to the consecutive differences and $-w_l$. This is also an integral basis. For $l=1$ the anchor is $-w_1$ and the missing $\gamma_1$ is not used at $6$.

Thus whenever the allowed mask contains an outer bit, the proper union includes a level surjecting onto the ordinary homology. The only remaining case is $R=2$, for which the proper union is $Y(5)$. Its cycles $g_i-a_i$ for $0\le i\le p$ give precisely $w_0,\ldots,w_p$. When $l=1$ the exceptional $\gamma_1$ of mask $5$ gives $w_0$ by itself. The span is primitive and omits just the extra basis vector when $\lambda=2$.

### The remaining states

The states $C_k,D$ have zero ordinary homology. In $G$, the primitive generator $[e_1-e_2]=[e_6-e_2]$ is represented at each of $3,6$, whereas the level at $5$ has only $x_0,e_1$ and is acyclic. This gives the middle row alone. In $E$, either $x_5$ or $x_6$ maps to a generator of the ordinary group. Both are absent precisely when $R\subseteq5\cap6=4$, hence precisely at the nonempty mask $4$. Finally $J_S$ contributes one if and only if $R\subseteq S$. These arguments also prove primitivity for every remaining case.

### Consequence for the quotient arrow

By the preceding calculation the matrix of $P_R(Y)\to Y$ in degree $d$ reduces by integral basis changes to identities and zeros. Passing to its homotopy cofiber retains $\rho_R(Y)$ identity summands of $Y\to Y/P_R(Y)$ and kills the other source spheres. The remaining target spheres are suspensions of the unused domain spheres, hence have dimensions $d$ or $d+1$. The statement about the arrow follows by comparing mapping cones along the homotopy-commutative square, inserting the homotopy along a cone collar. Combining states proves (1) from the unsuspended level model.

### A common source basis for all seven arrows

In $A_k$, write $w_i^*$ for the dual basis. The images for masks $3,6$ are the kernels of $\sum_i w_i^*$ and $w_p^*$, respectively. For mask $5$ the image is the whole group unless $\lambda=2$, when it is the kernel of $w_{-1}^*$. Replacing $w_0^*$ by $\sum_i w_i^*$ in the dual basis is unimodular. All the listed functionals occur in that one basis, allowing repetitions when $p=0$. The other images are zero or the whole group. In $B_k$ the only possible proper nonzero image is already a coordinate sublattice, with missing coordinate $w_{-1}$. The remaining states have rank at most one. Reflection merely permutes the masks.

Use the resulting common primal basis to identify each ordinary state with a wedge of spheres. For each $R$ separately choose the basis on $P_R(Y)$ to map to the corresponding coordinate sublattice, allowing a kernel. The cofiber construction gives (1) with the same source coordinates for every $R$. The zigzag of levels also has the same map on the full level for every $R$. Consequently a single equivalence $\omega$ works on the grid. The containment $P_R\subseteq P_{R'}$ for $R\subseteq R'$ gives the reverse containment of the surviving index sets. On the surviving spheres the map $V_R\to V_{R'}$ acts by retaining the smaller index set and killing the other spheres of $A_R$.

Alternatively use the manuscript's suspended zigzag throughout this calculation. The quotient $V_R$ is simply connected, since it is equivalent to the matching complex with a private leaf at every row in $R$. Indeed the union of the corresponding closed stars is contractible, their intersections being stars of simplices. Collapsing the union gives $V_R$. The resulting graph contains a matching of size $\lfloor 3\ell/2\rfloor\ge6$. Both $U,V_R$ have homology vanishing below $\ell-1$ by the preceding suspended calculation, so they are $(\ell-2)$-connected. The source and target dimensions to be lifted are at most $\ell+\lfloor\ell/10\rfloor-1$ and $\ell+\lfloor\ell/10\rfloor$. For $\ell\ge4$ both are at most $2(\ell-2)$. Freudenthal therefore lifts the two suspended equivalences sphere by sphere and detects commutativity on each source sphere. This yields the same (1) without an assumption that the suspended zigzag has an unsuspended labelled inverse.

## 3. Counting a path ending in each row type

The path weight counts columns by $x$ and positive-time visits to $J_7$ by a separate variable $t$. A path with $j$ such visits has $j$ complete first-return pieces followed by a suffix with no return. A first-return piece has weight $W$ before marking the return by $t$. For example, writing $c=xs$ for the path-family series, multiplication of the four stages gives
$$
(2x^2s)\,\frac{x^3}{1-x-x^3}\,x(1+2xs)\,(xc)=W.
$$
The empty suffix has contribution one for every nonempty allowed mask. The suffix ending at $A_k$ has weight $x^{k+1}$. The aggregate weight at each of $J_3,J_6$ is $u$. Indeed the first arrival at each orientation has weight $x^2s$, followed by possible one-step changes of orientation and three-step returns preserving orientation. The two arrival weights are equal, so each solves $u=x^2s+xu+x^3u$.

From either orientation of this pair, ending at its corresponding $E$ adds two steps and ending at its $G$ adds three. Ending at the corresponding $B_k$ adds $4+k$ steps. The terminal $D,C_k$ have zero contribution. With $e(x)=\sum_{k\ge0}e_kx^k=x^2/(1-x^3)$, the row table now gives
$$
\begin{aligned}
 S_7&=1,\\
 S_5&=1+xe=\frac1{1-x^3},\\
 S_3=S_6&=1+\frac{x}{1-x}+u,\\
 S_1=S_4&=1+xb+u+x^2u,\\
 S_2&=1+xb+2u(1+x^3+x^4e)=1+xb+\frac{2u}{1-x^3}.
\end{aligned}
$$
In particular only **one** of the two $E$ orientations contributes for a given outer singleton. The bivariate series is $S_R/(1-tW)$, proving the claimed formula. The only terminal path with $j=0$ ending at $J_7$ has length zero. This explains why the full mask gives no bottom-degree contribution at positive lengths.

## 4. Naturality and sharpness

The argument of [report.md, Sections 2–3](report.md) applies with $P_R$ in place of $P$. For clarity, let $\alpha_R:U\to U_R^+$ add one private leaf per allowed row. The star collapse identifies this arrow with $q_R$. The simplicial map $X\to U_R^+*T$ sends every joining edge to its row's private edge and fixes all other edges. It extends $\alpha_R*1$ on $U*T$ and is natural for all allowed inclusions. Composing with the projection to $A_R$ joined with the identity gives the desired left inverse to $i(s_R*1)$.

For the wedge statement choose a projection $p:V_R\to A_R$ and a cellular complementary projection $r_0:U\to B_R$ from (1). Relative to $P_R$ compress $(pq_R,r_0)$ into $A_R\vee B_R$ by cellular approximation. Every mixed cell in the product has dimension at least $2(\ell-1)>\dim U$. This gives an equivalence $f:U\to A_R\vee B_R$ mapping $P_R$ into $B_R$. Take $s_R$ to be the restriction of the common cellular representative of $\omega$. The map $fs_R$ is homotopic in the product to the first wedge inclusion. Relative cellular approximation of that homotopy gives the same conclusion in the wedge, since $\dim A_R+1\le\ell+\lfloor\ell/10\rfloor<2(\ell-1)$. The case of an empty wedge is immediate.

Write $Z_R\subset X$ for all matchings whose grid part lies in $P_R$. Every matching containing a joining edge belongs to $Z_R$. Replace the first piece of the pushout
$$
X=(U*T)\cup_{P_R*T} Z_R
$$
by $(A_R\vee B_R)*T$ using $f*1$. This is a natural equivalence by the cofibration $P_R*T\hookrightarrow Z_R$. In the new pushout, $A_R*T$ meets the remaining space only in the contractible common cone $\{*\}*T$. The cone inclusions are cofibrations, so the result is naturally equivalent to the wedge of $A_R*T$ and $(B_R*T)\cup_{P_R*T}Z_R$.

Finally, $\ker i_*\subseteq\ker(\alpha_R*1)_*$ for any coefficients by the simplicial map to the private model. The private attachment to added isolated vertices realizes equality. In (1) the arrow is an identity on the specified part and null on the complementary source spheres, so its join with $T$ factors through the chosen section up to homotopy. This proves the image assertion, even in the presence of torsion. Additional joining edges preserve equality by composition.

## 5. The threshold for left inverses under enlargement of the allowed mask

Here naturality under enlargement uses the coordinate projections $A_R\to A_{R'}$ for $R\subseteq R'$, joined with the maps on tails. The nonexistence proof even allows arbitrary comparison maps on the optimal factors. The question concerns the left inverses alone. The common incoming sphere representatives restrict to smaller index sets as described above.

### The first obstruction

Take $\ell=11$ and a tail of three isolated vertices. Compare the private attachment at row $2$ with its two enlargements at rows $3$ and $6$ in mask notation. These are genuine inclusions of graphs. The private-star collapses commute with them, giving the two quotient maps
$$
V_3 \xleftarrow{h_3} V_2 \xrightarrow{h_6} V_6 .
$$
All three masks retain all twelve degree-eleven classes of $U$, by the suffix series and the grid rank series. Suppose that left inverses to the optimal incoming sections could be chosen naturally for this diagram. On integral homology in degree eleven, write them as $p_R:H_{11}(V_R)\to L_R$, with $L_R$ free of rank twelve. Then $p_R(q_R)_*$ is a split surjection between free groups of rank twelve and so is an isomorphism. Naturality would give comparison maps $t_a:L_2\to L_a$ satisfying $t_ap_2=p_a(h_a)_*$ for $a=3,6$. Precomposition with $(q_2)_*$ forces both $t_a$ to be isomorphisms.

Consider a return at ten followed by $J_7\to A_0$. On this terminal summand there is one bottom cell $v$ of label zero and two degree-eleven cells $\mu,\nu$ of labels $3,6$, with $d\mu=d\nu=v$. In $V_2$ the bottom cell is collapsed and the two cells give independent classes. The map to $V_3$ kills $\nu$, and the map to $V_6$ kills $\mu$. These assertions use the same level zigzag on the entire diagram and also follow from its cellular chains. Naturality would force $p_2$ to kill both classes. But $\nu-\mu$ is the image of a nonzero class of $U$, contradicting injectivity of $p_2(q_2)_*$. This obstruction does not depend on a choice of basis for the twelve incoming classes.

### The obstruction in every degree

For any field, in degree $d=\ell+j-1$, let $L=\operatorname{im}(q_2)_*$ and $K_a=\ker(h_a)_*$ for $a=3,6$, inside the homology of $V_2$. The obstruction is
$$
\mathcal O_d=\frac{L\cap(K_3+K_6)}{(L\cap K_3)+(L\cap K_6)}.
$$
Any proposed natural family of optimal left inverses forces $\mathcal O_d=0$. Indeed identify each optimal target with the incoming image in its own private model, using the isomorphism induced by the section. The maps $p_R$ become retractions onto those images. The comparison $t_a$ must be the restriction of $(h_a)_*$ to $L$ by naturality on the image. Consequently $p_2(K_a)\subseteq L\cap K_a$. Apply $p_2$ to the numerator to see that it lies in the denominator.

The level decomposition calculates all the maps on these homology groups simultaneously. Intersections and sums split over the resulting direct sums. A state with no incoming image in this degree contributes zero. For a state with a nonzero incoming image, the obstruction also vanishes if either $K_a$ contains that entire image. This disposes of $B_k,E,G,J_3,J_6$ and their reflections. A terminal $J_7$ has both kernels zero. In $A_k$ for $k\ge1$, the intersections $L\cap K_3$ and $L\cap K_6$ are the distinct hyperplanes cut out by $\sum_i w_i^*$ and $w_p^*$. They span $L$ over any field. The preceding two-cell calculation gives exactly one dimension for $A_0$. Therefore
$$
\dim\mathcal O_{\ell+j-1}=[x^{\ell-1}]W(x)^j.
$$
Indeed $A_0$ occurs precisely by a last step from $J_7$. The coefficient for $j=1$ is positive for every $\ell\ge11$.

### The positive direction through ten columns

For $4\le\ell\le10$ no terminal state is $A_0$. Use the unsuspended level zigzag, which induces a single natural zigzag on all the quotient arrows. It suffices to choose compatible projections from the quotients to the active spheres on each state. For $J_S$ the active quotients are the unchanged sphere, with identity comparisons. For $B_k,E,G$ and their reflections the only possible nonzero output occurs at a single singleton mask. The acyclic states require no choice.

In $Y=A_k$ with $k\ge1$, write $V_R(Y)=Y/P_R(Y)$. The arrows $q_1,q_4$ are equivalences since their respective collapsed levels are contractible. Use their inverses in the ordinary state coordinates. For each two-bit mask take any projection furnished by (1) in the common source coordinates. The output at $7$ is zero. The comparisons from $1,4$ automatically commute, as can be tested after precomposition with the corresponding equivalence.

It remains to handle $2\subset3,6$. The level $Y(5)$ has either no reduced homology or just a single class in degree $d-1$. Thus $V_2(Y)$ is a wedge of $d$-spheres, with at most one extra sphere beyond the image of $q_2$. On that image take the inverse to the chosen coordinates. On the extra sphere, if present, the two comparisons prescribe one integer each. Both can be realized at once because
$$
(\textstyle\sum_i w_i^*,w_p^*):\mathbb Z^{b_k}\longrightarrow\mathbb Z^2
$$
is split surjective for $k\ge1$. Maps between wedges of $d$-spheres are determined by these degrees. This supplies the required projection at $2$ and proves compatibility of all comparisons in the based homotopy category.

Finally the simplicial maps to the private models and the private-star collapses commute with enlarging the allowed mask, using fixed auxiliary leaf names. Joining the compatible quotient projections with the tail maps therefore gives the asserted left inverses on all attachments. The fixed-mask naturality of the main theorem is valid on both sides of this threshold.

## 6. Checks and consequences

At ten columns the ranks are as follows.

| Degree in the grid | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $9$ | 93 | 167 | 62 | 93 | 0 | 62 | 0 |
| $10$ | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

In particular a tail restricted to the middle row retains 167 bottom-degree spheres before joining with the tail, whereas the full mask retains none in that degree. For the two outer rows together, a single bottom-degree sphere survives exactly when $3\mid\ell$, by $S_5$. For adjacent pairs the identity $S_3=1+xS_1$ gives a further check.

The accompanying [check_rows.py](check_rows.py) uses no state tables or state transitions for its graph calculation. Run

    python3 check_rows.py --through 24 --direct 7

The integral test builds the complex by adjoining edges in a different order from the manuscript. It removes only unit pairs of equal boundary mask, which preserves all the unions defining $P_R$ and the associated quotients. Independent direct summands with literally identical matrices and labels after a degree translation are reused. For the ordinary boundary matrices of the full, proper and quotient complexes the program requires a zero residual after integral unit pivots. It stops with an inconclusive test if that condition fails. A second calculation enumerates all matchings at small lengths and eliminates binary boundary matrices directly, with no intermediate reductions.

For either test let $C$ be the augmented grid complex graded by matching size, $P$ its proper subcomplex for $R$, $D=C/P$, and $r_q$ the rank of a differential out of degree $q$. The rank of the image in topological degree $q-1$ is
$$
\dim D_q-r_q(C)+r_q(P)-r_{q+1}(D).
$$
Indeed the image of the cycle group has rank $\dim Z_q(C)-\dim Z_q(P)$, and the image of the boundaries is exactly $B_q(D)$. The stated run agreed for every mask and degree through 24 columns integrally and through seven columns by direct binary enumeration, including the first two-return cases in the integral check. The program also computes the binary dimensions of $\mathcal O_d$ for every length from four to 24. For this test the kernels are the images of the cycle spaces of $P_3/P_2$ and $P_6/P_2$ in $V_2$ by exactness. The dimension at eleven columns in degree eleven is two. These calculations test the formulas. The proof of the natural homotopy splitting is the argument above.
