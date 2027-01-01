# Independent referee report on the direct topological proof

**Recommendation on the assigned proof.** Accept the mathematics of the direct four-column start, the labelled realization lemma, the diagram induction and the main attachment theorem. I found no substantive error in these arguments. My suggested edits below concern precision and the visibility of a few short logical steps. The supplementary computation is an independent certificate at four columns. The general proof remains a mathematical argument.

**Scope.** I used the frozen `geometry.tex`, `chains.tex`, `states.tex`, `series.tex`, `continuations.tex` and the notation in `main.tex`. I did not consult other project material. The marker construction, the introductory definitions of the expanded polynomials and the bibliography are absent from this packet. My verdict on the optional marker argument is conditional on its stated geometric input. I checked the relevant classical results separately.

## 1. The labelled realization lemma

**Lines 3–39.** The example involving the cup square in the complex projective plane correctly identifies the problem. The assumptions on the source fix a single distinguished zero-cell, no other cells below degree $d$, and based attaching maps. The target can have extra vertices. All coefficients are integral. The quantifier on the vanishing condition is essential. For a test, take two labels $a<b$. At $a$ use $S^2\vee S^4$ and $\mathbb{CP}^2$ with their usual cells. In each space attach a 3-cell at $b$ by degree one on the 2-sphere. The labelled chains agree, and full $H_2$ vanishes. The two levels at $a$ still have different cup products. This breaks the variant that checks only full homology while allowing top cells at proper levels. The manuscript avoids this obstruction precisely where it invokes a full-mask check.

**Lines 41–51.** The $d$-skeleton is a wedge of $d$-spheres. A vector of degrees can be represented by a based sphere map into the prescribed subwedge. At a top label $s$, the $(d+1)$-skeleton already computes $H_d(C(s))$. It is $(d-1)$-connected and hence $d$-connected by Hurewicz. Its degree $d+1$ homology is the actual kernel of its top differential. A representing sphere therefore gives exactly the prescribed cellular column. This also covers an empty set of cells in one or more of the degrees.

**Lines 53–60.** For $Y_s^d$, the inclusion into $Y(s)$ preserves path components, fundamental groups and homology in degrees below $d$. This follows by adding only cells of dimension at least $d+1\ge3$. The homology hypotheses and simple connectivity imply $(d-1)$-connectivity, including the endpoint $d=2$. Every desired bottom cycle is represented exactly by a based sphere, since there are no higher boundaries in that skeleton. Multiple vertices in the target cause no problem in these degrees.

**Lines 62–78.** The second extension step is the critical one. Here $i=d+2$ and $Y_s^{i-1}$ already computes $H_d(Y(s))$. Its vanishing at the current label raises connectivity to $d=i-2$. For both steps the pair is $(i-1)$-connected by relative cellular approximation. Its lower space is simply connected and $i\ge3$, so the quotient by the fundamental group action in the relative theorem does nothing. The boundary square commutes with the usual induced orientation on the boundary sphere. The cited isomorphisms and the final Whitehead criterion have the required hypotheses. See [Hatcher, Theorems 4.32 and 4.37 and Corollary 4.33](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375).

**Lines 80–95.** The connecting homomorphism followed by the injection into the top cellular chain group is the cellular differential by definition. Naturality applies to the already cellular map of lower skeleta. Equality in that chain group thus implies equality of based homotopy classes of the boundary spheres. A boundary collar with image in the lower skeleton preserves the relative degree vector. A map assembled this way is cellular and continuous by the CW gluing property. It is chosen once on every cell, so restriction to any larger label gives exactly the same map. This works for a finite poset with incomparable labels. No meet, greatest element or simultaneous choice of inverses is required.

### A second proof of the relative lifting step

Only surjectivity of the left Hurewicz map is used. Each oriented target $i$-cell has a characteristic disk representing the corresponding basis vector of $H_i(Y_s^i,Y_s^{i-1})$. Move the image of a marked boundary point to the distinguished vertex by a path in $Y_s^{i-1}$. Extend this homotopy first to the boundary sphere and then to the disk by homotopy extension. The relative homology class is unchanged. Taking signed sums of these based relative classes supplies a representative of any desired vector $f(e)$. The absolute Hurewicz isomorphism on the right and the collar argument then finish the proof. This gives an alternative if the authors prefer to avoid the general relative theorem.

## 2. Operations on the whole diagram

**Lines 97–118.** The compatible subcomplex at a level $U\supseteq e$ is exactly $Y(U\setminus e)$. If a labelled map moves a point into a smaller level its image still lies there. Hence the same formula on cone points induces maps at every level and commutes with every inclusion. Simple connectivity of the cone follows from van Kampen, or by first forming an ordinary cone and collapsing the basepoint interval. The long exact sequence and homological Whitehead prove preservation of equivalences. Forgetting a bit replaces the value at $U$ by the old value at $U\cup\{b\}$. A fresh bit gives the old value at $U\setminus\{b\}$. Both preserve diagram maps strictly. The reduced cone distributes over the finite based wedges in use.

**Lines 120–143.** Orienting the new interval first, from apex to base, gives $d(ez)=z-e\,dz$ relative to the basepoint. Reversing the order of introduction of horizontal rows puts the final coordinates in increasing order. Commuting this block past an old cell gives $(-1)^{q|H|}$. The two verticals cannot coexist. Regrading by $r$ requires the factor $(-1)^{r|H|}$, which is supplied by the functor lemma. On the actual grid the collapsed interval is a contractible subcomplex on every level allowing the new edge, and its intersection with any other level is the distinguished vertex. Its quotient is exactly the reduced cone attachment. This uses a single quotient map. One may retain the genuine partial matching complex at the end of the zigzag, apply the next reduced operation to the whole zigzag, and append the next genuine comparison arrow. This explains why no previously collapsed complex needs to be treated as a simplicial matching complex. The elementary quotient result is [Hatcher, Proposition 0.17](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=24).

**Lines 145–193.** Each individual state with a degree-two generator places it at full label and has zero full degree-zero homology. On the right-hand sides the critical checks before common translation are as follows.

| Input | Degree range | Full homology of the reduced output |
|---|---|---|
| $J_7$ | 0–1 | degree 1 |
| $A_k$ | 1–3 | degree 2 |
| $J_3$ | 0–2 | degree 1 |
| $D$ | 2–3 | degree 2 |
| $E$ | 0–2 | degree 1 |
| $G$ | 1–3 | degree 2 |
| $B_k$ | 1–3 | degree 2 |
| $C_k$ | 1–2 | degree 2 if $c_k>0$, zero otherwise |

The last column is obtained from the actual summands. Every row of width two has only full-labelled top cells. The source of the realization lemma is the small wedge with the common shift restored. The raw column construction is an admissible target even when it has much higher cells. No width condition is imposed on a wedge accumulated over many columns. This distinction resolves the potential obstruction from different homology degrees at large $n$.

## 3. Starting at four columns

**Lines 195–240 and 250–256.** The claimed estimate is $\lceil q/2\rceil-2$, the integer form of the graph case in [Haxell, Narins and Szabó, Theorem 1.2](https://arxiv.org/pdf/1401.0169#page=4). In the inductive proof $c(q-2)=c(q)-1$. For $q=3,4$ the attaching space need only be nonempty. For $q=5,6$ a connected attaching space suffices by van Kampen. In higher degrees the reduced long exact sequence and successive Hurewicz supply the stated connectivity. The independent general simple-connectivity reference also matches its use. See [Chauhan and coauthors, Theorem 1.3](https://arxiv.org/pdf/2609.27366#page=2). The separate proof of simple connectivity for all the proper levels at four columns is necessary in this approach. It is present and correct. I recomputed each of the eight lists for the three-column grid, in the specified reading order, and tested disjointness connectivity in each list.

### A shorter independent connectivity argument

In the three-column grid start with the simplex on $M=\{47,89,12,56\}$, then add $23$ and $36$, followed by the other edges in any order. For a new edge $e$, at least two surviving members of $M$ form a clique in its link. A previously inserted edge $h$ in the link has a neighbor in this clique unless $e,h$ together meet all four members of $M$. The only exceptional unordered pairs outside $M$ are
$$
 (14,58),\quad (14,69),\quad (25,78).
$$
In the first two cases $23$ is disjoint from both, and in the third $36$ is disjoint from both. Each bridge meets only one member of $M$ and so has a neighbor in the surviving clique. This proves connectivity of every attaching link. For any later edge beyond the first three columns at most one member of $M$ is lost. The surviving clique of size at least three dominates the entire link, since a further edge can meet at most two of those members. Van Kampen proves simple connectivity for the three-column grid and every level at all lengths at least four.

**Lines 258–273.** The first three compositions and the fourth right-hand side are correct. The two copies $J_3,J_6$ present after three steps each supply one reflected or unreflected $D$ and one opposite singleton. Together with $s_2=2$ this gives multiplicity three for each singleton after four steps. The translation by $-1$ leaves a source of dimensions 2 through 4 with top label 7 and $H_2=0$ at that label. The projection of the shifted augmented chains kills precisely the two-generator unit complex spanned by $u_0$ and the empty matching, of label zero throughout. This kernel is a subcomplex, which is enough. A splitting as a literal direct summand in the original simplicial basis is unnecessary. The composite into the relative cellular chains therefore has exactly the direction and level homology properties used in the realization lemma.

### Independent integral certificate for the four-column diagram

Run `python3 four_columns.py` with assertions enabled in this directory. The script enumerates the grid edges and matching faces directly in row-major vertex numbering, omits the base vertex and empty matching for relative chains, and orients faces in lexicographic edge order. It uses no transition routine. The starting dimensions in degrees 0 through 5 are $(16,102,267,302,123,11)$. There are 821 cells and 397 equal-label integral unit cancellations. The resulting 27 cells in degrees 2 through 4 have counts $(5,18,4)$.

The script keeps the inclusion $i$, projection $p$ and degree-one homotopy $H$ and checks on every generator that
$$
 pi=1,\qquad 1-ip=dH+Hd.
$$
It checks all label restrictions. An explicit named integral basis identifies this smaller complex with
$$
 A_3[2]\oplus(J_3\oplus J_6)^{\oplus 3}[3]\oplus(D\oplus\overline D)[2].
$$
The inverse is computed over the rationals and required to be integral. Both directions are checked for labels, degrees, the chain identity and inverse identities. The lift to the original relative chains is checked again. Thus all inclusion squares have been tested through global labelled maps. The output `four_columns.txt` records the named basis and the following reduced integral homology.

| Mask | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Only nonzero dimension | 2 | 2 | 2 | 3 | 2 | 2 | 3 | 3 |
| Free rank | 5 | 4 | 5 | 3 | 4 | 1 | 3 | 9 |

**Lines 241–248 and 275–301.** Each constructed arrow is an actual based map preserving all levels, so the result is a zigzag of natural transformations that are homotopy equivalences at each object. The proof requires no strict inverse as a map of diagrams. Common shifts remain at least two. Each individual summand at full mask is simply connected and has free homology in a single degree or is acyclic. Applying Hurewicz at the first possible nonzero degree and then homological Whitehead works for these summands. The small cases have free reduced ranks 1, 2, 5 in degrees 0, 1, 2 respectively. The free-edge argument at two columns is valid since a codimension-one face of a perfect matching admits at most one completion.

### Stronger check on diagram equivalence

In fact each cellular level equivalence used in the argument admits a label-preserving homotopy inverse with label-preserving homotopies. This strengthening is optional. Here is an elementary proof addressing possible concerns about coherence.

For a based cellular level equivalence $f\colon X\to Y$ form its reduced mapping cylinder $M$, with its natural CW labels. For a down-set $I$ of labels write $M(I)$ and $X(I)$ for the unions of the corresponding principal levels, always including the basepoint. The inclusion $X(I)\hookrightarrow M(I)$ is a homotopy equivalence by induction on $|I|$. For a maximal element $s\in I$, glue the principal level at $s$ to the down-set obtained by removing $s$. The intersection is the union over labels strictly below $s$, and all inclusions are CW cofibrations.

Set $A_s=X(s)\cup M({<}s)$. The inclusion $X(s)\to A_s$ is a homotopy equivalence by pushing out the trivial cofibration $X({<}s)\hookrightarrow M({<}s)$. Since $X(s)\to M(s)$ is a homotopy equivalence as well, $A_s\hookrightarrow M(s)$ is a CW cofibration and homotopy equivalence. Thus $M(s)$ strongly deformation retracts onto $A_s$.

Start with the entire cylinder and remove maximal labels in reverse linear extension order, always retaining $X$. The intersection of $M(s)$ with the part retained at that step is exactly $A_s$. Perform the preceding deformation on $M(s)$ and keep the retained part fixed. Only points of exact label $s$ can move, and their paths stay in $M(s)$. Concatenating these deformations gives a label-preserving strong deformation retraction onto $X$. The cylinder also retracts onto $Y$ by its ordinary cylinder deformation, which respects every level. This proves the stronger assertion. The maps in the manuscript's zigzag are cellular or induced from cellular maps by the cone construction, so the argument applies throughout.

## 4. Cross-checks of the algebra used by the topology

**`chains.tex`, lines 54–91.** The horizontal and vertical lifts of a map of degree $a$ give the stated graded commutators. The vertical sign $(-1)^a$ cancels the copy of the base. The lift of a degree-one chain homotopy stays inside every permitted level. The translation and reflection signs are compatible with adjoining the vertical copies. In particular an inverse up to labelled chain homotopy exists in the direction used for realization.

**Lines 99–172.** Replacing $d_X\ell$ by $d\ell$ uses a triangular change with corrections in smaller horizontal subsets. The complementary quotient has a labelled chain section because $d_K f+f d_Z=0$. Its homotopy has the required sign. The first correction to an old degree-zero boundary is positive, and all further corrections have old degree at least two and project to zero. In the separation lemma, $dy=-dz$ first bounds in the small level by injectivity, then $z+a$ has a representative there by surjectivity. The two substitutions yield precisely the asserted pair.

**`states.tex`, lines 47–157.** The $a_i$ and $g_i$ fill every vertex at the indicated masks. The degree-two relations eliminate the indicated $\beta_i$ independently over the integers. With negative representatives, the second deletion for a two-bit mask gives the filling at the smaller bit minus that at the larger bit. At residue zero the residual vertex yields the signs $-z,+z$ on the first and third families, respectively. The retained end generators make each of the two relevant restriction differentials unimodular, which is enough to separate the surplus cycles with their assigned labels.

**Lines 159–315.** In residue one the exceptional $\gamma_1$ appears in mask 5 and is absent from mask 6. The consecutive differences together with $-w_l$ still form an integral basis. For residue zero the changed filling by $L_6$ at horizontal mask 1 yields $\delta z=0$ and $\delta u_0=e_1(w_0)-e_2(w_0)-z$. The new first vertex and the exceptional $-z$ have the correct labels. In the explicit surplus-pair formulas the first summation skips $\gamma_1$ when $l=1$, so its support fits mask 6. The other correction has support in mask 3. This confirms the separation used in the width check.

**Lines 317–425.** In the path family a run avoiding a specified color has length at most two. Adjacent old vertices share exactly one run and nonadjacent old vertices share none, yielding the asserted path. The first and last new colors and the count of middle colors give $c_k$ surplus singleton states. For the intermediate states, the complementary masks give the indicated reduced generators. In the potentially dangerous case $G$ the second deletion on $y$ represents $[e_1-e_6]=0$. For $u$, the terms at masks 1 and 4 project to $a$ and $-c$, and mask 2 projects to zero. Consequently $\delta u=y+a-c$ and $u+\mathsf v_3 c$ maps to $y+a-\mathsf v_3 w$, which is supported in mask 3.

**`series.tex`, lines 20–78.** Substituting the family recurrences gives the two displayed elimination equations. In particular the first-return factor is
$$
 \frac{2x^7sc(1+2xs)}{1-x-x^3}.
$$
The displayed unexpanded expressions for $P,R$ are consistent with $Q=L^3(1-x-x^3)$. Its constant term is 1, so expanding the geometric series in $t$ yields $[x^n]P R^j/Q^{j+1}$. The separate expanded definitions referenced in the introduction were outside the packet.

## 5. Attachments and the sharp lower bound

**`continuations.tex`, lines 4–74.** The increment $h-1+a(Y)-a(X)$ equals one exactly on a return to $J_7$. The two reflected choices at the first exit, loops of lengths one and three, the direct and indirect exits from $G$, and the last $C$-family exit give the stated product. The leading terms of $R/Q$ are $2x^{10}+10x^{11}$. The shift on a terminal singleton after $j$ returns is $\ell+j-1$ in geometric degree. This counts precisely the spheres supported solely at label 7, which is essential for the image bound.

**Lines 76–129.** The numerator is a finite union of closed product subcomplexes. Positive grid weight determines the normalized grid point uniquely. At weight zero the exterior face is collapsed, and the other collapsed locus is the cone on the exterior complex with apex $u_0$. These identifications give the claimed continuous bijection between compact and Hausdorff spaces. The case with no exterior edges is correctly handled by the two poles of $S^0$. Inclusions of exterior graphs preserve both the mask on each old face and the collapse, including the transition from an edgeless graph.

At the step for a face of size $m$, the attaching subspace is a CW subcomplex of $Z\times\Delta^m$. A level equivalence gives homotopy equivalences on that subspace by gluing and on the product piece. The attaching map into the old stage can identify an entire face to a single point. The cofibration into the new product piece is sufficient. The double mapping cylinder comparison and excisive triad theorem in [May, p. 80](https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf#page=88) justify this step. The comparison is natural in exterior inclusions because it is defined by a single map on the grid factor, independently of the proof's face ordering.

**Lines 131–166.** A terminal singleton of label 7 contributes only on faces having no joining edge. Hence its entire summand and the map on that summand are fixed. Natural transformations with objectwise homotopy equivalences are invertible in the stated based homotopy category by objectwise inversion. All basepoints are CW vertices, so the based maps that are homotopy equivalences have based homotopy inverses by [Hatcher, Proposition 0.19](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=25). The complementary summands form the required functor there.

For sharpness the three closed stars really have the claimed union. A matching in any one star has a grid part missing the relevant vertex. Conversely a missing vertex allows that private edge, since the exterior endpoint is private and the remaining leaf edges are disjoint from it. Any nonempty intersection is a cone in this flag complex. The quotient by the cluster therefore identifies the arrow with the collapse of the union of proper levels. All intersections of those levels are themselves levels. Gluing and the CW cofibration property therefore transport the arrow, with its source, through the diagram equivalences.

For $A_k,B_k,G,E$ the entire skeleton in the unique possible homology degree is supported on the proper levels. A wedge of basis spheres can land there by cellular approximation. Its map onto the state is a based homotopy equivalence, which proves nullity of the quotient on that summand. The other cases are constant or contractible. Smashing with the chosen model for the suspension of the disjoint matching complex preserves a given nullhomotopy. The restriction to the source complement is thus null in the entire target. Postcomposing with the retraction onto the target complement proves the exact assertion about the map of complements. Additional joins preserving these private leaves also factor through the same null restriction.

**Lines 169–194.** The optional geometric check is sound provided the two markers are maximal on the grid, have the stated links after attachment and their punctured witness spheres survive both deletions. Those facts about the witnesses cannot be independently established from this packet. Once they hold, the cofibration splitting gives the stated suspension count. The main attachment theorem is independent of this check. The final torsion calculation agrees with [Jonsson, Theorem 4.2](https://arxiv.org/pdf/1203.5641#page=13). I also computed the reduced chains of the matching complex of the complete graph on seven vertices independently in `four_columns.py`. After integral unit cancellation the remaining differential is one row with 21 entries of greatest common divisor 3. Its first homology is $\mathbb Z/3$. Two copies shifted up by 11 give the claimed two direct summands in degree 12.

## 6. Editorial changes worth considering

These are optional improvements. I do not see a mathematical repair required for the assigned main proof.

1. At `geometry.tex` lines 16 and 184–185 consistently denote chains relative to the basepoint by $C_*^{\mathrm{cell}}(W,*)$. There are two grading conventions nearby. Explicit notation would make the change of grading easier to follow.
2. After line 90 add “The new map induces the prescribed cellular column because the collar maps into the lower skeleton.” This makes the exact realization claim explicit.
3. After line 143 add “At each insertion apply the reduced operation to the preceding zigzag, then append the comparison from the genuine partial grid.” This prevents any ambiguity about iterating an edge collapse on an already modified model.
4. At lines 265–270 optionally give the four-column cell counts $(5,18,4)$ and full reduced rank 9 in degree 3. These are short checks on indexing that readers can verify without a program.
5. At `continuations.tex` lines 124–128 specify the cofibration into the product piece and the double mapping cylinder comparison. At lines 160–166 make the final retraction onto the target complement explicit. Both suggestions are explanatory.

The existence of the eight-level zigzag and the sphere decomposition follow in the original dimensions under the given transition identities. No desuspension claim or classification of general cellular chain complexes is needed.
