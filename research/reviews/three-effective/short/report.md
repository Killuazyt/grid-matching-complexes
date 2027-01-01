# Independent review of the varying image, including the short grids

## Verdict and quantifiers

The classification holds for a fixed positive length and the **whole** diagram of finite edgeless exteriors, ordered by adding exterior vertices and joining edges while fixing the grid. I obtain exactly
$$
                         2\leq \ell\leq 10.
$$
I checked the short-length supplement independently. Below I give a second geometric proof of the three-column model and a direct construction on the original simplices. The latter also gives explicit integral tests of the naturality argument.

The following formulation makes the meaning of an image in the based homotopy category precise. Choose one based wedge equivalence onto the old grid, with indexed sphere maps. At each board let $V_F$ consist of those coordinates surviving on integral reduced homology. Require the surviving classes to form a basis of the image. Along inclusions use the projections $q_{FF'}$ that collapse newly lost coordinates. The surviving old sphere maps give $s_F:V_F\to X(F)$. The assertion asks for a choice for which $s$ is natural and there exist based homotopy classes $r_F:X(F)\to V_F$ satisfying
$$
 r_Fs_F=1,\qquad r_{F'}i_{FF'}=q_{FF'}r_F.
$$
This is a statement about natural transformations in the based homotopy category. It does not require strictly commuting representatives on the original matching complexes, a natural splitting of the complements, or a functorial categorical image in general. Isolated exterior vertices give identical matching complexes. The negative examples already occur on two exterior vertices. For an empty exterior the sole map is the identity at every length.

At length two the choice of an actual free basis matters. For example, let $A,B$ be a free basis and replace it by $[A,B]A,B$, with $[A,B]=ABA^{-1}B^{-1}$. This leaves the two homology classes unchanged. It cannot have a left inverse even at the empty board. Precomposition by the corresponding endomorphism of $F_2$ would have to be surjective on the finite set $\operatorname{Hom}(F_2,S_3)$. The two assignments $((12),(23))$ and $((23),(23))$ both go to $((23),(23))$. This rules out the stronger reading with arbitrary homology representatives.

One correction to the proposed proof is necessary. On surviving copies of $J_a,E$, use a fixed **based homotopy inverse of the chosen old sphere equivalence**. An arbitrary equivalence can reverse its orientation. Also give the positive based-space range explicitly in the proposition when adding the two short proofs. The earlier proposition itself only asserts the space result from length four.

## One column and the obstruction

Let $x,y$ denote the two vertical grid edges, viewed as points of $M_1$, and base at $x$. Use $S^0$ when the points are in different components and a point otherwise. A path joining them gives the required based nullhomotopy at a loss. Start with one middle joining edge $f$. The complex consists of the three isolated points $x,y,f$. Adding one top joining edge to a second exterior vertex joins $y$ to $f$ while leaving $x$ isolated. Adding one bottom edge instead joins $x$ to $f$ while leaving $y$ isolated. The image of $[y-x]$ survives in both enlargements. Naturality of a retraction on reduced $H_0$ would force it to kill both $[y-f]$ and $[f-x]$ at the initial board. Their sum is the old generator.

For every $\ell\ge11$ the same argument occurs in a terminal $A_0$, shifted in degree. The shortest positive return to $J_7$ has length ten, and any number of extra single steps at the $J_3,J_6$ stage, followed by the corresponding orientation of the suffix, produces every larger length. The only transition into $A_0$ comes from $J_7$. In the chosen copy replace $x,y,f$ by $\mu,\nu,fv$. The pair boundaries kill the two differences separately. The detectors $-\mu^*$ and $\nu^*$ respectively see the old generator in the enlarged images. Projecting a hypothetical natural homology retraction to this summand is legitimate even if the retraction mixes summands. The target inclusions preserve the fixed direct sum on homology, and the old coordinate is carried injectively along the two arrows. This obstruction is intrinsic to the homology image, independently of any basis or wedge choices.

## Two columns and the theta graph

Write the two grid columns as $a,b,c$ and $A',B',C'$, from top to bottom. Use $x=ab,y=bc,u=aA',v=bB',w=cC',\alpha=A'B',\beta=B'C'$. The three triangle collapses remove precisely $w\alpha,u\beta,uw$ as free edges. The remaining graph has the three paths $P_\alpha=x\alpha y,P_\beta=x\beta y,P_0=xwvuy$. With basepoint $x$, use the free basis
$$
              A=P_\alpha P_0^{-1},\qquad B=P_\beta P_0^{-1}.
$$
All path calculations below are made after retracting the single-edge cones to their trees, then collapsing the three old triangles. In particular the edge $wu$ becomes the path $wvu$.

Each single-edge piece is a cone on one of
$$
 U_1=y\beta xwv,\qquad U_2=xwuy,\qquad U_4=x\alpha yuv.
$$
The base of each such cone is a nonempty contractible CW subcomplex, so the first stage deformation retracts onto $M_2$ relative to $M_2$. For a disjoint pair in rows $i<j$, the piece is the join of its edge simplex with $U_i\cap U_j$. It is contractible and its attaching space is the unreduced suspension of the intersection. The following table takes the tree path in row $i$ followed by the inverse tree path in row $j$.

| Rows | Intersection | Endpoints compared from $x$ | Words |
| --- | --- | --- | --- |
| $1,2$ | $[x,w]\sqcup\{y\}$ | $y$ | $B$ |
| $2,4$ | $[y,u]\sqcup\{x\}$ | $y$ | $A^{-1}$ |
| $1,4$ | $\{x,y,v\}$ | $y,v$ | $BA^{-1},A^{-1}$ |

In the last entry the paths to $v$ are $xwv$ and $x\alpha yuv$. Their comparison reduces to $P_0 P_\alpha^{-1}$. In each intersection the chosen endpoints represent every component except the one containing $x$. The resulting suspension loops freely generate its fundamental group. Distinct pair pieces meet in the preceding stage. Each triple attaches a contractible piece along $\partial\Delta^2*M_1=S^2$. Thus van Kampen gives exactly the indicated normal relations, with a surjection from the old fundamental group at every board.

If all three rows occur and some pair is disjoint, retain such a pair and choose an edge in the missing row. These three edges give a connected graph of disjointness, since their exterior endpoints are not all equal. There is an outer pair or both adjacent pair types. It follows that the enlarged fundamental group is freely generated by the surviving old loops. In particular $A$ survives precisely when no disjoint pair involves row $4$, and $B$ survives precisely when no disjoint pair involves row $1$. The old group surjects onto every new one, so every inclusion acts by generator deletion. In the state basis the two adjacent-pair kernels identify $[A],[B]$ with $u'_0,u'_1$ up to orientation.

The wedge of the surviving circles is a $K(\pi,1)$, including the trivial case. The inverse of the isomorphism induced by $s_F$ on fundamental groups determines a unique based homotopy class $r_F$, since all sources are connected CW complexes. The same classification proves both identities for $r$. The deleted loops are null in the enlarged group, giving naturality of $s$.

## Three columns, audit of the proposed realization

At level zero the space is $M_2$. Each singleton level adds a cone on a tree. Level $5$ kills both fundamental group generators by the outer pair. At levels $3,6$ the horizontal stage still has fundamental group generated by the old group, and the available vertical edge then cones off $M_2$. The full level is simply connected as well. A direct verification independent of the special edge insertion table is given below.

The suggested two-cell words kill both generators at each two-bit level. They also kill them in the full two-skeleton of the $A_2$ part alone. The attaching sphere for the top cell therefore exists by Hurewicz, with precisely the given cellular cycle. The dimensions of the translated model are $1,2,3$ for $A_2$ and $2$ for each of $J_3,J_6$.

The map from the small chains to the grid chains relative to the basepoint is available from the labelled chain equivalence followed by removal of the unit pair at label zero. Its two bottom cycles give a basis of $H_1(M_2)$. Elementary integral basis changes lift to free basis changes of the theta group. If the resulting cellular loops have chains $b(v_i)$, there are chains $h(v_i)$ in the zero level with $b(v_i)-f(v_i)=\partial h(v_i)$.

For a two-cell $e$, the initial filling disk lies in the two-skeleton at its own level. Its relative cellular vector $c_e$ has boundary $b(\partial e)$. Thus $f(e)+h(\partial e)-c_e$ is a cycle in this simply connected two-skeleton. Hurewicz realizes it by a sphere there. Equality of classes gives equality of top cellular chains in the skeleton. Pinching the sphere into the disk, with a path to the pinch point if needed, preserves the boundary. Consequently the corrected map agrees with $f$ on every two-cycle. In particular the image of the top attaching sphere has zero class in the full grid and is null by Hurewicz. The chosen extension need not have cellular column exactly $f(r_1)$. This causes no issue because both full spaces have zero homology above degree two.

The equivalences on the zero and singleton levels follow from the free basis and the tree cones. Homological Whitehead applies on the other levels. The exterior gluing proof uses level equivalences and CW cofibrations and works unchanged for these nonsimply connected lower levels. It is useful to say this explicitly since the general labelled realization lemma in the paper assumes simply connected levels. The enlarged full $A_2$ copy is simply connected, as its old copy is and the only new cells have dimension at least two. This validates the proposed space argument with $d=2$.

## An independent geometric derivation of the three-column model

Write $Y=M_3,Z=M_2$, let $h_i$ be the third-column horizontal in row $i$, and denote the two new verticals by $t_3,t_6$. Let $T$ be the union of $Z$ and the three cones $h_i*U_i$. Every level of $T$ deformation retracts to $Z$. Let $Y'$ contain $T$, the three horizontal pair pieces and the cones $t_3*Z,t_6*Z$. For now omit the horizontal triple and the pieces containing both a vertical and a horizontal. At every two-bit and full level $Y'$ is simply connected by the two-column computation and the vertical cones.

For each horizontal pair the relative homology over $T$ is concentrated in dimension two, freely generated by the differences of components in the corresponding intersection of trees. Use $[h_i,h_j]*(x-a)$ for each endpoint $a$ of the comparison table. Its boundary runs from $x$ to $a$ via $h_i$ and back via $h_j$. After retracting the two cones this is precisely the previously computed word. Each vertical cone contributes a relative copy of $H_1(Z)$ in dimension two. All these contributions form a direct sum since different pieces meet only in $T$. The calculation works at every two-bit level as well.

Choose the free basis
$$
                       v_0=A^{-1},\qquad v_1=BA^{-1}.
$$
The comparison disks for $(1,2;y),(1,4;y),(1,4;v),(2,4;y)$ have words
$$
        v_1v_0^{-1},\quad v_1,\quad v_0,\quad v_0.
$$
Call them $\alpha_1,\beta_1,\beta_0,\gamma_1$, respectively. Collars in the corresponding level of $T$ align each word with the precise loop chosen on the bottom graph. Use the two vertical cones on $v_1$ as $\mu,\nu$. Write $C_s^0$ for the vertical cone on $v_0$ with label $s$. In the relative group take
$$
               J_3=C_3^0+\alpha_1-\mu,\qquad
               J_6=C_6^0-\gamma_1 .
$$
These two vectors have zero connecting boundary in $H_1(T)$ at their own levels. They lift to absolute two-classes and hence to based two-spheres there. Replacing the two $C_s^0$ by these vectors is unimodular level by level.

This constructs a labelled map from the proposed two-skeleton to $Y'$. It induces an equivalence on the bottom graph and a relative homology isomorphism on each two-bit and full level. Thus it is a level equivalence by the exact sequences and homological Whitehead. The horizontal triple piece is a three-ball with boundary $\partial\Delta^2*\{x,y\}$. The oriented relative chain $[h_1,h_2,h_4]*(x-y)$ has boundary vector
$$
                         \gamma_1-\beta_1+\alpha_1 .
$$
As $H_2(T)=0$, the absolute boundary class is determined by this vector. Hurewicz gives a based homotopy from the model's attaching sphere, mapped into $Y'$, to this actual sphere. Insert it on a collar and extend by the characteristic disk. The relative degree is one. Finally the omitted vertical–horizontal pieces are $[t_3,h_4]*U_4$ and $[t_6,h_1]*U_1$. Each attaches along the suspension of a tree, with both piece and attaching space contractible. They meet one another only in the preceding stage and affect only the full level. This proves the simultaneous three-column model directly, including the sign of its top relation.

## A direct three-column retraction on original simplices

This gives a separate check on the existence of the retraction. It also avoids any general realization theorem for diagrams with nontrivial fundamental groups.

### Cycles and duals

For a path let the same letter denote its oriented one-chain. Write $p=\alpha,q=\beta$ for the two right verticals of $M_2$, and let $[a,b,c]^*$ denote the elementary cochain on that oriented simplex. For tree paths $P_i,P_j$ from $x$ to a common endpoint $a$ put
$$
 D_{ij}(a)=[h_i,h_j,x]-[h_i,h_j,a]+h_i*P_i-h_j*P_j.
$$
Here $*$ places the cone vertex first. The boundary is $P_i-P_j$. With $R=[w,u,v]$, the tree path $xwuy$ differs from $P_0$ by $\partial R$. Set
$$
\begin{aligned}
 v_0&=P_0-P_\alpha,&v_1&=P_\beta-P_\alpha,\\
 \alpha_1&=D_{12}(y)+R,&\gamma_1&=D_{24}(y)-R,\\
 \beta_0&=D_{14}(v),&\beta_1&=D_{14}(y),\\
 \mu&=t_3*v_1,&\nu&=t_6*v_1.
\end{aligned}
$$
Their boundaries agree exactly with the model. In particular
$$
 \alpha_1-\beta_1+\gamma_1
 =\partial([h_1,h_2,h_4,x]-[h_1,h_2,h_4,y]).
$$
Define $a_0=\mu-\alpha_1$ and use the cycles
$$
\begin{aligned}
 u'_0&=\gamma_1-a_0,& u'_1&=\nu-\mu-u'_0,& u'_{-1}&=\beta_0-\gamma_1,\\
 J_3&=t_3*v_0-a_0,&J_6&=t_6*v_0-\gamma_1 .
\end{aligned}
$$
The eight relative generators over $T$ map onto the two generators of $H_1(T)$. The horizontal triple kills a primitive vector in this rank-six kernel, as seen from its coefficient one on $\alpha_1$. Thus $H_2(Y)$ is free of rank five and there is no higher homology. By Hurewicz and homological Whitehead, sphere representatives of a basis give a based wedge equivalence. The explicit duals below certify that these five cycles form a basis.

In the table each ordered tuple denotes its elementary oriented cochain. The column $r$ records the row omitted by the support condition for $c$.

| Class | $r$ | Old two-cochain $c$ | One-cochain $b$ |
| --- | --- | --- | --- |
| $u'_0$ | 4 | $(t_3,p,y)-(t_3,h_4,x)-(t_3,h_4,p)$ | $(p,y)$ |
| $u'_1$ | 1 | $(t_6,x,q)+(t_6,h_1,y)+(t_6,h_1,q)$ | $(x,q)$ |
| $u'_{-1}$ | 2 | $-(h_1,h_4,v)$ | $(w,u)+(v,u)-(h_4,v)$ |
| $J_3$ | 4 | $(t_3,w,v)+(t_3,w,u)$ | 0 |
| $J_6$ | 1 | $(t_6,v,u)+(t_6,w,u)$ | 0 |

The table can be verified by alternating deletion. Every $c$ is closed on the grid, its support uses both rows other than $r$, and the pairing with the five cycles is the identity matrix. For each $u'$ row, $c|_{Y(7-r)}=\delta b$. For example $(p,y)$ has just one coface in the two-bit level, with cone vertex $t_3$. On restoring row $4$, the two correction triangles with $t_3,h_4$ make its detector closed. On the tree $xpyuv$ their coefficients give the potential with values $-1,-1,0,0,0$, whose coboundary is $(p,y)$. The second line uses the analogous potential on $yqxwv$. The third detector has no tetrahedral coface. In the last two lines the only possible nonzero top incidences cancel on the old horizontal triangle coned by the indicated vertical. The accompanying program checks every incidence and pairing.

For a $u'$ row extend $c$ to each board having **no disjoint pair involving row $r$**. On a triangle $[f,a,b']$ with joining edge $f$ in row $r$ use $b([a,b'])$, and assign zero to all remaining new triangles. A tetrahedron with a single joining edge tests $c|_{Y(7-r)}-\delta b$ in row $r$, and tests zero by support in every other row. Tetrahedra with two or more joining edges cannot involve row $r$, so their coboundary tests also vanish. For a $J$ row use zero extension whenever no edge uses row $r$. These rules are independent of the board wherever the corresponding coordinate survives.

The converse uses only cone boundaries. If $f,g$ are disjoint and $L_f,L_g$ are filling two-chains avoiding their respective rows with common boundary $z$, then $L_f-L_g$ bounds using $f*L_f,g*L_g,[f,g]*z$. For rows $1,4$ this kills $\gamma_1-a_0$ and $\nu-\mu$, hence $u'_0,u'_1$. For rows $1,2$ it kills $\gamma_1-\beta_0$ and $\nu-\beta_1$, hence $u'_{-1},u'_1$. For rows $2,4$ it kills $\beta_1-\mu$ and $\beta_0-a_0$, hence $u'_0,u'_{-1}$. These identifications use the displayed top boundary. Each $J$ cycle is killed by any joining edge in its omitted row. Thus the table gives the exact survival conditions for arbitrary boards.

### Simultaneous removal of four-dimensional simplices

Restrict temporarily to the downward closed subdiagram where at least one coordinate survives. No board in it has a disjoint triple. Each simplex with $m$ joining edges uses at most $\lfloor(9-m)/2\rfloor$ grid edges. Hence the dimension is at most four, and every four-simplex has one or two joining edges.

First fix each disjoint pair $\sigma$. Its allowed grid level is one of the singleton levels $M_2\cup h_t*U_t$. This collapses to a graph by collapsing the cone on its tree relative to the tree and then the old three triangles. Use the two-simplex/free-edge steps of this sequence, appending $\sigma$ to each face. Omitting any lower-dimensional collapse steps cannot create an extra two-simplex containing a proposed free edge. The lifted steps are free since no triple is present and a coface must retain the same joining pair. Choose the sequences just by the pair of rows.

Next fix a single joining edge $f$. A four-simplex using just $f$ corresponds to a perfect matching of the remaining eight grid vertices. Removing any one grid edge leaves only two grid vertices available for its replacement, so there is at most one completion with the same $f$. No four-simplex with a joining pair remains. This provides a free three-face, chosen by the old matching and the row of $f$. The preceding steps never removed a face with only one joining edge.

The resulting subcomplexes $L_F\subseteq X_3(F)$ have dimension at most three, contain the entire old grid, and satisfy $L_F\subseteq L_{F'}$ for every inclusion within this subdiagram. Indeed each deleted face retains its joining set, and the decision to delete it depends only on that set and the grid face. Each inclusion $L_F\to X_3(F)$ is a based homotopy equivalence. The inverses are therefore natural in the based homotopy category.

On $L_F$ send the one-skeleton to the basepoint. On each triangle realize the vector of the surviving cochains as degrees into the corresponding wedge of two-spheres. Choose the disk map at the smallest board containing the triangle and project to all larger boards. Every tetrahedral boundary then has zero degree vector at its smallest board. By Hurewicz it admits an extension. Choose one extension there and project on all larger boards. The boundaries agree pointwise since the coordinate projections compose strictly. No higher cells remain. The maps thus constructed are natural and are left inverses on the old surviving spheres by their degrees.

Each $X_3(F)$ is simply connected. Inserting a joining edge leaves at least three members of a fixed four-edge grid matching in its link. The link is connected since a matching of size three gives a connected simplex and every further edge is disjoint from one of its three members. Van Kampen applies starting at the simply connected grid. Hence Hurewicz also detects the nullity of all lost old spheres. Outside the nonzero-image subdiagram take the constant retraction. There is no arrow from a zero-image board to a nonzero-image board. This proves naturality on the full diagram and completes the direct three-column proof.

## The positive lengths from four through ten

The proposed extension by degrees is valid copy by copy after the orientation correction above. For $A_k$, a joining edge in rows $1,2,4$ uses the filling $g_i,\beta_i,a_i$, respectively. The exceptional middle filling at $v_0$ in residue zero is $g_0$. In residue one the middle copy of $v_0$ is absent. The test on $fx$ is $x-L_f(\partial x)=0$ by the filling bases. The test on $fgv_i$ is the difference of the two fillings. For the exceptional middle choice the comparison with row $1$ is zero, and the comparison with row $4$ gives $\pm w_0$. Here $k>0$ is divisible by three, so $1\in I$ and $w_0=[\beta_1-a_1]$ dies under this same pair. The excluded $A_0$ is exactly where this repair would fail.

For $B_k,G$, a nonempty board with any survivor uses only the middle row. The stated detectors extend by zero there. For every copy the degree assignments project to those on larger boards because the old duals and the filling rule are fixed. Choose the cell maps at the board of the joining matching, including only its exterior endpoints. All boundary faces already occur there. Extension over degree $d+1$ uses Hurewicz on a wedge of $d$-spheres. A cell of dimension at least $d+2$ in $A_k$ requires a disjoint triple. In $B_k,G$ it requires at least a disjoint pair. In either case the receiving wedge of that copy is already a point. This deals with every extension. The old sphere composites land in their own same-dimensional copy, so the degree test suffices even if the full grid has spheres in several dimensions. The natural level-equivalence zigzag transports the construction to the original targets. No terminal $A_0$ occurs in this range.

## Reproducible finite checks

Run `python3 -B check_small.py` with the standard library. The program constructs the raw matching simplices from endpoints and uses oriented integral chains. It verifies the theta graph, tree comparisons, the three-column disk and triple identities, the five duals and their primitives. It then computes the old images by unit-pivot elimination on actual boundary columns, testing every predicted loss and the primitive independence of the surviving classes. The two-column fundamental group conclusion uses the argument above. Homology alone would not establish it.

For four labelled exterior vertices the image-rank counts are as follows.

| Length | Rank 0 | Rank 1 | Rank 2 | Rank 3 | Rank 4 | Rank 5 | Boards |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 3592 | 504 | 0 | 0 | 0 | 0 | 4096 |
| 2 | 3592 | 442 | 62 | 0 | 0 | 0 | 4096 |
| 3 | 3371 | 221 | 442 | 8 | 38 | 16 | 4096 |

For the 725 three-column boards with nonzero image the program checks actual elementary collapses. It checks containment of the reduced subcomplexes and restriction of every surviving cochain along all 2,988 one-edge inclusions among them. All checks passed. The geometric proofs apply to every finite exterior size.
