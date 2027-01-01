# Referee report on *Matching complexes of three-row grids*

**Verdict.** The written arguments establish the claimed classification for the open three-row Cartesian grid and the wedge summand for each allowed attachment. I found no substantive mathematical defect. I recommend one clarification of the auxiliary cellular calculation in `verification.tex`, lines 135–140. The main proof does not use that calculation. The source locations below refer to the 1 January 2027 text.

The distinction between the conclusions is important.

* The marked-sphere construction alone disproves the proposed single dimension for **every** $n\ge10$. It detects two primitive ten-dimensional classes already in $M_{10}$. It does not by itself give the entire homotopy type.
* The written transition calculation gives free integral homology in precisely the stated degrees. The separate realization and desuspension arguments do give the homotopy type. In particular the single dimension holds exactly at lengths 1 through 9, and $M_{10}\simeq\bigvee^{273} S^9\vee\bigvee^2 S^{10}$.
* The attachment theorem is an unstable wedge decomposition for each fixed attachment. It gives a lower bound on summands of the specified types. It does not identify a simultaneous choice of desuspended maps for different graphs.

These conclusions survive removal of the computer calculations and formal verification. I checked the mathematics in the TeX sources. I did not review software, bibliographical priority or the contents of external certificates. Sections 7 and 8 below give independent checks of the two finite examples.

## 1. Direct obstructions

**`signed.tex`, lines 5–65.** The sign includes the empty face. For a disjoint incoming and outgoing pair the vertical contribution is one minus the number of available vertical edges. Summing over the *incoming* orbit at a fixed outgoing representative gives the stated six rows. The full vector at step 16 in numerical mask order $0,\ldots,7$ is
$$
 (1369,-5739,-5151,1932,-5739,1371,1932,1605).
$$
The next empty coordinate is $-320$, and the preceding empty coordinates agree with the list. The cofactor and determinant of $I-xB$ are $1-x-x^3+x^4$ and $1-2x-2x^3+4x^4+2x^5+x^6$. The normalized Euler obstruction at 17 is valid, with no implication that 17 is the first failure.

**`witness.tex`, lines 21–30 and 44–88.** The two alternating four-cycles of vertices $E_j,O_j$ bound the triangulated annulus in the text. The caps use the diagonals $04$ and $15$. Within each of the twelve triangles the three grid edges are disjoint. The five disjoint supports use $8+8+8+3+3=30$ grid vertices. Marking $025$ in the three cycles and the right path edges leaves precisely the eight listed uncovered vertices, with no horizontal or vertical adjacency. This checks maximality in the *whole grid*. In particular $F_+$ covers all three vertices of column 10. The private edges in column 4 distinguish the two signs. Each sphere has $12^3\cdot2^2=6912$ top simplices. Dual evaluation on its marked simplex is a unit, with the other evaluation zero.

**`witness.tex`, lines 90–117.** A ten-column piece has only the middle vertex free on the left and none on the right. Alternation on each run of single columns prevents uncovered adjacencies at all other seams. The first different letter starts at the same column in both words, even when the numbers of letters differ. A private edge distinguishes the two signs. Against a single column, a marked edge crossing the first cut of a long piece is absent from the entire later join. Thus no earlier deletion removes any simplex needed for a later sphere. The one-skeleton stays connected, since two incident grid edges involve three vertices and some edge of a fixed four-edge matching misses all three. For a restored facet of dimension $d$, one can also view the restoration as adjoining its whole $S^d$ along the complement of the open facet. This complement retracts from a sphere punctured at one interior point and is contractible. The subcomplex inclusions are cofibrations, so the pushout gives the asserted wedge. The letter count is $2^j\binom{n-9j}{j}$.

**An additional direct check of `continuations.tex`, lines 130–144.** The same geometric proof works at every $\ell\ge10$ if one restricts to words ending in a long piece. It gives
$$
 \bigvee_{j=1}^{\lfloor\ell/10\rfloor}
 \bigvee^{\,2^j\binom{\ell-9j-1}{j-1}}
 \Sigma^{\ell+j}\mathcal M(H)
$$
as a summand for every allowed attachment, with the paper's edgeless convention. Indeed each such marker covers the last column and has link $T=\mathcal M(H)$. Distinct markers cannot have a common coface since they are distinct facets in the old grid. Delete their cofaces in the same order and restore in reverse. The attaching subcomplex $\partial\Delta(F_w)*T$ lies in the surviving contractible $(V_w\setminus\mathring F_w)*T$. Restoration attaches the contractible $\Delta(F_w)*T$ and splits off the suspension of the former subcomplex. For nonempty $|T|$ the former subcomplex realizes $S^{\ell+j-2}*|T|\simeq\Sigma^{\ell+j-1}|T|$. When $T=\{\varnothing\}$ the simplicial join leaves the first factor unchanged. This calculation recovers the two summands at ten and all $2^j$ shortest-return summands at $\ell=10j$. The return calculation and topological argument below account for the larger general coefficients.

## 2. Chain input and its range of validity

**`chains.tex`, lines 12–91.** The size grading is one above the usual simplicial dimension. The moving label is the subset of occupied vertices of the *current* column. The old and new copies of a row must be distinguished until the old bit is forgotten. Each horizontal copy has a single new label. An old map of degree $a$ extends without a sign horizontally and with $(-1)^a$ on the vertical copies. Direct subtraction of the two graded compositions cancels the horizontal-deletion terms and the cone-base terms. This proves preservation of labelled inverse homotopies. Translation by $r$ changes the horizontal sign by $(-1)^r$, exactly cancelled by multiplying copy $H$ by $(-1)^{r|H|}$, also on the verticals over that copy. Reflection requires the permutation sign of the chosen horizontal coordinates.

**`chains.tex`, lines 99–172.** Replacing old boundaries $d_Xu$ by full boundaries $du$ is triangular in horizontal size with identity diagonal. Both changes respect label containment. In the splitting $K\oplus Z$ the formula for the section is correct, since $d_K f=-f d_Z$ and $d_K h_K+h_K d_K=1$. In the quotient each substitution raises old degree by one. A degree-zero old boundary contributes the positive correction $\partial h\partial$, and there are no representatives in old degree two. This explains both the sign and the truncation of the reduced differential. The separate two-term splitting uses injectivity to fill $dy$ in $K(S)$, then surjectivity to represent $[z+a]$ there. The corrections lie in $K$, so simultaneous changes for several pairs are triangular as claimed.

**`states.tex`, lines 11–45 and 47–157.** The three parameter rows for $k=3v,3v+1,3v+2$ have $(p,l,s_k)=(2v,0,2v),(2v+1,1,2v+1),(2v+1,0,2v+2)$. For $A_k$, eliminating the positive-index $\beta_i$'s and using $a_i$ as fillings leaves $g_i-a_i$ and the stated optional extra cycle. The restrictions at 3 and 6 are acyclic. The only residual vertex at 5 occurs for residue zero. For a negative two-bit representative, the second deletion gives the filling at the smaller bit minus the one at the larger bit. On $a'_0,g'_0$ in residue zero the first deletion contributes $-z,+z$ respectively. Among the two-bit representatives in residue one only $b'_0$ remains at index zero. The three new vertex orders, the two retained end generators over $w_p$, and the $s_k$ unused copies of each vertical label follow. This includes $A_0$.

**`states.tex`, lines 159–315.** In $B_k$ the positive-index $\beta_i$'s and the two ends can be eliminated using distinct unit coefficients. At mask 6 the consecutive differences together with $-w_l$ give an integral basis even for $l=1$. Then $\gamma_1$ is a cycle of label 5, absent at 6. At mask 5 only the optional $w_{-1}$ is missing from the image. The first deletions of the full mask have signs $+,-,+$ at $6,5,3$. The second give $\beta_i-g_i,g_i-a_i,a_i-\beta_i$ at $1,2,4$, before the representative signs. In residue zero the filling $L_6$ instead of $g_0$ gives both $\delta z=0$ and $\delta u_0=e_1(w_0)-e_2(w_0)-z$. The lift of $z$ in lines 239–242 has zero full differential. The extra vertical pairs have the right labels for the two-term splitting. In particular the first sum in lines 302–304 skips $\gamma_1$ when $l=1$. For $B_0$ there are no surplus pairs.

**`states.tex`, lines 317–425.** $C_0$ has restriction homology only at 3 and gives $C_1[1]$. For positive $k$ the proper restrictions are forests. Each old vertex joins two runs and a run contains at most two successive old vertices. Thus the incidence graph is a path, including the one-edge case. Of its $k+1$ vertices, $\lceil k/3\rceil$ have colour 2. Keeping one of the other verticals leaves $k-\lceil k/3\rceil=c_k$ surplus full-mask cycles. For the intermediate states the residual horizontal masks are $0,4$ for $J_3$, $5,6,7$ for $D$, $0,1,2$ for $E$, and $0,1,4,3,7$ for $G$. In the last case the second-order correction enters the explicit basis change. With the displays in lines 415–421 one gets $\delta u=y+a-c$, hence $d(u+\mathsf v_3c)=y+a-\mathsf v_3w$. The lower expression has label contained in 3. No assumption that a second-order term is invisible at a future boundary is needed.

The exact input used below is the **labelled** equivalence for each row of `states.tex`, lines 16–23, together with the terminal homologies in lines 26–29 and the displayed generator labels. A collection of separate ranks for eight restrictions would not supply the required map.

## 3. Series and first returns

**`series.tex`, lines 19–84 and `introduction.tex`, lines 33–89.** Iterating a family contributes one factor $x$ per stay. Substitution gives
$$
 F=1+xb+2x^2sU,\qquad
 (1-x-x^3)U=1+x^2+x^3+x^4b+x^4(1+2xs)C,\qquad C=xtcF.
$$
Clearing $L^3$ yields the displayed $P,Q,R$. The expansion is legitimate first in $\mathbb Z[t,t^{-1}][[x]]$, and the resulting rational form has no negative $t$-powers. At $t=0$, $1+xb$ has all coefficients positive and the rest is nonnegative. The nonnegative coefficients and leading term $2x^{10}$ of $R/Q$ prove the exact support and the top coefficient at multiples of ten. The comparison of dimensions in the two-copy corollary adds eleven to each original dimension. Expanding the transitions independently through 20 reproduces the introductory table, including the negative Euler values at 17 and 20.

**`continuations.tex`, lines 26–54.** For a shift-zero arrow the potential increases by one, and for a shift-one arrow it stays unchanged. Every shift-two arrow decreases it by one except $C_k\to J_7[2]$, whose potential stays zero. The exponent is therefore precisely a visit to $J_7$. The two possible orientations at the first family exit give $2x^2s$. The reflected $J_3,J_6$ states have identical continuation counts, so any ordered sequence of one- and three-step loops before the three-step exit gives $x^3/(1-x-x^3)$. From $G$ the direct or $B$-mediated exits contribute $x(1+2xs)$. The last factor is $xtc$. Their product is
$$
 t\,\frac{2x^7sc(1+2xs)}{1-x-x^3}=tR/Q .
$$
Concatenation is unique at successive returns. A path of length $\ell$ with $j$ returns ending at $J_7$ has total shift $\ell+j$ because the potential telescopes. The first two nonzero coefficients of $R/Q$ are 2 at 10 and 10 at 11. The two additional rank contributions at 11 end in $A_0$, as stated.

## 4. Realization and compatibility across sublevels

**`geometry.tex`, lines 10–51.** The positive-dimensional cells of the source begin in degree $d\ge2$. A degree vector prescribes the map of a $(d+1)$-cell into the permitted $d$-spheres. At a top-cell label $s$, the $(d+1)$-skeleton of the sublevel has the same $H_d$ as the eventual sublevel, namely zero. Its $(d-1)$-connectivity and Hurewicz make it $d$-connected. Hurewicz one degree higher then realizes every prescribed top cycle. Equality in top homology of this skeleton is equality of cellular cycles, since there is no higher boundary group in the skeleton. The construction works also at $d=2$.

**`geometry.tex`, lines 53–94.** The crucial target is the actual sublevel skeleton $Y(s)^{(i)}$. All these spaces have no nonbasepoint cells below dimension two, so the relevant skeleta are simply connected. Reduced homology below $d$ vanishes in $Y(s)^{(d)}$ by the sublevel isomorphism. Successive Hurewicz isomorphisms make that skeleton $(d-1)$-connected. The prescribed bottom $f$-cycle is thus represented by a based sphere, with equality of chains by top-dimensional injectivity. For $i=d+2$ one also needs $H_d(Y(s)^{(d+1)})=0$, precisely the extra vanishing at the labels where a top cell is to be mapped. No vanishing at incomparable labels is needed.

For $i=d+1,d+2$ put $B=Y(s)^{(i)}$ and $A=Y(s)^{(i-1)}$. The pair is $(i-1)$-connected by cellular approximation and $A$ is $(i-2)$-connected. In particular $i\ge3$ and the relative Hurewicz map has no fundamental-group quotient to account for. A relative disk representing $f(e)$ has boundary Hurewicz image mapping to $df(e)$ in the cellular chains of $A$. The existing attaching map followed by the constructed lower map gives $f(de)$ there. The injection $H_{i-1}(A)\hookrightarrow C_{i-1}(A)$ and the absolute Hurewicz isomorphism show that the two *based* boundary maps are homotopic. A collar with image in $A$ changes the representative to one agreeing pointwise on the boundary and preserves its relative class.

This gives a single cellular map. A cell of label $u$ occurring at two incomparable levels has already been mapped into $Y(u)$, inside both levels. Thus the verification gives strict sublevel compatibility. Homological Whitehead supplies a homotopy equivalence at every level. There is no appeal to simultaneous choices of inverse homotopies on overlaps.

**`geometry.tex`, lines 96–127.** For an added edge $e$, the compatible cells are the sublevel on the complement of its endpoints. The reduced cone respects wedges and sends a based level equivalence to a level equivalence. This follows at an allowed level $U$ from the two old levels $U\setminus e,U$, the cone homology sequence and simple connectivity. At a forbidden level no new cone cell is included and the old sublevel is unchanged. Forgetting bits and adding fresh bits simply reindex the old levels. Orienting cone coordinates from apex to base gives $d(ez)=z-e\,dz$. Adding $4,2,1$ in that order puts the coordinates first in increasing order. Moving them past degree $q$ contributes $(-1)^{q|H|}$. Leaving the vertical coordinate first recovers exactly the chain convention.

**`geometry.tex`, lines 129–176.** Before the outer suspensions, the two poles give the basepoint and the empty-face cell. A nonempty face of size $k$ contributes the open simplex times the open interval, of dimension $k$. The new simplicial cone over the suspended compatible complex becomes the reduced cone on collapsing the arc to the base pole. At every level allowing the edge the arc is a contractible subcomplex of the finer triangulation. At a forbidden level its intersection is only the base pole. No distinct points of such a level are identified. The closed suspended face of size $k$ has dimension $k$, and its cone has dimension $k+1$. This proves cellularity even in the coarser suspension structure. For $D=\{\varnothing\}$ the compatible suspension has two poles and the same argument applies to the two-edge path through the new vertex. Two outer reduced suspensions add two dimensions and commute with the reduced cone by the smash-product description.

The initial fictitious sphere has label 7, so the compatible *based space* for each first horizontal is just the basepoint. Its reduced cone adds nothing. Forgetting the old bits yields the empty-face sphere of label zero. This separates the fictitious input from the genuine empty simplicial face. The graded comparison has a total shift of three from ordinary simplicial dimension.

**`geometry.tex`, lines 178–240.** The reduced outputs of the width-two rows $A_k,J_3,E,G,B_k$ have only full-mask cells at the maximum degree and zero homology in their lowest possible degree at the full mask. In the $G,B_k$ rows the extra $C_0[2]$ and reflected copies are acyclic there. The outputs of $J_7,D,C_k$ have width at most one, including $C_0$. All common shifts are at least two. The source for the realization lemma is the wedge on the small side of **one** transition. The inverse direction of the labelled chain equivalence provides its map to the raw column. The latter can have cells below the source's bottom degree and far above its top degree. The proof only uses the target's specified low homology and simple connectivity. This avoids any width assumption on an iterated direct sum.

After forgetting labels, every state is simply connected with zero or free single-degree reduced homology. Hurewicz and homological Whitehead identify it with a point or a wedge of spheres. The pole interval through any chosen vertex in a nonempty input is a contractible subcomplex. Collapsing it gives the reduced suspension up to pointed equivalence, including for disconnected inputs. The comparison arrows are based maps of CW complexes with basepoint subcomplexes, so pointed inverses can be used after forgetting labels. This gives the required wedge for $\Sigma^3|M_n|$.

## 5. Returning to the original grid

**`geometry.tex`, lines 242–280.** For $c(q)=\lfloor(q-1)/2\rfloor-1$ the induction uses $c(q-2)=c(q)-1$. When $q=3,4$ the attaching link need only be nonempty. For $q=5,6$ it is connected, which suffices for van Kampen. In higher degrees the cone sequence preserves the required homology vanishing and simple connectivity gives the rest by successive Hurewicz isomorphisms. A snake path supplies the matching used for $n\ge4$. I checked the eight lists for $n=3$ in the specified columnwise order. In each of the first five lists $89$ is disjoint from every other listed edge. In the sixth and seventh lists $47$ joins $12,23$, the edge $14$ joins $23$, and each remaining vertex joins $47$ or $12$. In the last list $12$ joins $56,36,45,69$, and $14,23,25$ each join this component.

**`geometry.tex`, lines 282–307.** With simple connectivity established, the homology range gives $(n-2)$-connectivity. For a $b$-connected space with $b\ge1$ the suspension map is onto in degree $2b+1$. The bound $\lfloor3n/2\rfloor-1\le2n-3$ holds from $n=3$, including equality at 3 and 4. The required degree increases by one under suspension and the bound increases by two. Thus every sphere map giving the suspended homology basis lifts all three times. Naturality of reduced homology suspension supplies an integral basis after the lifts. Their wedge map is a homotopy equivalence by simple connectivity. The two small inputs are separate. At $n=1$ there are two points. At $n=2$ the three perfect matchings have private codimension-one faces, so collapsing their triangles gives a connected graph. The seven vertices and eleven edges before these collapses leave seven vertices and eight edges, hence rank two.

## 6. Arbitrary attachments

**`continuations.tex`, lines 56–71.** After the common shift, the selected $J_7$ copies are spheres of dimension $\ell+j+2$. No joining edge adds a nonbasepoint cell to such a summand, even after several previous joining edges. Once the grid bits are forgotten, installing the internal edges of $H$ is the $(\ell+j)$-fold suspension of the empty-face construction. The cone operation respects wedges, so the other summands remain separate. For $H$ with an edge, the collapse of the chosen pole interval works regardless of the number of components of $\mathcal M(H)$. For an edgeless graph, including a graph with no vertices, the construction gives the sphere of dimension $\ell+j+2$ before desuspension. The claimed summand of $\Sigma^3X$ follows, with a based section and retraction up to homotopy.

**`continuations.tex`, lines 73–96.** The matching bound with $s\le3$ joining edges is
$$
 m+r\le\nu(G)\le r+\max_{0\le s\le3}\left(s+\left\lfloor(3\ell-s)/2\right\rfloor\right)=h+r.
$$
For $r\ge1$ the first factor of $A$ has connectivity at least $c(r)+\ell+1=a$, including $r=1,2$ where the original matching complex need only be nonempty. For $r=0$ the first sphere has dimension $\ell$ and $a=\ell-1$. Both dimension estimates follow from $2c+1\ge m+r-3$, $2a+1\ge2\ell+r-1$, $m\ge\ell+\lfloor\ell/10\rfloor+2$ and $h\le2\ell$. For the strict inequality I get exactly
$$
 a+c+2-(h+r-1)=\ell+1-h+
 \begin{cases}
 \lfloor(m-1)/2\rfloor & r\text{ even},\\
 \lfloor m/2\rfloor & r\text{ odd}.
 \end{cases}
$$
Its minimum is one, attained precisely at $\ell=11$ and even $r$. This endpoint is genuine. With three isolated vertices joined separately to the three last-column vertices at $\ell=11$, a perfect matching of the first ten columns and the three joins give $\dim X=17$ and $a+c+2=18$.

**`continuations.tex`, lines 98–127.** Freudenthal makes the unit $Z\to\Omega\Sigma Z$ $(2b+1)$-connected. The relative groups of its mapping cylinder vanish through that degree, so a based finite CW domain of dimension at most $2b+1$ admits the indicated homotopy lift by cellular induction relative to its basepoint. Only the domain needs this cell-by-cell induction. The bound persists for two further suspensions. Apply it separately to $(D,Z)=(A,X)$ and $(X,A)$. The lifted composite $ps$ induces the identity in integral homology by naturality, so it is a pointed homotopy equivalence. Replacing $p$ by $(ps)^{-1}p$ adjusts $ps$ to the identity up to homotopy.

A retraction alone would not establish a wedge. Here $C_s$ is simply connected with reduced homology the quotient by $s_*$, hence $c$-connected. The first possible tensor term for $A\wedge C_s$ is in degree $a+c+2$ and the first possible torsion-product term is one degree higher. The product and wedge are simply connected. Relative Hurewicz gives the vanishing needed to compress $(p,q)$ into the wedge. Equivalently, replace the two factors by pointed homotopy equivalent CW models with one vertex and no positive cells below $a+1,c+1$ respectively. Every product cell outside the wedge then has dimension at least $a+c+2$. The image of the finite domain projects into finite subcomplexes of these models. Cellular approximation on their product gives the same compression by the strict dimension bound. The two projections give an isomorphism on reduced homology, since the kernel of $q_*$ is $s_*\widetilde H_*(A)$ and $p_*$ is inverse there. Homological Whitehead finishes the unstable splitting, including for torsion in $H_*(\mathcal M(H))$.

## 7. Finite cellular check and one clarification

**`verification.tex`, lines 126–150.** The recursion is valid for a choice of CW model at every step. A nonempty edge set with an isolated vertex of its conflict graph has contractible matching complex. Otherwise deleting the chosen edge leaves a nonempty complex. An empty link adds an isolated vertex, exactly the formal $zU(\varnothing)$. For a nonempty link use the homotopy pushout, transporting its inclusion to a cellular map between the two models. The cone segment over the chosen vertex is a contractible subcomplex even if the map identifies several vertices. Its collapse leaves the deletion's basepoint and gives one shifted cell for every other link cell.

**Suggested clarification at lines 135–140.** The sentence “The image can be in any component” is safe if it means the cell count works whichever component contains the image. The map must still represent the transported inclusion. For instance take $S=\{ab,ac,ad,be\}$ and delete $be$. The deletion consists of three points and the link of two distinct points. Sending both link points to the same deletion point would create a loop and change the component count. I suggest the wording “Use a cellular approximation of the link inclusion transported through the two homotopy equivalences. The image of the distinguished link vertex need not lie in the component of the deletion basepoint.” This makes the valid inference explicit.

### An independent short certificate for lengths 1 through 10

Here is a complete choice rule for the recursion. Number the graph vertices down columns from 0 through 29. In each column with vertices $a,b,c$ list $ab, a(a+3), bc, c(c+3), b(b+3)$, omitting edges that go past the right boundary. Use the last $n$ columns of the fixed grid. Normally choose a lowest-degree vertex of the live conflict graph and delete a highest-degree neighbour of that vertex, breaking both ties by earliest edge. There are two exceptions and their reflections in the middle row. On columns 4 through 10 with $a_4,a_5$ removed, delete $a_8b_8$. If $a_8,b_8$ have also been removed, delete $c_6c_7$. In this sentence the row letters and one-based column numbers follow the manuscript.

The following self-contained verifier encodes those four exceptions as live-edge masks. It uses no rank table, cancellations, or prior deletion records.

```python
from functools import lru_cache
from collections import Counter

E = []
for a in range(0, 30, 3):
    b, c = a+1, a+2
    E += [(a,b), (a,a+3), (b,c), (c,c+3), (b,b+3)]
E = [e for e in E if max(e)<30]
A = [{j for j,f in enumerate(E) if i!=j and set(e)&set(f)}
     for i,e in enumerate(E)]
special = {0x7fffffce0000:35, 0x7f437fce0000:28,
           0x7fffff398000:37, 0x7f11ff398000:26}

@lru_cache(None)
def U(S):
    if not S:
        return Counter({0:1})
    d = {i:len(A[i]&S) for i in S}
    q = min(S, key=lambda i:(d[i],i))
    if d[q]==0:
        return Counter()
    i = min(A[q]&S, key=lambda j:(-d[j],j))
    i = special.get(sum(1<<j for j in S), i)
    assert i in S
    T = S-{i}
    return U(T) + Counter({k+1:v for k,v in U(T-A[i]).items()})

for n in range(1,11):
    print(n, sorted(U(frozenset(range(5*(10-n),47))).items()))
print(U.cache_info().misses)
```

There are 351 distinct arguments of $U$ including terminal calls. For lengths 1 through 9 the results are $u_n z^n$ with $u_n=1,2,5,9,16,31,55,94,163$, and at ten the result is $273z^{10}+2z^{11}$. The rule already certifies the first nine wedges by degree. At ten the two marked sphere classes force the kernel of the differential on the two ten-cells to have rank two. Its target is free abelian, so the differential is zero. The nine-skeleton is a wedge of nine-spheres and Hurewicz kills each attaching map. This gives a second route to the threshold independent of the general classification.

**Other numerical checks, `verification.tex`, lines 18–59 and 74–112.** Unsigned transfer gives $47\,177\,097$ and $16\,841\,658\,983\,944$ matchings at ten and seventeen. One old generator of mask $S$ contributes $2^{3-|S|}+2^{|S^c\setminus3|}+2^{|S^c\setminus6|}$ raw cells. In numerical mask order this is $(12,7,8,5,7,4,5,3)$. Summing the displayed generators over the 308 inputs gives $288\,721$. The gap argument is sound given the asserted dependence of the padded matrix entries on truncated periodic gaps. For a two-matrix product each old summation index leaves at least two original blanks on one side of the cut, so every changed gap in its two factors stays in the periodic range. The new block contributes the same increment at the next insertion. At most three gaps and two marked positions imply that all gaps of size at most $3+2d$ give $N\le11+6d$. The base count is
$$
 2\left(\sum_{N=2}^{17} N^2+2\sum_{N=3}^{17}N^2\right)
 +\sum_{N=2}^{29}N^2+6=19\,248.
$$
These arithmetic checks do not certify the external arrays or their implementation. The direct written transition proofs avoid that dependency.

## 8. Independent integral check of the complete-graph example

**`continuations.tex`, lines 146–155 and `verification.tex`, lines 61–72.** The stated complete-graph group and the proposed generator can also be verified by hand.

In the disjointness graph of pairs of a seven-element set, a cycle of length at least six splits into shorter closed walks by joining vertices three steps apart through a common neighbour. The two pairs use at most four elements, leaving a disjoint pair available. Triangles bound simplices. A chordless pentagon uses only five elements, since each pair meets exactly its two nonconsecutive pairs at distinct endpoints and those five intersections are distinct. The remaining pair cones it off. Chorded cycles split along their chords. Thus $H_1$ is generated by the chordless rectangles
$$
 Z(a,b,c,d,e,f,g)=(ab-bc)*(de-ef),
$$
where the letters permute the seven elements and $g$ is unused.

Multiply $Z$ by the sign of the displayed permutation to get $W$. Swapping $a,c$ or $d,f$ reverses the respective difference. Swapping $b,g$ reverses the first difference in reduced degree-zero homology on $a,b,c,g$, because $ag$ is disjoint from $bc$ and $gc$ from $ab$. Joining the bounding chains with the second cycle proves the corresponding homology identity. The same holds for $e,g$. Interchanging the two triples reverses the oriented join. Consequently $W$ depends only on the unordered pair of disjoint edges $ac,df$. The even permutation $(a\,b)(c\,g)$ replaces $ac$ by $bg$ without changing the class, as $ba-ag$ is homologous to $ab-bc$ on those four elements. For fixed $df$, disjointness on pairs of the five remaining elements is connected. Hence $W$ is independent of $ac$. By symmetry and connectivity on seven elements every $W$ is the same. Cycling $a,b,c$ and adding the three difference chains gives $3W=0$.

For a nonzero evaluation identify the seven elements with $\mathbb Z/7$. Write a pair uniquely as $v(i,d)=\{i-d,i+d\}$ with $d\in\{1,2,4\}$. Define an alternating edge cochain over $\mathbb F_3$. For an oriented edge from $v(i,d)$ to $v(j,e)$, write $t=(j-i)/d$ in $\mathbb Z/7$. When $e=d$, give it value $1$ for $t=1,3$ and $-1$ for $t=-1,-3$. From $v(i,d)$ to $v(j,2d)$ give values $-1,0,1$ for $t=0,2,-2$ respectively. These are precisely the disjoint cases, up to reversal.

For the triangle checks call $d$ the type. Translate centres and divide by a common $d$ as needed.

* For three equal types the centres are a translate of $\{0,1,4\}$, with boundary sum $3$ in a suitable cyclic order.
* For two types $1,2$, if type 1 repeats put the type-2 centre at zero. The repeated centres are $2,-2$, with boundary sum zero. If type 2 repeats put the type-1 centre at zero. The other centres are $0,2$ or $0,-2$, with boundary sums $0,-3$ respectively.
* For distinct types in cyclic order the normalized offsets are $2u,2v,2w$ with $u,v,w\in\{-1,0,1\}$ and $u+2v+4w=0\bmod7$. The only possibilities have $u=v=w$, so the three values coincide.

The cochain is therefore closed modulo three. Around $12,45,23,56,12$ the offsets are $-1,3,-1,-1$, with evaluation $-2=1\bmod3$. This proves $H_1(\mathcal M(K_7);\mathbb Z)=\mathbb Z/3$ with the claimed generator. Two elevenfold suspensions give the asserted direct summand $(\mathbb Z/3)^2$ in degree 12 for every allowed attachment.
