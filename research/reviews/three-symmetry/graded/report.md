# Independent referee report on the three grid symmetries

## Verdict

The all-length graded characters are correct under the stated labelled chain transitions. The proof works over the integers. A short direct acyclicity argument below dispenses with the sign test on infinitely many Euler pairings. It also identifies the two exceptional odd phases precisely. They are values of the phase function equal to zero, and need not mean vanishing homology.

The character of each order-two subgroup admits an integral refinement. Every positive-excess row action is a free integral group module. In all three actions the number of rank-one summands is the absolute trace, except possibly for column reversal in even length at even excess. There is an explicit formula in this last case. The three decompositions concern restrictions to the three cyclic subgroups separately. A simultaneous signed permutation basis already fails at length four.

The only starting inputs used are the labelled transitions, state descriptions, shift and return conventions, and freeness of the grid homology. All degrees below are matching sizes. Subtract one for the dimension of reduced simplicial homology.

## 1. Cutting, sliding and signs

Let $r$ denote either the identity or the interchange of the outer rows. Denote the occupied mask of $x$ by $S(x)$. For the untwisted even seam $\mathcal E(X,Y)$ use generators $(Z,x,y)$ with $Z$ a subset of horizontal seam edges avoiding both occupied masks. For the odd seam $\mathcal O(X,Y)$ let $Z$ be a matching of central verticals and left and right horizontals, avoiding $S(x)$ on the left and $S(y)$ on the right. In both complexes put $Z$ first and use the tensor order $Z,x,y$. Thus for $t=|Z|,\ q=|x|,\ b=|y|$ the three boundary signs are $1,(-1)^t,(-1)^{t+q}$. Central deletions use inclusions, with their own alternating signs.

A degree-$a$ labelled map of the left input lifts with sign $(-1)^{at}$ and one of the right input with sign $(-1)^{a(t+q)}$. The graded commutator with the differential is the lift of the original commutator. This proves preservation of labelled homotopies in either variable. Direct sums are preserved separately.

There is a chain isomorphism
$$
\mathcal E(TX,Y)\ \cong\ \mathcal O(X,Y)\ \cong\ \mathcal E(X,TY).
$$
Write $H,K$ for the left and right horizontal choices, $V$ for the central vertical, and $h,k,v$ for their sizes. The source on the left has order $K,V,x,H,y$ and the one on the right $H,x,V,y,K$. To pass to $V,H,K,x,y$ multiply by $(-1)^{k(v+h)+qh}$ on the left and by $(-1)^{v(h+q)+k(q+b)}$ on the right. Adjacent swaps of blocks have their usual degree-product sign. This checks all signs also when the half generators are abstract chains. For a twist put $rY$ on the right in physical row coordinates, carrying its ordered basis along. If physical sorting is used instead, include the sorting sign on its horizontal row masks.

The convention that translations leave matrices unchanged matters. For both seams the isomorphism
$$
\mathcal E(X[u],Y[v])\longrightarrow\mathcal E(X,Y)[u+v]
$$
multiplies $(Z,x,y)$ by $(-1)^{ub}$ with $b$ the *unshifted* degree of $y$. Only the third boundary sign must be repaired. The same formula holds with $\mathcal O$. Under equal translations $u=v=d$, exchange of the halves thus becomes the unshifted exchange multiplied by $(-1)^d$, since
$$
(q+d)(b+d)+db+dq\equiv qb+d\pmod2 .
$$
This point prevents losing a sign when passing from a diagonal state to the original grid.

## 2. A phase proof without an Euler sign argument

Use types $0,\ldots,7$ in order $J_7,A,J_3,D,E,G,B,C$, with reflections and indices retained. Put $a=1$ on $A,D,G,B$ and $0$ otherwise. A child $W[h]$ of $TY$ satisfies
$$
h+a(W)=1+a(Y)+[W=J_7].
$$
Set
$$
P(i,j)=\lfloor(i+j)/8\rfloor,\qquad
U(i,j)=[i+j\ge7]-[(i,j)\in\{(1,6),(6,1),(4,4)\}].
$$

For either independent reflection of each argument, six elementary vanishing statements suffice. Put $L_S(X)=\mathcal E(X,J_S)$. Then $L_7(X)=X$ and for a two-bit mask $S$ one has
$$
L_S(X)=\operatorname{Cone}\big(X(S)\hookrightarrow X\big).
$$
Indeed only the horizontal edge in the complementary row is available, and its boundary is the base. It follows that the following are acyclic.

* $\mathcal E(J_7,C_k)$ is the ordinary complex $C_k$.
* $\mathcal E(D,J_3),\mathcal E(G,J_3),\mathcal E(B_k,J_3)$ are cones of homology isomorphisms. The same inclusions at mask $6$ are isomorphisms.
* $\mathcal E(A_k,C_0)$ is the cone, up to the tensor-order sign, of $L_7(A_k)\to L_3(A_k)$. Its map is a homology isomorphism since $A_k(3)$ is acyclic. The reflected case uses $A_k(6)$.
* $\mathcal E(E,G)$ is the cone of $G\to L_5(G)\oplus L_6(G)$ with the two signs of the boundary in $E$. The first projection is a homology isomorphism because $G(5)$ is acyclic. The second target is acyclic because $G(6)\to G$ is a homology isomorphism. Reflection replaces $6$ by $3$ if needed.

For clarity, the table lists *every* possible discrepancy in
$$
P(i,\operatorname{type} W)+[W=J_7]=U(i,j)
$$
when $W$ is a child of $TY$ and $Y$ has type $j$. Entries in the right column are pairs $(X,W)$, up to independent reflection.

| $Y$ | Possible children, omitting shifts and multiplicities | Discrepant pairs |
|---|---|---|
| $J_7$ | $A_0$ | none |
| $A$ | $A',J_3$ | $(B,J_3)$ |
| $J_3$ | $D,J_6$ | $(G,J_6)$ |
| $D$ | $E$ | none |
| $E$ | $G,J_3$ | $(E,G),(D,J_3),(G,J_3)$ |
| $G$ | $B_0,C_0$ | $(A,C_0)$ |
| $B$ | $B',C_0$ | $(A,C_0)$ |
| $C$ | $C',J_7$ | $(J_7,C')$ |

Primes denote the successor in a family. A missing child of multiplicity zero causes no problem. The index zero in $(A,C_0)$ is essential.

Now induct on the first input, proving for every second input at once that $\mathcal E(X,Y)$ has free homology supported in size $a(X)+a(Y)+P(i,j)$. For $X=J_7$ this is the ordinary state homology. Assuming the statement for $X$, expand $\mathcal O(X,Y)$ through $TY$. The table shows that it has free homology supported in size
$$
1+a(X)+a(Y)+U(i,j).
$$
Expand the same odd seam through $TX$. Every shifted child pairing is a direct summand on homology. By symmetry of $U$ the table with inputs exchanged shows that each child has the required even phase or is already acyclic. Its homology is free as a summand of a free abelian group. All states are reached by iteration, allowing reflection of the resulting statement for the first input and the second input together. This proves both purity claims. Zero homology is allowed in every support assertion.

The proposed Euler route is also valid. Its normalized pairing is
$$
\sum_{S\cup T=7} v_X(S)v_Y(T),
\qquad
v_X(S)=\sum_{S(x)=S}(-1)^{|x|-a(X)}.
$$
The alternating sum over allowed seam subsets vanishes unless their available set is empty. The vectors are affine in $u$ for $k=3u+\lambda$. In the mask basis $e_S$ their slopes for $A,B,C$ are respectively
$$
2(-e_0+e_3+e_5+e_6-e_7),\quad
2(-e_0+e_1+e_2+e_4-e_7),\quad
e_1+e_2+e_4-e_3-e_5-e_6.
$$
For $C_{3u}$ the coefficient of $e_3$ is $1-u$, valid also at $u=0$. The accompanying test takes the three residue bases and their slopes, with both reflections, and checks the sign of every bilinear coefficient. The direct proof above explains why no computer check is necessary.

## 3. Graded column reversal and half-turn

Write $n=2m+\epsilon$ and let $g$ be column reversal $C$ or half-turn $H$, so $r$ is respectively the identity or the outer-row interchange. Identify the right half by transporting the left half via $g$. Use the same labelled decomposition map on both halves in these coordinates. On the right this means its $r$-transport. The resulting map of seams commutes with $g$ on chains. It induces an isomorphism on homology by the two-variable homotopy property. An equivariant inverse homotopy is unnecessary.

Index summands by actual copies of paths, retaining multiplicities. Off-diagonal pairs of copies are exchanged by $g$, so their homology has trace zero and is free over $\mathbb Z[C_2]$. This holds even for two different copies of the same labelled state.

A diagonal copy ending at $W$ after $j$ returns has translation $d=m+j-a(W)$. Put
$$
s=\begin{cases}
[\operatorname{type}(W)\ge4], & \epsilon=0,\\
[\operatorname{type}(W)\ge5], & \epsilon=1.
\end{cases}
$$
Its possible total size is $n+2j+s$ by the phase calculation. The odd exception $(E,E)$ enters here. The chain Lefschetz sum over the size grading has half contribution $(-1)^{|x|+d}$ for the diagonal pair $x,x$. A fixed central matching with $t$ edges and $o$ orbits contributes $(-1)^t(-1)^{t-o}=(-1)^o$. Consequently the trace in excess $2j+s$ is
$$
(-1)^{m+j+\epsilon+s}\sum_S v_W(S)w_g(S).
$$

The four central weights have elementary interpretations.

* For even $C$, all available rows are fixed individually. The sum over subsets vanishes unless $S=7$.
* For even $H$, available rows form orbits of $r$. A nonempty set of orbits gives zero. Thus $w_H=[S\in\{3,6,7\}]$.
* For odd $C$, a reflected horizontal pair shares a central vertex. The empty matching and the two single verticals give $1-2=-1$.
* For odd $H$, the two verticals cannot occur as a pair. A fixed nonempty matching is one horizontal pair from a free outer row on the left and its opposite on the right. Two such pairs cannot coexist. This gives $w_H=|S\cap\{1,4\}|-1$.

With $p=\lfloor(2k+1)/3\rfloor$, $b=b_k$, $s_k=\lfloor(2k+2)/3\rfloor$ and $c=c_k$, the inner sums, before the displayed parity factor, are as follows.

| $W$ | even $C$ | even $H$ | odd $C$ | odd $H$ |
|---|---:|---:|---:|---:|
| $J_7$ | $1$ | $1$ | $-1$ | $1$ |
| $A_k$ | $-p$ | $p+2$ | $-b$ | $b$ |
| $J_3$ | $0$ | $1$ | $-1$ | $0$ |
| $D$ | $-1$ | $0$ | $0$ | $0$ |
| $E$ | $-1$ | $0$ | $-1$ | $0$ |
| $G$ | $-1$ | $0$ | $-1$ | $-1$ |
| $B_k$ | $-p-2$ | $-p$ | $-b$ | $-b$ |
| $C_k$ | $-1$ | $-s_k$ | $0$ | $-c-1$ |

All entries are invariant under reflection of the state.

## 4. The row involution over the integers

Write $R$ for interchanging the top and bottom rows. A reflected chain map $f$ sends each label $S$ into the level $\bar S$, and is equivalently a labelled map into the reflected target. At each step conjugate the reflected map by the labelled chain equivalence and a labelled homotopy inverse. Its square is the identity up to labelled homotopy. Applying any remaining powers of $T$ preserves this relation, using the reflection isomorphism with the sorting sign on horizontal edges. The translation comparison $(-1)^{u|H|}$ commutes with row reflection.

In the decomposition
$$
TA_k\simeq A_{k+1}[1]\oplus J_3[2]^{s_k}\oplus J_6[2]^{s_k}
$$
the sum $P$ of the last two groups of copies is invariant for the transferred map, already at the chain level. A map from $J_a[2]$ into the first summand would give a degree-one cycle in $A_{k+1}(\bar a)$. There are no such nonzero cycles, as this level is acyclic and has no cells of degree two. The map on $P$ interchanges its two groups of copies since $3,6$ are incomparable masks. The diagonal blocks are zero *before* any additional powers of $T$, and these zero maps stay zero. There is no need to claim a vanishing theorem for arbitrary maps of the future descendants.

The transferred map is block triangular. Squaring it shows that the diagonal maps square to the identity up to homotopy on the corresponding summands. Apply the remaining powers of $T$ and take homology in a fixed degree. The $P$ part is an invariant free $\mathbb Z[C_2]$-module, because it is a sum of two free abelian groups exchanged isomorphically. It splits equivariantly. Indeed for an invariant inclusion $P_0\simeq\mathbb Z[C_2]^b\subset L$ with free abelian quotient, extend the projection onto the identity coefficients to a homomorphism $\pi:L\to\mathbb Z^b$. The formula
$$
x\longmapsto \pi(x)+R\,\pi(Rx)
$$
is an equivariant retraction. Here the quotient is free abelian because it is the other homology summand before the action is considered. Thus the same procedure can be iterated on the first diagonal block.

At length $n>0$ the only remaining piece is $A_{n-1}[n-1]$, whose homology is in size $n$. The following describes every reflected homotopy involution on this last piece. Drop the common shift. On the free vertex group let its matrix be $M$. There is no degree-one filling of a generator of mask $0$ or $2$ within its own mask, so the homotopy-square identity on vertices is the actual identity. In particular $M$ is invertible over the integers.

Let $a_i,g_i,\beta_i,w_i$ be the fillings and basis classes of the state description. The boundary is injective on degree one in each of the levels $3,6,5$. A reflected map carries $a_i$ to the $g$-filling of $Mv_i$, carries $g_i$ to the $a$-filling of $Mv_i$, and carries $\beta_i$ to the $\beta$-filling of $Mv_i$ when $i\in I$. The last condition forces $Mv_i$ to lie in the span of the $v_j$ for $j\in I$. If $\rho$ denotes the induced involution on homology, the filling relations give
$$
\rho w_i=-\sum_{j=0}^p M_{ji}w_j\quad(0\le i\le p),
\qquad
\rho w_{i-1}=\sum_{j\in I}M_{ji}(w_{j-1}-w_j)\quad(i\in I).
$$

Identify $v_i$ and $w_i$ with $z^{p-i}$ in their respective polynomial groups. In residue two include $w_{-1}=z^{p+1}$. For $1\le i\le p$ the relations say
$$
Mv_{i-1}=(1-z)Mv_i.
$$
The degree bound on $Mv_0$ forces $Mv_p$ to be constant, and invertibility forces that constant to be $\sigma=\pm1$. The second relation with $i=0$ handles $w_{-1}$ in residue two. Therefore
$$
\rho f(z)=-\sigma f(1-z)\quad\text{on }\mathbb Z[z]_{\le s_k}.
$$
With $u=z(1-z)$ take the pairs $zu^a,(1-z)u^a$ whenever $2a+1\le s_k$ and append $u^{s_k/2}$ when $s_k$ is even. This is an integral basis. Replacing the second member by the sum gives one polynomial of each degree with leading coefficient $\pm1$. Every pair is regular, after changing one sign if necessary. There is one leftover rank-one action exactly for $n\not\equiv2\bmod3$.

For its sign use the ordinary size-graded Lefschetz sum on the original grid. No vertical can be in a row-invariant matching, as the two verticals in a column intersect. The middle horizontal path and the paired outside paths give independent matchings of a path on $n$ vertices, each orbit weighted $-1$. Their sum is $f_n^2$ where $f_0=f_1=1$ and $f_n=f_{n-1}-f_{n-2}$. This is $[n\not\equiv2\bmod3]$. All other summands have zero trace. Hence
$$
\operatorname{Tr}(R\mid H_{n+e})=(-1)^n[e=0][n\not\equiv2\bmod3].
$$
Every positive excess is regular and the bottom size has only the stated possible extra rank-one term. The artificial length zero has the trivial action in size zero.

## 5. Elementary involution lattices and a bounded Tate calculation

Let $L$ be a finite rank free abelian group with involution $g$. Define
$$
\delta_g(L)=\dim_{\mathbb F_2}\big(\ker(1+g)/\operatorname{im}(1+g)\big)
\quad\text{on }L/2L .
$$
The quotient notation means the homology of the square-zero map $1+g$. Let $L^+,L^-$ be the two integral eigensublattices. Then $2L\subset L^+\oplus L^-$, and $L/(L^+\oplus L^-)$ maps injectively to each $L^\pm/2L^\pm$ by $1\pm g$. For example, if $(1+g)x=2y$ for $y\in L^+$, then $x-y\in L^-$. Choose a basis of the common quotient and integral bases $e_i,f_i$ of $L^+,L^-$ reducing to the two images of this basis in their first $r$ slots. This is possible by lifting elementary row additions and permutations over $\mathbb F_2$. Then $L$ is obtained by adjoining $(e_i+f_i)/2$ for $1\le i\le r$, as follows from $2x=(1+g)x+(1-g)x$. Each new vector and its $g$-translate form a regular summand, and the remaining basis vectors give trivial and sign summands. It follows that if $d=\operatorname{rank}L$, $\tau=\operatorname{Tr}(g)$, and $\delta=\delta_g(L)$, then the respective multiplicities of the trivial, sign and regular modules are
$$
(\delta+\tau)/2,\qquad(\delta-\tau)/2,\qquad(d-\delta)/2.
$$

For a finite bounded complex $K$ over $\mathbb F_2$ with a chain involution, form a double complex using every integer column $h$, the chain degree $q$ in the bounded direction, and differential $d+N$ with $N=1+g$ lowering $h$ by one. Total degree is $h+q$. Denote its total complex by $\mathbb T(K)$. In every total degree there are only as many possible terms as the number of chain degrees of $K$. Both increasing filtrations, by $q$ and by $h$, are exhaustive and finite in each total degree. More explicitly, if $b\le q\le c$ and total degree is $n$, then $n-c\le h\le n-b$. The widths are uniformly bounded, differentials of sufficiently large page index vanish, and the finite filtrations give the associated graded of total homology. There is no completion or limit issue. All total homology groups repeat by horizontal translation.

Three consequences will be used.

1. Taking $d$ first, an ordinary acyclic complex has acyclic totalization. Equivariant quasi-isomorphisms induce isomorphisms on total homology, by their cones. If ordinary homology is concentrated in a single degree, the next page is the homology of $N$ acting there and no more differentials are possible. For the integral free, pure blocks above the dimension in each total degree is therefore exactly $\delta_g$ of that block's integral homology.
2. Taking $N$ first, a complex of free $\mathbb F_2[C_2]$-modules has zero total homology. In a permuted basis only fixed basis elements survive this first operation.
3. For a bounded complex $U$ and the exchange on $U\otimes U$, total homology in each degree identifies naturally with the direct sum of the ordinary homology groups of $U$. A homogeneous cycle $z$ is sent to $z\otimes z$, placed in the appropriate column. The cross term of a sum is $N(z\otimes z')$, hence a total boundary. If $z=du$, the total differential of $u\otimes du+u\otimes u$ in the appropriate two columns is $du\otimes du$. Thus the assignment is well defined and natural. A chain projection onto representatives of homology, tensored with itself, is an equivariant quasi-isomorphism over the field. For zero differential the diagonal basis proves that the assignment is an isomorphism.

## 6. Diagonal integral comparison for the column involutions

In this section reduce mod two. Signs of translations and permutations disappear. The character sign has already been determined in Section 3. In each diagonal block the defect equals the absolute value of its entry in the table there.

### Even length

For a diagonal state $W$, use the identification of the two half bases by $g$. Project the seam complex onto the quotient $Q$ retaining only empty seams and basis pairs $x\otimes y$ for which
$$
S(x)\cup rS(y)=7.
$$
The kernel is a subcomplex. Decreasing a label cannot make a noncovering pair cover, and a nonempty seam can occur only for noncovering pairs. Filter the kernel by the sum of the half degrees. Its associated complexes are the augmented simplex complexes on nonempty sets of available rows and are acyclic. The projection is an equivariant quasi-isomorphism. The differential of $Q$ is the projected tensor differential.

Take $N$ first in $\mathbb T(Q)$. The surviving basis is $x\otimes x$ for those $x$ satisfying $S(x)\cup rS(x)=7$. These have even half-degree sum, hence $d_1=0$. With $\pi$ the projection from the tensor product, the first lift of the boundary is supplied by
$$
d(x\otimes x)=N\pi(dx\otimes x),\qquad
d\pi(dx\otimes x)=\pi(dx\otimes dx).
$$
The second equality yields the $d_2$ differential after taking $N$ homology. Off-diagonal terms cancel in pairs and each remaining coefficient is its own square in $\mathbb F_2$. This is the original single-half differential projected to qualifying basis elements. Qualifying cells in every state occupy at most two consecutive degrees. The corresponding half-degree sums thus differ by at most two, so all $d_r$ for $r\ge3$ vanish.

For $C$ only label $7$ qualifies. All such cells have the same degree within each state. For $H$ the qualifying labels are $3,6,7$. In $A_k$ the $p$ projected relations are independent among the $2p+2$ lower generators. In $D,E,G$ a single pair cancels. In $B_k$ the two end relations map onto the two qualifying lower cells, leaving $p$ upper classes. In $C_0$ a pair cancels. In $C_k$ for $k\ge1$ the path edges of labels $3,6$ and the extra cell of label $7$ give $s_k$ cells in degree one by the three residues of the colour word. The point states are immediate. The defect rows in state order are
$$
C:(1,p,0,1,1,1,p+2,1),\qquad
H:(1,p+2,1,0,0,0,p,s_k).
$$

### Odd length

For $C$ keep only the central matchings without horizontals. This invariant subcomplex is $W\otimes W$ tensored with the augmented complex of the two single verticals. The latter has trivial action and homology of rank one. Every omitted basis vector belongs to a free orbit, so the quotient has zero Tate homology. The defect is $\dim H(W)$.

For $H$ write $U_i=W(7-i)$ for $i=1,4$ and $B=W\otimes W$. In the full seam complex keep the following invariant subcomplex $P$.

* Keep the entire empty-center sector $B$.
* For each $i=1,4$ let $\Delta_i$ be the simplex with two vertices corresponding to the left horizontal in row $i$ and the right horizontal in row $r(i)$. Keep $D_i=U_i\otimes U_i\otimes\widetilde C(\Delta_i)$ in the seam, including the empty face of this augmented simplex. Its two singleton faces are retained only over $U_i\otimes U_i$ in this construction.

Both choices are closed under all differentials. The involution exchanges the two simplex vertices and exchanges the half factors. Its fixed nonempty central matchings are precisely the two possible full horizontal pairs. A fixed total basis element over such a pair has the same half basis element on both sides and therefore lies in $D_i$. Thus the quotient by $P$ has free orbits. In particular, singly occupied horizontal sectors omitted from $P$ cause no problem.

The intersection of $D_i$ with $B$ is $U_i\otimes U_i$, and $D_1\cap D_4\subset B$. Hence the exact Mayer–Vietoris sequence of complexes is
$$
0\to \bigoplus_i U_i^{\otimes2}
\longrightarrow B\oplus D_1\oplus D_4
\longrightarrow P\to0.
$$
The first arrow sends $(u_1,u_4)$ to $(u_1+u_4,-u_1,-u_4)$ with the specified inclusions. Each $D_i$ is ordinary acyclic because its simplex is augmented. Totalization is exact degreewise. The preceding diagonal identification and its naturality turn the long exact sequence into a kernel and cokernel count for
$$
H(U_1)\oplus H(U_4)\longrightarrow H(W).
$$
In each total degree the defect is the sum of the two dimensions. The state descriptions give $1,b_k,0,0,0,1,b_k,c_k+1$ in order. In detail, the map is from zero for $J_7,A_k$, a single isomorphism for $J_3,E$, zero between zero groups for $D$, and the sum of two isomorphisms for $G,B_k$. For $C_k$ both source ranks are the numbers of runs of the path after omitting one outside colour, the target is zero, and the sum for $k=3u,3u+1,3u+2$ is $2u+1,2u+1,2u+2$. For $C_0$ one restriction gives the lone point.

### Assembling the result

Sum the absolute values of the individual diagonal contributions to obtain the defect in a given excess. Off-diagonal blocks contribute zero defect. By the signs in the table, for $H$ in both parities and $C$ in odd length all the nonzero contributions in a fixed excess have the same sign. The same holds for $C$ in even length at odd excess. In even length $2m$ and even excess $2j$, the positive entries before the parity factor are exactly the terminal $J_7$ copies. Their number is $d_{m,j}$ in the return formula. Thus
$$
\delta_C(2m,2j)=2d_{m,j}-(-1)^{m+j}\tau_C(2m,2j).
$$
In every other case $\delta=|\tau|$, including the row involution. The multiplicities of the three indecomposable cyclic lattices now follow from Section 5.

For example, at $n=24$ and excess two, rank $5048$, the column action has trace $-28$ and defect $32$. The decomposition is two trivial, thirty sign and $2508$ regular summands. This is the first discrepancy between defect and absolute trace. Indeed the first positive return needs ten steps, followed by at least two more to reach an $A_k$ with $p>0$ or a $D$. At $n=30$ and excess two, rank $3604032$, the trace is $308$ and the defect is $652$.

A stronger simultaneous signed permutation statement is false. At $n=4$ the rank is nine, the traces of $R,C,H$ are $1,-1,3$ and the defects are $1,1,3$. In a simultaneous signed permutation basis the defect of each involution would count its fixed basis lines. The four-group orbits of lines have size one, two or four. Since a two-element orbit has either zero or two lines fixed by an involution, there must be exactly one common fixed line. Its $R,C$ signs must be $+,-$, forcing $H$ to act by $-$ there. But every $H$-fixed line would have to carry $+$ since its trace equals its positive defect. This is a contradiction.

## 7. Optional rational summation

The result yields rational generating functions without additional recurrences. Let $z$ mark half-length and $u$ count returns. Use the polynomials $Q,R$ of the rank theorem and the state series $s(z)=\sum_{k\ge0}s_kz^k$. Define
$$
D_*=\frac{Q(z)}{Q(z)-uR(z)},\qquad
J_*=\frac{2z^2s(z)}{1-z-z^3}\,D_*.
$$
Counting copies, including reflections, the terminal prefix series are
$$
D_*,\quad z^{k+1}D_*,\quad J_*,\quad zJ_*,\quad z^2J_*,
\quad z^3J_*,\quad z^{k+4}J_*,\quad
z^{k+4}(1+2zs(z))J_*
$$
in state order. The factor of $J_*$ counts entry through $A$ and returns to the type $J_3$ in one or three steps. For each parity, substitute $z=-x^2$, $u=-t^2$ and multiply the state term by $(-x)^\epsilon(-t)^s$ and the corresponding table entry. Sum over the states and the parities. The result weights length by $x$ and excess by $t$. For defects use $z=x^2,u=t^2$, positive factors $x^\epsilon t^s$ and the absolute values of the table entries. All entries in the state index are affine on residues modulo three. The row trace series, with artificial length zero, is $(1-x)/(1+x^3)$.

## 8. Reproducibility and scope of the tests

The five Python files require only the standard library and use ordinary assertions. Run from their containing directory without interpreter optimization.

### A. Finite certificate and edge-orbit counts

Run **python3 seam_check.py 100**. The sign test checks 2116 ordered bilinear coefficients, counting repetitions for uniform indexing. The separate graded-sum test enumerates invariant matchings by a monomer-dimer recurrence on vertex orbits. Reject any edge orbit whose members intersect and retain parallel choices as distinct. Two admissible edge orbits are compatible exactly when their projected vertex sets are disjoint. Give each selected orbit weight $-1$. This method does not use the state transitions in the independent count. For every $0\le n\le100$ the count agreed with the alternating sum of graded traces for the identity and all three involutions. All four simultaneous rational-character multiplicities were nonnegative integers. Alternating sums by themselves would not check the distribution among the degrees.

### B. Full grid without a cut

Run **python3 morse_grid.py 1 2 3 4 5 6 7 8 9 10 11**. The last two lengths take substantially longer than the earlier ones. The calculation makes no cuts and uses neither the labelled transitions nor the phase result.

In the line graph of the grid edge set choose the first available edge $p$ as a pivot. A matching with no neighbour of $p$ present is paired by toggling $p$. The remaining matchings are partitioned by their first neighbour of $p$, which is then forced. Remove its closed neighbourhood along with all earlier neighbours of $p$ and recurse. Leaves with empty residual edge set are critical. In a gradient step inserting a pivot, deleting a generator other than an earlier forced edge produces another upper member of a pair. Deleting an earlier forced edge changes the first differing choice to a later neighbour or to the final branch with no neighbour. Thus the elimination is triangular.

More algebraically, the component of the boundary from upper matched generators to lower matched generators is triangular with diagonal $\pm1$. Let $h$ be its inverse on lower generators, zero on upper and critical generators. Then $h^2=0$ and $hdh=h$. For a critical generator $c$ the lift is $I(c)=c-hdc$. Projection is the critical part of $1-dh$, and the reduced differential is $Pdc$. The signed edge permutation $g$ acts on this reduced complex by $PgI$. The implementation evaluates these formulas recursively, checks $d^2=0$ and commutation with $d$ integrally, and checks the involution relations and $RC=H$ on homology over both tested fields.

Over the odd prime $1000003$ the trace is lifted to the unique integer in the rank bound. Over $\mathbb F_2$ the rank of $1+g$ gives the defect. Freeness of the original integral homology justifies reduction to both fields. The complete calculation agreed through length eleven. The two largest lengths gave the following results. Every defect in this table is the absolute value of the corresponding trace.

| length | critical generators, all sizes | excess | rank | $R$ | $C$ | $H$ |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 363 | 0 | 273 | 1 | 9 | $-15$ |
| 10 | 363 | 1 | 2 | 0 | $-2$ | 0 |
| 11 | 656 | 0 | 444 | 0 | $-16$ | 4 |
| 11 | 656 | 1 | 12 | 0 | 0 | 0 |

### C. Full central matrices from raw halves

Run **python3 raw_halves.py 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15**. This separately enumerates all matchings of a half-grid and cancels pairs only when the two exact boundary masks agree. It uses no normal form from the transition theorem. The calculation keeps the complete central complex on the reduced halves. The two eigenspaces in odd characteristic use signed permutation orbits. In characteristic two the mapping-cone boundary
$$
\begin{pmatrix}
d_q & (1+g)_{q-1}\\
0 & d_{q-1}
\end{pmatrix}
$$
has rank $\operatorname{rank}d_q+\operatorname{rank}d_{q-1}+\operatorname{rank}(1+g\mid H_{q-1})$, by eliminating the two boundary blocks. This computes the defect without the Tate argument. The test agreed for both $C,H$ in all degrees at $1\le n\le15$. At length thirteen the half starts with $31687$ matchings and reduces to $105$ generators, giving $112715$ generators in the central complex. The bottom rank is $1137$ with $C,H$ traces $29,-5$. The next rank is $144$ with traces $-2,-2$.

At length fifteen the half starts with $196785$ matchings and reduces to $205$ generators. Each central complex has $437419$ generators. The two ranks are $2739,1134$. The $C$ traces are $-47,8$ and the $H$ traces $5,10$.

### D. Graded actions in larger lengths

Run **python3 generic_columns.py 10 11 13 20 21 24 25 30 31 44**. This test appends one column to an explicit chain matrix in the order old generators, horizontal edges, vertical edge. It cancels equal-label pivots by Gaussian elimination and splits only the connected components of the graph of the nonzero differential entries. Identical coordinate matrices are stored with multiplicity. It uses no prescribed state families, no phase lemma and no Tate calculation.

For each actual component its diagonal seam undergoes the two direct matrix computations in test C. Distinct components exchange with zero trace and zero defect, which is the only diagonal reduction used by this test. The odd-characteristic computation counts eigenspace dimensions, so taking the difference of their integer dimensions does not require a bound on the trace. At an odd prime the two projectors $(1\pm g)/2$ split the localized lattice, and freeness of integral homology identifies its reduction with the homology over the field.

The following larger even-length comparisons include the first exceptions to the absolute-trace rule for excess two and excess four. The defect is calculated by actual mapping-cone ranks.

| length | half components with multiplicity | largest component | excess | $C$ trace | $C$ defect | $H$ trace | $H$ defect |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 24 | 544 | 101 | 2 | $-28$ | 32 | $-56$ | 56 |
| 30 | 2610 | 131 | 2 | 308 | 652 | 1440 | 1440 |
| 44 | 170217 | 202 | 2 | 58626 | 124254 | $-274994$ | 274994 |
| 44 | 170217 | 202 | 4 | 216 | 224 | 312 | 312 |

### E. Transported row map

Run **python3 row_columns.py 16**. During incremental Gaussian cancellation transport the reflected chain map itself. For an upper pivot $u$ with normalized boundary $v+z$, the quotient kills $u$ and replaces $v$ by $-z$. The section of a surviving generator $b$ of the degree of $u$ replaces $b$ by $b-[db:v]u$. Apply these same operations to the source and target of the reflection. Each new map is checked for the reflected label condition and chain compatibility. No hypothesis about the triangular structure of a transferred row action is built into this test.

Over the odd field subtract the two boundary traces from the trace on the corresponding chain group. Over the binary field use the same cone rank formula as in test C, which needs only a chain map inducing an involution on homology. Both computations agreed for all degrees through length sixteen. In that length the reduced matrix has $36947$ generators, and the two ranks are $4191,2822$ with row traces $1,0$ and defects $1,0$.

Run **python3 row_columns.py --triangular 20** for the longer variant. At each step make a directed graph with both orientations of every nonzero differential entry and one arrow for each nonzero entry of the transported reflection. The strong components give a direct sum of chain complexes with block triangular reflection. Future column operations preserve this ordering if reductions are chosen separately on the diagonal blocks. The diagonal of the square is the square of the diagonal, so the induced diagonal maps on homology are involutions. Traces add. For the binary defect, the rank of a triangular matrix is at least the sum of its diagonal ranks. The sum of the diagonal defects therefore bounds the actual defect from above. In every tested degree this upper bound already equals the rank modulo two and is consequently sharp. At length twenty the ranks are $21394,68696,4$, and the row trace and defect vanish in all three sizes.

These finite computations check the derivation from several directions. The all-length result follows from the integral arguments in Sections 1 through 6.
