# Varying attachments and natural splittings

## Conclusions

Fix a positive length $\ell$, put $M=M_\ell$, $T_H=\mathcal M(H)$, and let
$$
 I_D(H,F)=\operatorname{im}\bigl(\widetilde H_*(M*T_H;D)
                  \longrightarrow \widetilde H_*(X(H,F);D)\bigr).
$$
The maps are induced by inclusions fixing the grid. Here $D$ is any abelian coefficient group. The statements below concern additive retractions of the actual subgroups, with their induced maps.

* For **every** $\ell\ge1$ and **every** $D\ne0$, $I_D$ is not a natural retract. The obstruction already works in degree $\ell$, with the vertex set and two joining edges fixed, by varying the tail edges alone. This proof is independent of the state calculus.
* With the **tail fixed to $C_4$** and only the joining edges varying, there is no natural retraction for any $\ell\ge 1$ over $\mathbb Z$. The obstruction works for all $D\ne0$ when $\ell\ge2$. At $\ell=1$ with this particular fixed tail, a natural retraction exists exactly when $3D=0$.
* For $2\le\ell\le10$ the edgeless splitting gives a natural map from the **whole** target to $V_F\wedge T_H^\diamond$ in the based homotopy category. It has a right inverse at every object. It has no natural right inverse, even on homology with any $D\ne0$, already over fixed $P_3$ and a single inclusion of boards. The restriction to $I_D$ is a natural surjection with a pointwise splitting. This quotient of the image must be distinguished from a retraction onto the image.
* Sections 4 and 5 below give details of this projection and a short proof in the two small lengths needed for the topological edgeless statement. The topological assertion for lengths four through ten uses the edgeless construction in the supplied split draft.

## 1. Fixed joining edges, varying tail, no state calculations

Use augmented simplicial chains in the size grading. Concatenation of oriented matchings has the usual graded Leibniz rule. Write $t_i,s_i$ for the upper and lower vertical grid edges in column $i$. Set
$$
 P=\prod_{i=1}^{\ell-1}(t_i-s_i),\qquad
 U=P(t_\ell-s_\ell),\qquad B=P(t_\ell-f),
$$
where the joining edge $f$ runs from the top vertex of the last column to a vertex $w$. The empty product is the empty matching. In $\mathcal M(G_\ell+f)$, $B-U=P(s_\ell-f)=(-1)^{\ell-1}\partial(P[f,s_\ell])$. In particular $B$ is an old class. The matching choosing alternating verticals, ending with $t_\ell$, is maximal even after adjoining $f$. The uncovered outer vertices alternate rows, all middle vertices are covered, and the grid endpoint of $f$ is covered. The corresponding cochain evaluates to $\pm1$ on $U$.

Add the fixed joining edge $g$ from the bottom vertex of the last column to a different vertex $z$. All terms of $B$ are compatible with $g$. Take the tail initially to have edges $a=zx,\ b=zy$, with $w$ and a further vertex $v$ isolated. In $X(H,\{f,g\})$ the old suspended class is
$$
 [B(a-b)]=[B(a-g)]+[B(g-b)].
$$
These products are cycles. In the first enlargement add $yv$, which cones off the first term. In the second add $xv$, which cones off the second.

Both maps from the central complex to the enlarged complexes are injective on its **entire old image**. Indeed, in the first enlargement send both $g$ and $yv$ to $a$, fixing all other vertices of the matching complex. This is a simplicial retraction onto
$$
 Z=\mathcal M(G_\ell+f)*\{a,b\},
$$
where $\{a,b\}$ denotes two isolated complex vertices. Among the fixed vertices only $b$ conflicts with $a$, and both replaced vertices already conflict with $b$. Collapsing a compatible pair to one vertex is allowed. The analogous map in the second enlargement sends $g,xv$ to $b$. The same retraction onto $Z$ exists at the central object by sending $g$ to either $a$ or $b$.

These simplicial maps prove split injectivity of the inclusions **from $Z$** into all three objects. The old image of the central object lies in the image of $Z$. No injectivity on the other homology of the central object is needed. The alternating detector, or its suspension in $Z$, shows that the displayed left side with any nonzero coefficient in $D$ is nonzero.

Naturality of a retraction would send both terms on the right at the central object to zero, since each is killed in one enlargement and the old image injects into that enlargement. Their sum must be fixed, a contradiction. This works also for $\ell=1$.

### A general form of the obstruction

Suppose a base complex of matchings loses an old class on an independent board $F$, but that class still survives after deleting all joining edges ending at one exterior vertex $z$. Write $Y$ and $Y_0$ for the two matching complexes, $u$ for the old cycle and $\partial c=u$ in $Y$. Add $a=zx,\ b=zy$ with fresh leaves. The central complex is
$$
 Y\ \cup\ (Y_0*\{a,b\}).
$$
The old suspension $(a-b)u=(au-c)+(c-bu)$ has the same two cone fillings after adding $yv$ or $xv$. The simplicial retractions above work with **all** joining edges at $z$ sent to the same vertex. Alternatively extract the coefficient of $b$, respectively $a$, with that edge ordered first. This gives the shifted map to the chains of $Y_0$. The old suspension maps to $-u$, respectively $u$. Thus any genuine edgeless loss yields this obstruction, by ordering the exterior vertices and taking the first loss.

## 2. The fixed four-cycle for every length at least two

Let $H=K_{\{p,q\},\{r,s\}}$, and write $T=\mathcal M(H)$. It consists of the two edges with vertex sets $\{pr,qs\}$ and $\{ps,qr\}$. Denote a representative of the first component by $A$ and of the second by $B$. These letters denote individual tail edges when used in products. For old cycles the choice of representative within each component does not affect the homology class of the product.

Start with joining edges $g=(2,p)$, $h=(4,q)$, using row bits. In the two enlarged objects add $f=(1,r)$ and $f=(1,s)$, respectively. The normalized terminal state $A_k$, $k=\ell-1$, occurs by staying in the $A$ family. Use the chain extension and natural direct sum from the cited exterior section, valid also at the short lengths. The actual old image is a direct sum in these coordinates. If a natural retraction existed on the entire homology, inclusion of this state, followed by that retraction and projection to its old image, would give a natural retraction for this state.

The old homology of $A_k$ extended by $T$ is in normalized size degree two. The omitted translation is $\ell-1$, so this is simplicial degree $\ell$. It is a copy of $H_1(A_k)$ in the paper's unshifted size convention, tensored with $D$, via $z\mapsto(A-B)z$.

### Injectivity on the old state

Filter the complex relative to the no-joining-edge part by the number of joining edges. The layer for a specified matching of $m$ joining edges is the tensor of its allowed state restriction with the augmented tail chains after deleting the used exterior vertices, raised by $m$. The following checks also apply to $k=0$.

1. A single edge leaves a two-bit restriction, with homology at most in size degree zero. Its remaining tail matching complex is two points, with reduced homology in size degree one. Thus this layer has no homology in degrees above two.
2. For the pair $g,h$ the remaining tail has no edges. This layer is $A_k(1)[2]$, concentrated in size degree two. For the pairs involving $f$ the remaining tail consists of a single edge, giving a contractible matching complex.
3. The triple layer is $A_k(0)[3]$. Its connecting homomorphism, followed by projection to the $g,h$ layer in size degree two, is up to sign the identity $A_k(0)\to A_k(1)$. The lists of generators coincide, including in residue one, where neither contains $v_0$.

The relative complex therefore has zero homology in size degree three. The same holds with any $D$. This follows directly by the successive long exact sequences, since the third connecting homomorphism is injective after the indicated projection. At the central object the first two steps suffice. Hence the whole old state injects at all three objects and is identified by the two maps.

### Two forced values

For $k\ge1$ the index $i=1$ is always available. Put
$$
 v=v_1,\quad t_1=g_1,\quad t_2=\beta_1,\quad t_4=a_1,\quad
 L_{jk}=t_j-t_k.
$$
These $t_j$ are the fillings in the state section, each avoiding row $j$, with $\partial t_j=v$. Denote the joining edges in row order by $e_1=f,e_2=g,e_4=h$. For every available pair put
$$
 x_{jk}=e_jt_j-e_kt_k-e_je_kv,\qquad \partial x_{jk}=L_{jk}.
$$
Write $\equiv$ for equality modulo boundaries, including between chains with equal boundary. With exterior edges first,
$$
 x_{24}\equiv x_{14}-x_{12},\qquad x_{jk}\equiv eL_{jk}
$$
when the triple exists for the first equality or a tail edge $e$ avoids both joining endpoints for the second. The first difference is the boundary of $fghv$ up to sign. The second uses $\partial(e x_{jk})=x_{jk}-eL_{jk}$.

Take $A=qs$, $B=qr$. At the central object consider $y=x_{24}-A L_{24}$. Its two images are

| Extra edge | Compatible tail for $x_{14}$ | Compatible tail for $x_{12}$ | Image of $[y]$ |
|---|---|---|---|
| $(1,r)$ | $ps\sim B$ | $qs=A$ | $(B-A)[L_{14}]$ |
| $(1,s)$ | $pr\sim A$ | $qr=B$ | $(A-B)[L_{12}]$ |

Both images lie in the old state. They force different values for a retraction at the central object. Indeed their difference is
$$
 (B-A)([L_{14}]+[L_{12}])=(B-A)(2w_1-w_0).
$$
The coefficient of $w_0$ is a unit. This gives the contradiction for every $D\ne0$.

## 3. Length one on the same four-cycle

Here the state is $A_0$. There is no old middle filling. Start instead at the single joining edge $g=(2,p)$ and use $t_2=gv$ there, with $t_1=\nu,\ t_4=\mu$. Put
$$
 A=qs,\quad B=qr,\qquad
 u=(A-B)(t_1-t_4),\quad \eta=(A-B)(gv-t_4).
$$
Both chosen tail edges avoid $g$. The class $u$ generates the old copy, and $\eta$ is a cycle at the one-edge object. Next add $h=(4,q)$, then either $f=(1,r)$ or $f=(1,s)$. In the preceding pair formulas use
$$
 x_{24}=-ht_4-ghv,\quad x_{12}=ft_1-fgv,\quad
 x_{14}=ft_1-ht_4-fhv.
$$
There is no repeated $g$ term. The same boundary formulas hold with the replacement $t_2=gv$. The cycle $y=x_{24}-A(gv-t_4)$ maps to $-u$ in the first enlargement and to $u-\eta$ in the second. Here only the representative multiplying the **old** $L_{14}$ is changed within its tail component. The representative multiplying the term involving $g$ is exactly $qs$ or $qr$, so compatibility is preserved.

By the filtration in Section 2 the old copy injects in every object used. With coefficient $d\in D$, naturality therefore forces $r(\eta d)=2u d$ at the initial one-edge object. Repeat the argument with rows 1 and 4 interchanged, using the same initial object. This replaces $u$ by $-u$ and $\eta$ by $\eta-u$, hence $r(\eta d)=-u d$. No equivariance under reflection has been assumed. These are two diagrams of inclusions sharing their initial object. Necessarily $3d=0$ for every $d\in D$.

### The exceptional coefficient groups

For completeness the following check verifies the proposed positive result when $3D=0$. On the full board define
$$
 \sigma(pr)=\sigma(qs)=1,\quad \sigma(ps)=\sigma(qr)=-1,\qquad
 \phi(\nu)=\phi(f_{1x})=1,\quad
 \phi(\mu)=\phi(f_{4x})=0,\quad \phi(f_{2x})=-1 .
$$
Use an antisymmetric edge cochain. On a compatible ordered pair $h,t$ with $h\in H$ and $t$ outside $H$, take $\sigma(h)\phi(t)$. On $f_{ix},f_{jy}$ with $x,y$ in opposite parts take $\sigma(xy)(\phi(f_{jy})-\phi(f_{ix}))$. Set the other values to zero.

Two compatible tail edges have equal sign. With one tail edge and two joining edges the unused opposite pair has that same sign. A vertical and a compatible joining edge have equal $\phi$. For three joining edges, let $i,j$ have endpoints in one part and $k$ in the other. The two cross signs are opposite, so the triangle sum is up to sign $2\phi_k-\phi_i-\phi_j=3\phi_k$. No vertical is compatible with two disjoint joining edges. This checks the cocycle with values acting on $D$. Its value on $u$ is $2$, an automorphism of $D$ when $3D=0$. Multiply by its inverse and restrict to every subboard. This evaluates on cycles in $D$ and yields the desired natural retraction because the old source has only this one reduced homology degree.

If a single fixed tail covering all $\ell$ and all nonzero coefficient groups is preferred, use $C_4$ with two more isolated vertices. The preceding diagrams still apply when $\ell\ge2$. At length one restrict all joining edges to the isolated vertices, giving the edgeless $A_0$ obstruction joined with the unchanged $T_{C_4}\simeq S^0$. This is a degree shift of the same obstruction.

## 4. The detached projection and the exact criterion for a section

Give each vertex $z$ of the tail a distinct new copy $z'$. Replace every joining edge $(r,z)$ by $(r,z')$, preserving coincidences of endpoints among the joining edges. The vertices $z'$ are independent. Keep the tail edges on the original vertices. The edge map is a simplicial inclusion
$$
 \delta_{H,F}\colon X(H,F)\longrightarrow Y_F*T_H,
$$
where $Y_F$ is the grid with the independent board of copies. This definition is strict under inclusions if the copies are tagged uniformly. It is the identity on the old join. Copying separately for each incidence would change the board.

Write $V_\varnothing$ for the fixed grid model, $b:V_\varnothing\to M$ for the chosen equivalence, and $\pi_F:V_\varnothing\to V_F$ for the coordinate projection. If $R_F:Y_F\to V_F$ are the natural retractions in the edgeless problem, compose $\delta$ with the natural cone collapse $Y_F*T_H\simeq Y_F\wedge T_H^\diamond$ and $R_F\wedge1$. This gives
$$
 q_{H,F}:X(H,F)\longrightarrow V_F\wedge T_H^\diamond,\qquad
 q_{H,F}\, i_{H,F}\,(b\wedge1)=\pi_F\wedge1
$$
in the based homotopy category, using the analogous cone collapse for the source. The identity follows also from naturality from the empty board. No choice of a point of $T_H$ is necessary. For $2\le\ell\le10$, the fixed basis inclusion $V_F\to V_\varnothing$, then $b$ and the old inclusion, provides a **pointwise** right inverse after smashing with $T_H^\diamond$. The same right inverses are natural on any subdiagram where no coordinate is lost between objects.

There is a precise stronger criterion. On any subdiagram containing the arrows $(H,\varnothing)\to(H,F)$ for its objects, a natural right inverse to $q$ exists if and only if every discarded summand of the old source maps trivially to the actual target, object by object. This holds separately in the based homotopy category and on reduced homology. Necessity follows because $q_{H,\varnothing}$ is an isomorphism. Naturality would force
$$
 i_{H,F}(b\wedge1)=s_{H,F}(\pi_F\wedge1).
$$
Conversely this factorization holds for the pointwise right inverses just constructed if every dropped summand maps trivially. Comparing along any inclusion and precomposing with the split epimorphism $\pi_F\wedge1$ proves naturality. The same argument proves uniqueness when a natural right inverse exists. On homology this says precisely that $q_*$ is injective on the actual image, since its restriction there is always a pointwise split surjection.

### A single arrow over $P_3$ rules out a natural section

Take $a=zx,b=zy$. Put $f=(1,x)$, $g=(4,z)$. Use the class $U$ of Section 1, with $w=x$ in the formula for $B$. On the independent board it dies since $B$ is coned by $g$. Thus $q_*$ kills the old class $U(a-b)$ at this board. In the actual complex, the alternating maximal matching ending with $t_\ell$, together with $b$, is still maximal. It blocks $f$ by its top vertex and $g$ by $z$, and there is no remaining compatible tail edge. Its cochain evaluates to $\pm1$ on $U(a-b)$. Hence this class survives with every nonzero coefficient, proving the failure for the arrow from the empty board.

Sending every joining edge to the center of $P_3$ alone does not give this example at length two, because no disjoint pair is then present and $A_1$ loses nothing. At lengths at least three a single edge from row 4 to the center works by using a terminal $J_3$, present at every such length. Its old class is lost in the independent board. In the actual extension neither of the two tail vertices in the matching complex is compatible with that joining edge, and their difference is still detected in the $J_3$ state.

## 5. Short lengths for the topological edgeless statement

Here is a direct argument that uses only the short-length calculations in the independent-board section, the fixed homology coordinates, and elementary gluing. It avoids a low-dimensional version of the labelled realization lemma. In each case put $d=\ell-1$. For a single row bit $r$, $U_r=M_\ell(7\setminus r)$ is the **two-bit** restriction. Set $U_{rs}=U_r\cap U_s$.

* At length two each $U_r$ is a tree. The pair intersections are the three listed forests with two, two and three components. Their unreduced suspensions are wedges of circles. The common old basis may be taken to be the two loops comparing $P_\beta,P_\alpha$ respectively to $P_0$. A pair of type $1,2$ or $2,4$ kills the corresponding generator in the fundamental group. An outer pair kills both. In particular each minimal pair board has surviving wedge either a point or a circle.
* At length three $U_{rs}$ is a two-column grid with one additional horizontal edge, hence homotopy equivalent to $M_2$ by the tree calculation. Its suspension is a wedge of two 2-spheres. To compute $U_r$, first add the two allowed horizontal edges to $M_2$. These are two independent leaves in different rows. For the outer pair the result is contractible by the length-two calculation and there is no last vertical. For an adjacent pair the result is a circle up to homotopy, with $\pi_1(M_2)$ mapping onto its fundamental group. The last vertical then attaches a cone on precisely $M_2$, since it conflicts with both horizontals. Van Kampen and the homology sequence give a simply connected space with reduced homology $\mathbb Z$ only in degree two, hence a 2-sphere up to homotopy.

In either case start with an inverse $M_\ell\to V_\varnothing$ to the fixed basis equivalence. Build the retractions on the pieces $\Delta(\sigma)*U_{\mathrm{rows}(\sigma)}$ indexed by nonempty joining matchings $\sigma$. Each piece is chosen on the minimal board $\sigma$ and composed with the wedge projections on every larger board. Its interface with the earlier stages is $\partial\Delta(\sigma)*U_{\mathrm{rows}(\sigma)}$. All these are CW pairs.

For a singleton $f$ in row $r$, the map on $U_r$ at its minimal board is null. At length two the domain is contractible. At length three the domain is contractible or a 2-sphere, and the map is zero on $H_2$ because the cone kills the image of $U_r$ and the old projection has exactly the computed kernel. Hurewicz gives nullity, so extend over the cone.

For a pair $f,g$, let $L$ be its preceding stage, consisting of the grid and the two cones. The map $H_d(M_\ell)\to H_d(L)$ is onto, since $\widetilde H_{d-1}(U_r)=0$ in both lengths. With the minimal pair board $P=\{f,g\}$, the map already constructed $L\to V_P$ agrees on $H_d$ with the old projection after precomposition from $M_\ell$. Therefore it kills the image of $H_d(\partial\Delta(P)*U_{rs})$. Indeed a lift of any such class to the grid dies in $X(P)$, and the kernel of the old projection is exactly this old kernel. This argument is independent of the chosen singleton extensions. The attaching space is a wedge of $d$-spheres up to homotopy. At length three use Hurewicz. At length two the target is a point or a single circle, so vanishing on first homology also suffices. Extend over the pair piece. Triple boards have trivial surviving wedge in both lengths.

The resulting maps are compatible under inclusions by construction. Their composites with the chosen old representatives are the identities up to based homotopy. At length two this uses the actual homotopy inverse of the chosen free basis equivalence. The abelianized degrees alone would be insufficient. Lost representatives are null by the fundamental group calculation there and by simple connectivity and Hurewicz at length three. This proves the natural topological splitting on independent boards for both lengths.

## Dependencies and scope

The direct obstruction in Section 1 needs only the matching definitions. Sections 2 and 3 use the supplied natural augmented chain decomposition and the explicit $A_k$ lists. Section 4 uses the assumed edgeless retractions and the standard natural join collapse, and Section 5 uses the independent-board calculations at the short lengths. All nonexistence assertions concern naturality. They do not assert failure of every objectwise splitting of the actual image. In particular a retraction onto a smaller common summand is consistent with all of these obstructions.
