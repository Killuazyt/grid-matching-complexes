# Short strips with edgeless tails

Let $F$ be a finite bipartite graph with row side $1,2,4$, identified with the last column, and no other edges among its new vertices. Put $X_\ell=\mathcal M(G_\ell\cup F)$. The following arguments complete the small lengths for the target-space statement. The board lemma and the normalized homology table in the companion target calculation are algebraic in all positive lengths.

**Conclusions.** For every $F$, $X_2$ and $X_3$ are wedges of spheres with the stated integral ranks. The old inclusion at each of these lengths has a single common sphere basis with the coordinate kernel and image of the companion table. At length one the only exception to a wedge of spheres, allowing zero-spheres, is a full $3$-by-$4$ joining board, up to addition of empty columns. In that case $X_1\simeq T^2\vee\bigvee^6 S^1$.

## Three columns

The old matching complex is simply connected. Install joining edges one at a time. The link used at each step is a matching complex of the previously installed graph after deleting the two new endpoints. These deletions destroy at most one edge of a fixed four-edge matching in the original grid. The link is therefore connected by the matching-number estimate, so van Kampen preserves simple connectivity.

The only terminal states in three columns are $A_2[2]$ and $(J_3\oplus J_6)[3]$. In ordinary dimensions the former has bottom shift one and the latter two have bottom shift two. The target calculation gives free homology in dimensions $2,3,4$ only. Its degree-four group comes from the degree-three part of the enlarged $A_2$. Nonzero degree four requires a joining triple, since in this state there are no singleton-mask degree-one generators. If such a triple exists all rows are touched, and the image table kills both $J$-states and the degree-one homology of $A_2$. There are no extra bottom generators since $2\not\equiv0\bmod3$. Thus $H_2(X_3)=0$ whenever $H_4(X_3)\ne0$.

The space is simply connected with free homology in two consecutive dimensions, hence a wedge of spheres by the relative Hurewicz argument in the target calculation. This argument needs no top-dimensional estimate from the raw matching number. The original $M_3$ is a wedge of two-dimensional spheres, and its maps are detected by Hurewicz in this degree. The integral image is primitive by the algebraic table. Choose the prescribed surviving spheres as part of the bottom homology basis when the bottom degree is two. Discarded spheres are null. This gives the required form of the inclusion. The common source coordinates are those of the integral table.

## Two columns

Write $a,b,c$ for the left column, $A,B,C$ for the right. Use matching-complex vertex names
$$
 x=ab,\quad y=bc,\quad u=aA,\quad v=bB,\quad w=cC,\quad
 \alpha=AB,\quad\beta=BC.
$$
In $U=M_2$ the triangles are $xw\alpha,\ yu\beta,\ uvw$. Collapse them along the free edges $w\alpha,\ u\beta,\ uw$, respectively. The resulting graph has three internally disjoint paths between $x$ and $y$.
$$
 P_\alpha=x-\alpha-y,\qquad
 P_\beta=x-\beta-y,\qquad
 P_0=x-w-v-u-y.
$$
The collapse of $uw$ sends it to the route through $v$.

### Single joining edges

Let $U_r$ be the old subcomplex of matchings leaving right vertex $r$ free. All three are trees, with path descriptions
$$
 U_1:\ y-\beta-x-w-v,\qquad
 U_2:\ x-w-u-y,\qquad
 U_4:\ x-\alpha-y-u-v .
$$
Their $x$-to-$y$ paths project to $P_\beta,P_0,P_\alpha$, respectively. At the first layer $Y$ attach one cone $f*U_r$ for each joining edge $f$ in row $r$. The cones meet only in the old complex. Each base is contractible, so $U\hookrightarrow Y$ is a homotopy equivalence. Choose the same retraction of each cone of a given row onto its base. All comparisons below then depend only on the two rows, with no choice involving the external endpoints.

### Joining pairs

For disjoint joining edges $f,g$ in rows $r,s$, the new contractible piece is $\Delta(f,g)*U_{rs}$, attached along $\partial\Delta(f,g)*U_{rs}$, where $U_{rs}=U_r\cap U_s$. Different pieces at this stage meet only in $Y$. The three possible intersections are
$$
 U_{12}=[x,w]\sqcup\{y\},\qquad
 U_{24}=[y,u]\sqcup\{x\},\qquad
 U_{14}=\{x,y,v\}.
$$
After taking the suspension, a basis of attaching loops compares a path from $x$ to one representative of each other component in $U_r$ with the corresponding path in $U_s$. This follows by retracting the two suspension cones to the two trees. Each path with specified endpoints in a tree is unique up to relative homotopy. Equivalently, the whole construction is a homotopy pushout of the indicated suspended graphs.

Set $B=P_\beta P_0^{-1}$ and $A'=P_\alpha P_0^{-1}$. These form a free basis of $\pi_1(U,x)$. The attaching words, up to inversion, are as follows.

| Rows | Words |
|---|---|
| $1,2$ | $B$ |
| $2,4$ | $(A')^{-1}$ |
| $1,4$ | $B(A')^{-1}$, $(A')^{-1}$ |

For the last row, comparing $x$-to-$y$ gives $P_\beta P_\alpha^{-1}=B(A')^{-1}$. Comparing $x$-to-$v$ gives $x-w-v$ followed by the reverse of $x-\alpha-y-u-v$, which reduces to $P_0P_\alpha^{-1}=(A')^{-1}$. Thus any outer pair kills both free generators, and the two types of adjacent pair together do the same.

If no pair exists the space stays a wedge of two circles. If just one adjacent pair type occurs, all its attachments are along the same primitive free generator. The first leaves a single circle, and each additional copy splits off a two-sphere. No triple can occur in either case. If both independent generators are killed, the space is simply connected. Triple attachments have boundary $\partial\Delta^2*\mathcal M(P_3)\cong S^2$, so they leave the fundamental group unchanged. The homology is free in dimensions two and three only, and the two-degree argument applies. This also proves the common-coordinate form of the old inclusion at length two. One may take the free generators $A',B$ at the outset.

### An independent rank and torsion check at two

Let $N_{rs}$ count disjoint joining pairs of the indicated rows and $N_3$ count joining triples. Put $m=N_{12}+N_{24}+2N_{14}$, and let $b\in\{0,1,2\}$ be the number of independent generators killed as above. Then
$$
 \beta_1=2-b,\qquad
 \beta_3=\operatorname{rank}H_2(\mathcal M(F)),\qquad
 \beta_2=m-b-N_3+\beta_3.
$$
Indeed the relative degree-two group of the pair layer modulo $Y$ is a direct sum of the reduced degree-zero groups of the $U_{rs}$. In each summand choose $y-x$ as first basis element and, in the outer case, $v-x$ as second basis element. The boundary of a triple has its three terms on the $y-x$ coordinates, with the alternating signs from deleting a joining edge. This follows from $U_{124}=\{x,y\}$ and its inclusions into the three $U_{rs}$, or directly by taking the relative chain represented by the joining triangle times $y-x$. Thus the top differential is the triangle boundary of $\mathcal M(F)$ with extra zero rows. Its cokernel is free by the three-row board lemma. The absolute second homology is a subgroup of this free group, the third homology is the kernel of the top boundary, and Euler characteristic gives the displayed formula.

## One column and the unique exceptional board

The two original vertical edges meet. Thus $X_1$ is $\mathcal M(F)$ with two new cone vertices, one joined to the discrete set of cells of row $1$ and the other to those of row $4$. An empty set gives an isolated vertex. In particular this last step attaches only a graph along finitely many points. It preserves the property that each connected component is a wedge of circles and two-spheres. The following classification of boards suffices.

**At most four nonempty columns.** In the full $3$-by-$4$ board every vertex link is the six-cycle given by the full $2$-by-$3$ board. The complex is connected, each edge belongs to two triangles, and the permutation orientation in the board lemma makes it orientable. There are $12$ vertices, $36$ edges and $24$ triangles. Thus the full complex is a torus by the classification of closed surfaces. Its triangle adjacency graph is connected. Equivalently, a move across an edge exchanges the unused column with the column in one row, and these transpositions generate all permutations.

Every proper subboard gives a proper subcomplex with some triangle missing. If any triangles remain, connectedness of the full triangle adjacency graph gives a remaining triangle next to an absent one. Their shared edge is free in the remaining subcomplex. Collapse this pair and repeat to obtain a graph. In the full board case both sets of cone neighbors have four elements in a connected complex. Adding a cone over four points in a connected space splits off three circles. Thus $X_1\simeq T^2\vee\bigvee^6S^1$. Its nontrivial degree-one cup product excludes a wedge of spheres.

**A column with a single cell.** The closed-star argument of the board lemma gives a wedge of suspensions of complexes on two rows, with possible extra isolated vertices. These suspensions of graphs are wedges of circles and two-spheres. Empty links cause no problem under the componentwise formulation.

**At least five nonempty columns with no single-cell column.** Use the notation $L,L_c,C$ of the board lemma. First attach a distinct cone to each nonempty connected component of each $L_c$, keeping their apices separate. Each connected component of the resulting space is simply connected. Indeed the argument with chordless cycles works in the normal closure of the loops in the $L_c$. A chord splits a loop into a product of conjugates of the shorter loops. The extra-vertex decomposition of a four-cycle also gives two loops whose common path cancels. Each of the final loops lies in one connected component of one $L_c$. These loops normally generate the fundamental groups of the components of $L$. Coning connected subgraphs adds no other fundamental group generators.

A simply connected finite two-complex is a wedge of two-spheres, by Hurewicz, freeness of top homology and homological Whitehead. Now identify the apices associated with each fixed $c$ and add isolated apices for empty $L_c$. Identifying a finite family of points in a CW complex gives the homotopy type obtained by adding a tree connecting those points, because the added tree is a contractible subcomplex and can be collapsed. This operation joins components and adds circles. It introduces no further two-dimensional attaching relations. The same statement applies to the final two vertical-edge cones. This proves the classification, including the uniqueness of the full $3$-by-$4$ exception up to empty columns.

## Disconnected complexes and zero-spheres

A componentwise statement here also gives an ordinary wedge statement with zero-spheres allowed. In any matching complex, if two different components both contain a one-simplex, choose graph edges $e_1,e_2$ disjoint within the first and $f_1,f_2$ disjoint within the second. Each $f_i$ must meet both $e_1,e_2$. Thus the two pairs are distinct perfect matchings of the same four vertices. Every further graph edge must meet both members of at least one of these two pairs. Indeed it lies outside at least one of their two components. Its endpoints therefore lie among those four vertices. After ignoring isolated graph vertices, the graph is a four-cycle with possibly one or both diagonals added. Its matching complex is a disjoint union of isolated points and isolated one-simplices, since every graph edge in a four-vertex graph has at most one disjoint partner. It has the homotopy type of a finite discrete set. In all other cases there is at most one nonsingleton component. All remaining isolated points are accounted for by wedging with zero-spheres at a basepoint of that component.
