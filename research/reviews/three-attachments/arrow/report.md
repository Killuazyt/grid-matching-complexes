# Referee report on a common summand under all boundary attachments

## Verdict and scope

I find the proposed strengthening of the attachment theorem correct, conditional on the labelled transitions and the level equivalences in Sections 3–6 of *Matching complexes of three-row grids*. The substantive addition is the identification of a single **map** on the grid that works for all right attachments, together with a sharp description of the kernel of the map from the unjoined complex. The original conclusion about homotopy types alone does not give these maps. This is a comparison with the supplied manuscript, with no claim of historical priority.

The proof below checks the suspended argument, supplies a simpler natural splitting including a complement, and verifies a separate way of starting the labelled realization at four columns. The restricted-row theorem is treated in [rows.md](rows.md).

Throughout, spaces are finite based CW complexes, all equivalences are based unless specified, and the grid length $\ell\ge 10$ is fixed. Base the matching complex $U$ of the grid at a vertex $u_0$ represented by an edge in the first column. Write $P$ for the subcomplex of matchings whose last-column mask differs from $7$, $V=U/P$, and $q:U\to V$. Let $A$ be the wedge of the proposed surviving spheres. In the notation of the manuscript, its multiplicity in degree $\ell+j-1$ is $[x^\ell](R/Q)^j$ for $j\ge 1$.

## 1. The arrow, including the proper levels

**Private leaves.** Let $U^+$ be the matching complex after adding three private leaves to the last column, and let $\alpha:U\to U^+$ be inclusion. In $U^+$ let $L$ consist of matchings with grid part in $P$. A grid matching missing row $i$ is compatible with the private edge at row $i$. The only possible additional edges in this space are pairwise disjoint private edges. Hence $L$ is exactly the union of their three closed stars. The intersection for any nonempty set of indices is the closed star of the corresponding simplex, by pairwise compatibility of a matching. All intersections are contractible and the nerve is a simplex. Thus $L$ is contractible. Since $L$ is a subcomplex, its collapse gives a based equivalence
$$
c_+: U^+ \longrightarrow U^+/L = U/P,\qquad c_+\alpha=q.
$$
In particular $V$ is simply connected by the matching-number estimate applied to $U^+$.

**Passage to pairs.** For any labelled realization $W$ put
$$
P(W)=W(3)\cup W(5)\cup W(6).
$$
The three subcomplexes are the maximal proper levels. Their intersections are levels, including $W(0)$ for the triple intersection. Induction by pushouts along subcomplex inclusions shows that any level equivalence induces an equivalence of these unions. The same gluing argument applied to the pushout with a point gives an equivalence on quotients, commuting with the quotient arrows. A chosen inverse on each individual level need not agree on the overlaps. The argument only inverts whole arrows after forming these unions.

For the grid model $\mathcal S U=\Sigma^2|S^0*U|$, the union is exactly $\mathcal S P$, including the empty-face cell. The arc from pole to pole through $u_0$ belongs to $|S^0*P|$. Its collapse on both members of the pair gives the ordinary triple reduced suspensions of $(U,P)$ after the two outer suspensions. The collapse is an equivalence of each member, hence of quotients, and the quotient arrow is identified with $\Sigma^3q$. No levelwise assertion about an interval through an arbitrary base vertex is required here.

**State calculation.** For a terminal path with $j$ positive-time visits to $J_7$, put $d=\ell+j-1$. The potential in Section 7 gives total translation $\ell+j-a(X)$. The following dimensions subtract the common three suspensions. The entries refer to the full state before the proper levels are collapsed.

| Terminal state | Ordinary homology degrees | Dimensions of cells labelled $7$ |
|---|---:|---:|
| $J_7$ | $d$ | $d$ |
| $J_3,J_6$ | $d$ | none |
| $A_k,B_k,G$ | $d$ | $d+1$ if present |
| $E$ | $d$ | $d+1$ |
| $C_k$ including $C_0$, $D$ | none | $d+1$ |

Reflection preserves this table. In each state all cells surviving the proper-level collapse have one dimension, so the quotient is a wedge of spheres. For $A_k,B_k,G,E$, maps representing a homology basis by spheres can be taken cellular, hence land in the proper union. These maps give a homotopy equivalence onto the ordinary state by simple connectivity and homological Whitehead. In particular the map of that state to its quotient is nullhomotopic. The acyclic states are contractible. The only identity arrows are from $J_7$. This argument detects the homotopy class of the arrow, which would not follow from its homology matrix alone.

**Desuspension checks.** Every first return to $J_7$ has length at least ten and generating series $R/Q$. Hence $0\le j\le t=\lfloor\ell/10\rfloor$, and $j\ge1$ on a terminal $J_7$. The first possible unsuspended degrees are $\ell-1$ in $U$ and $\ell$ in $V$. Both spaces are simply connected, so homology vanishing gives connectivities $\ell-2$ and $\ell-1$. In particular
$$
\ell+t-1\le2(\ell-2),\qquad
\ell+t\le2(\ell-1).
$$
Write the suspended equivalences with domains $\Sigma^3(A\vee B)$ and $\Sigma^3(A\vee C)$ and codomains $\Sigma^3U$ and $\Sigma^3V$, respectively. Lift each sphere map separately, using the bijective range of suspension at each of the three steps. The bound improves at each further suspension. Homology and simple connectivity show that the lifted maps are equivalences. On each sphere in $A\vee B$, the two composites into $V$ have equal third suspensions. Injectivity in the second range proves equality of their based homotopy classes. Since the domains form a finite wedge, the square commutes in the based homotopy category. We have proved that
$$
q \simeq (A\vee B \xrightarrow{\mathrm{id}_A\vee0} A\vee C)
$$
in arrow coordinates, and the same conclusion holds for $\alpha$. All choices to this point concern only the fixed grid.

## 2. Natural maps and the optimal kernel

For a disjoint graph $H$, let $T=\mathcal M(H)$. Use $W*T$ for the topological join when $|T|\ne\varnothing$, based at the point of $W$ given by its basepoint. When $T=\{\varnothing\}$ use $W*T=W$, as for the simplicial join. The structure map out of the empty-realization case includes $W$ at its join endpoint. The construction accepts continuous based maps of $W$, which need not be simplicial. Collapsing the contractible subcomplex $\{*\}*T$ gives a natural equivalence to $W\wedge |S^0*T|$. For an edgeless tail it is the identity after the identification with $W\wedge S^0$. This avoids choosing a vertex of a possibly disconnected tail.

Let $Y=U*T$ and let $X$ be the matching complex after any set of joining edges. Write $i:Y\hookrightarrow X$. There is a simplicial map
$$
\phi:X\longrightarrow U^+*T
$$
fixing grid and tail edges and sending every joining edge to the private leaf edge on its row. A matching contains at most one joining edge at each row. The new private endpoints cause no additional conflicts with the tail. Thus $\phi$ is well defined and $\phi i=\alpha*1$ strictly. The construction is natural for all graph inclusions fixing the grid and preserving the two sides.

Take $s:A\to U$ from the source coordinates and $p_0:V\to A$ from the target coordinates. A section and left inverse are given by
$$
s_F=i(s*1),\qquad p_F=((p_0c_+)*1)\phi .
$$
Their composite is $(p_0qs)*1$, homotopic to the identity via the same grid homotopy joined with the identity at every tail. The choice of a complementary splitting can also be made naturally, as shown in Section 3 below.

For any fixed coefficient group $D$ the image of $i_*$ contains $(s_F)_*\widetilde H_*(A*T;D)$ as a direct summand, by restriction of $(p_F)_*$. More intrinsically,
$$
\ker i_* \ \subseteq\ \ker (\alpha*1)_*.
$$
Adjoining three isolated vertices to $H$ leaves its matching complex unchanged. Taking just their private joining edges gives $X=U^+*T$ and realizes equality. In the arrow coordinates $\alpha*1$ factors through $s_F$ up to homotopy and therefore has exactly the stated image. Any larger joining set containing these three private edges also realizes equality, by factoring the inclusion through this example. This uses actual maps and works equally with torsion and arbitrary fixed coefficients. The canonically defined surviving quotient in the source is $\widetilde H_*(Y;D)/\ker(\alpha*1)_*$. An identification with a chosen wedge is additional data.

If the vertex set may not be enlarged, this maximum kernel need not be attained. For the empty graph on no vertices the only joining set is empty. At ten columns all 273 degree-nine classes then remain. The sharp statement concerns the incoming image after allowing isolated vertices. It makes no assertion that the whole target homology is minimal.

## 3. A natural complement by one compression on the grid

This argument requires just the arrow coordinates, the cofibration $P\subset U$, and $\dim U<\min\dim(A)+\min\dim(B)$, where minima refer to nonbasepoint sphere dimensions and the condition is vacuous for an empty factor. In the application, $\dim U\le\lfloor3\ell/2\rfloor-1<2\ell-1$.

Choose a cellular projection $r_0:U\to B$ in the source coordinates. On $P$ the map $(p_0q,r_0):U\to A\times B$ already lands in the copy of $B$ and is cellular. By cellular approximation relative to $P$, it can be deformed into the wedge, since the product has no mixed cells of dimension $\le\dim U$. This gives a based homotopy equivalence
$$
f:U\longrightarrow A\vee B,\qquad f(P)\subset B,\qquad
\operatorname{pr}_A f\simeq p_0q\ \text{rel }P.
$$
Indeed the projections give the two coordinate projections on homology. They also give $fs\simeq j_A$ after passage to the product. For this last assertion in the wedge, either choose $s=f^{-1}j_A$, which preserves the arrow coordinates up to homotopy on the $A$ factor, or compress the product homotopy on $A\times I$ relative to its ends. Here $\dim A+1\le\ell+t<2\ell-1$. Put $r=\operatorname{pr}_B f$.

Let $Z\subseteq X$ consist of matchings with grid part in $P$. Every matching using a joining edge belongs to $Z$, and $Y\cap Z=P*T$. Define
$$
C_F=(B*T)\cup_{P*T} Z,\qquad
D_F=(A*T)\cup_{\{*\}*T} C_F ,
$$
where the first gluing uses $(r|_P)*1$ and the inclusion. The map of pushouts
$$
X=(U*T)\cup_{P*T}Z \longrightarrow
((A\vee B)*T)\cup_{P*T}Z = D_F
$$
uses $f*1$ and the identity. It is a homotopy equivalence. Both pushouts calculate homotopy pushouts because $P*T\hookrightarrow Z$ is a cofibration. No injectivity of $r|_P$ is needed. The second displayed identification uses the join decomposition over the common cone $\{*\}*T$. The inclusion of that cone in $C_F$ is a cofibration, by cobase change of $P*T\hookrightarrow Z$ followed by composition with the cone inclusion in $B*T$. The canonical map
$$
(A*T)\vee C_F \longrightarrow D_F
$$
is an equivalence by gluing the inclusion of the basepoint into the contractible common cone. These are natural maps of spaces for every allowed inclusion of attachments.

The section corresponds to the first wedge inclusion since $fs\simeq j_A$. To check the first projection, send all grid and joining vertices of $Z$ to the basepoint of $A$ and fix the tail vertices. This maps $Z$ into the common cone. Together with $(\operatorname{pr}_A f)*1$ on $Y$ it gives the projection under the above equivalences. On $Z$, the map $p_F$ of Section 2 has exactly the same description, since $c_+$ collapses the union of private stars. On $Y$ the two maps agree up to the fixed homotopy relative to $P$ joined with $1_T$. Hence the projection is $p_F$ in the based homotopy category. The complement $C_F$ is functorial after fixing the grid data. No simultaneous splitting for varying grid length is inferred.

**Check of the proposed alternative with a mapping cylinder.** It is valid, although the preceding argument avoids all tail dimension estimates. With $m,h,r,a,c$ as in the manuscript, $\dim A_H+1\le\ell+t+r\le h+r-1$. Also
$$
a+c+2\ge \ell+r+\lfloor(m-1)/2\rfloor\ge h+r.
$$
For even $r$ the first inequality is an equality, including $r=0$. For odd $r$ replace the floor in the middle expression by $\lfloor m/2\rfloor$ to get equality. The second inequality follows from $h\le m+2$ and $\ell+\lfloor(m-1)/2\rfloor-m-2=\lceil\ell/4\rceil-3\ge0$. The mapping cone has the required connectivity because the section splits on homology and the cone is simply connected. Relative compression on the reduced mapping cylinder then preserves the specified incoming inclusion. A retraction alone would be insufficient for a wedge decomposition.

## 4. A direct unsuspended realization starting at four columns

This is an alternative to the suspension step. It uses the original chain transitions and the extension argument of the realization lemma, with the target allowed to have several vertices and one-cells.

**Seed.** The transitions give
$$
T^4J_7\simeq A_3[3]\oplus 3(J_3\oplus J_6)[4]
       \oplus (D\oplus\overline D)[3].
$$
Subtract one from each degree to recover the actual simplicial dimension. The resulting model lies in degrees $2,3,4$, its four-cells all have label $7$, and its ordinary $H_2$ is zero. The labelled projection from the augmented simplicial chains to the chains relative to $u_0$ has kernel the contractible pair consisting of $u_0$ and the empty face, both of label zero. It gives a homology isomorphism on every level. Compose the small-to-large chain map with this projection.

Each level of $M_4$ is simply connected. Start with $M_3$, whose simple connectivity has an independent elementary proof in Section 6. Add only edges permitted by the selected fourth-column mask. Removing the endpoints of any such new edge deletes at most one vertex of the first three columns. At least three edges of a fixed four-matching in that subgrid survive, so the attaching link is connected by the matching-number estimate. Van Kampen applies at each insertion. The mere inclusion of a single matching simplex would not by itself prove connectedness. The estimate is applied to the entire matching complex of the endpoint-deleted graph.

The realization lemma's proof applies to this target using cellular chains relative to $u_0$. A simply connected CW level has simply connected two-skeleton, and passing to the $d$-skeleton preserves vanishing below $d$ for $d\ge2$. The bottom Hurewicz and subsequent relative Hurewicz arguments therefore go through. Top homology injects into cellular chains in the relevant skeleton exactly as before. The source still has one vertex and no one-cells. This gives a level equivalence from the small wedge to $M_4$.

**Induction.** Every subsequent added grid edge $e$ is disjoint from $u_0$. The compatible subcomplex contains $u_0$, and collapsing the edge $[u_0,e]$ in the ordinary attached cone gives the reduced cone construction. On each level allowing $e$ the collapsed edge is a contractible subcomplex. Every other level meets it only at $u_0$. This is one level-preserving comparison. The lifted degree translation uses the sign convention in the column functor lemma. After the initial stage, every input shift is at least two, since $\ell+j-a(X)-1\ge2$ for $\ell\ge4$. The transition width checks thus continue to hold. This proves an unsuspended zigzag of level equivalences. No direct inverse of a chosen level map, simultaneously preserving all the labels, has been assumed.

**All attachments at once.** For completeness, let $K$ be the matching complex formed from the joining and tail edges alone. For a face $\sigma$ of $K$, let $\lambda(\sigma)$ be the rows of the last column unoccupied by $\sigma$. With an auxiliary cone vertex $v$, put
$$
E_K(W)=
\frac{\displaystyle\bigcup_{\sigma\in K}
 W(\lambda(\sigma))\times |v*\sigma|}
{\displaystyle
 \{*\}\times|v*K|\ \cup\
 \bigcup_{\varnothing\ne\sigma\in K}
 W(\lambda(\sigma))\times|\sigma|}.
$$
Here $v*\varnothing$ is a single point. The numerator is a subspace of $W(7)\times |v*K|$. On a genuine grid, the coordinate of $v$ is the total barycentric mass of the grid part. At positive mass the normalized grid point is unique, and at zero mass the exterior face lies in the collapsed cone. This gives a natural homeomorphism $E_K(U)\cong X/(u_0*K)$ by compactness and Hausdorffness. The collapsed subcomplex is a cone, including the point case.

Begin with $W(7)$ and add the exterior faces by increasing size $m\ge1$. The piece for $\sigma$ has the form $W(\lambda(\sigma))\times\Delta^m$, attached along
$$
W(\lambda(\sigma))\times\partial\Delta^m
 \cup\ \{*\}\times\Delta^m.
$$
The face opposite $v$ is collapsed, and the other faces use the inclusions into the levels for smaller exterior faces. Each attaching pair is a CW pair. Induction by gluing proves that a level equivalence induces an equivalence on $E_K$. The construction is natural in the exterior graph and preserves based wedges. A full-label sphere gives exactly $E_T$ of that sphere, since every face using a joining edge forces the allowed mask to be proper. This provides the simultaneous wedge splitting directly from the unsuspended level model. For the sharpness statement one still needs the arrow calculation, or equivalently the private-leaf comparison above.

## Conclusion

The proposal survives the checks of sublevel unions, dimensions, basepoints, torsion, and changes of tail. A concise proof can use the fixed-grid arrow, the private-leaf simplicial map, and a single relative cellular approximation. Starting at four columns provides a second route that removes the desuspension argument altogether. The resulting naturality is with respect to attachments of a fixed grid. It gives neither a canonical basis nor a splitting compatible with all changes of grid length.
