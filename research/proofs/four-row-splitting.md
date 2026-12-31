# Geometric splittings for four rows

**[PROVED]** The following corollaries use the notation of the [support](four-row-support.md) and [top-rank](four-row-top.md) proofs. The splittings themselves require only the two explicit cycles in §1 of the top proof. The identification of *all* the highest-dimensional generators of an even strip also uses the upper bound in that proof.

Write $X_n=M(P_4\square P_n)$ and $X_0=\{\varnothing\}$. All joins of simplicial complexes below are simplicial joins. In particular $K*X_0=K$. For a nonempty realization, $\Sigma^s K$ denotes its $s$-fold suspension. Interpret $\Sigma^s\{\varnothing\}$ as $S^{s-1}$ for $s>0$. We identify finite simplicial complexes with their realizations when discussing homotopy equivalences.

## The two pattern spheres

Let $Q_2$ consist of the twelve triangles supporting $z_2$ and their subfaces. We use the edge names $0,\ldots,7$ of the two-column cycle. For a facet $p$ of a complex $Q$, write $D(Q,p)$ for the subcomplex obtained by removing just the face $p$ and retaining all proper subfaces.

**Lemma.** The complex $Q_2$ is a triangulated $2$-sphere. Both $D(Q_2,135)$ and $D(Q_2,047)$ are triangulated discs.

**Proof.** In each row of the following table start with the first triangle and attach the remaining triangles in order. Each parenthesis lists the entire intersection of the new triangle with the preceding union by its maximal edges.

| Omitted face | Triangle order and attaching edges |
|---|---|
| $135$ | $025,\ 256(25),\ 156(56),\ 246(26),\ 035(05),\ 037(03),\ 024(02,24),\ 146(16,46),\ 047(04,07),\ 147(14,47),\ 137(17,37)$ |
| $047$ | $025,\ 256(25),\ 156(56),\ 135(15),\ 246(26),\ 035(05,35),\ 037(03),\ 024(02,24),\ 146(16,46),\ 137(13,37),\ 147(14,17)$ |

The listed one or two consecutive edges are boundary edges at each step, as one checks by keeping the edges used exactly once. There are no further intersection vertices. Thus every intermediate union is a disc. Its final boundary is the three edges of the omitted triangle. Gluing that triangle back gives $S^2$. The coherent orientations in $z_2$ give a fundamental cycle. $\square$

Write $Q_4$ for the join of the two rotated copies of $Q_2$ in the upper and lower rectangles of the four-column block. It is a triangulated $S^5$, with fundamental cycle $z_4$ after the sign choice of the top proof. The pattern $a=(M_1,L_2,N_2)$ is the facet $135$ of $Q_2$. The pattern $b=(L_4,N_4,A_1,C_1,B_2,D_2)$ is the join of the two facets $047$ of the rotated copies. In particular the coefficient of $b$ before the sign adjustment is $-1$ in the stated edge order.

For any two such complexes $Q,Q'$ and facets $p,p'$ with contractible deletions, the deletion in the join is

$$
D(Q*Q',p\cup p')=
\bigl(D(Q,p)*Q'\bigr)\ \cup\
\bigl(Q*D(Q',p')\bigr).
$$

Both pieces and their intersection $D(Q,p)*D(Q',p')$ are contractible. Their union is contractible, since the inclusions of the intersection are cofibrations. Hence $D(Q_4,b)$ is contractible. The same argument works for any nonempty finite join of the two pattern spheres with the corresponding joined facet.

We will use the following elementary gluing fact. If two path-connected finite complexes $B,C$ meet in a nonempty contractible subcomplex $D$, the union is homotopy equivalent to $B\vee C$. Indeed, collapsing $D$ in $B\cup C$, in $B$ and in $C$ gives homotopy equivalences by [Hatcher, Proposition 0.17](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=24), and the quotient of the union is $(B/D)\vee(C/D)$. With the wedge based at a point of $D$, the two inclusions induce the equivalence. Basepoints can be moved along paths in the old union when several such gluings are made. In particular the homology maps from the summands are the ones induced by inclusion.

## A splitting at the first two patterns

**Corollary 1.** For $n\ge4$, let $Y_n$ consist of the matchings containing neither of the initial patterns $a,b$. Then

$$
X_n\simeq Y_n\vee\Sigma^3 X_{n-2}\vee\Sigma^6 X_{n-4}.
$$

The last summand is $S^5$ when $n=4$. The two suspended summands induce the sections of the chain decomposition (1) in the [top-rank proof](four-row-top.md) on reduced homology.

**Proof.** On the indicated disjoint blocks of columns form

$$
U_a=Q_2*X_{n-2},\qquad U_b=Q_4*X_{n-4}.
$$

These are subcomplexes of $X_n$. Both patterns are maximal matchings within their blocks and cover the last column of their blocks. Thus every matching containing $a$ lies in $U_a$ and every matching containing $b$ lies in $U_b$. No face of $U_a$ can contain $b$ since $U_a$ lacks the horizontal edges $B_2,D_2$ at the cut. No face of $U_b$ can contain $a$ since the two rotated blocks omit $M_1$. It follows that

$$
\begin{aligned}
 X_n &= Y_n\cup U_a\cup U_b,\\
 Y_n\cap U_a &= D(Q_2,a)*X_{n-2},\\
 (Y_n\cup U_a)\cap U_b &= D(Q_4,b)*X_{n-4}.
\end{aligned}
$$

Both intersections are nonempty and contractible. The complex $Y_n$ contains the entire $1$-skeleton of $X_n$. It is connected since the grid contains three pairwise disjoint edges, and every edge is disjoint from at least one of those three. The two joins are connected. Apply the gluing fact twice. Joining a triangulated $S^{s-1}$ with a nonempty complex gives an $s$-fold suspension. The fundamental cycles of the two spheres yield exactly the two join maps in the chain computation. $\square$

## Even strips with arbitrary attachments

**Corollary 2.** Let $m\ge1$. Start with the disjoint union of the $4\times 2m$ grid and any finite simple graph $H$. Add any set of edges from the final grid column to $H$, obtaining $G$. Then there is a subcomplex $Y\subseteq M(G)$ such that

$$
M(G)\ \simeq\ Y\ \vee\
\bigvee^{F_{m+1}}\Sigma^{3m}M(H).
$$

When $H$ has no edges the displayed suspended factors are $S^{3m-1}$. For the unmodified grid these spheres carry the full highest nonzero homology group with its basis from the top proof.

**Proof.** For each composition $w$ of $m$ into parts $1,2$, use consecutive blocks of widths twice the parts. In each two-column block take the pattern $a$ and in each four-column block the pattern $b$, translated to the relevant columns. Write $p_w$ for their union and $Q_w$ for the join of the corresponding copies of $Q_2,Q_4$. Then $Q_w$ is a sphere of dimension $3m-1$, $p_w$ is a facet of size $3m$, and $D(Q_w,p_w)$ is contractible by the join argument above.

The matching $p_w$ is maximal in the grid. Every internal seam meets the fully covered final column of its left block, and each pattern is maximal within its own block. The entire final column of the grid is also covered. Consequently every face containing $p_w$ is $p_w$ followed by an arbitrary matching of $H$.

For distinct words $w,w'$, consider their first differing block. After the common prefix, the two-column choice omits both edges crossing its right cut that are required by $b$, and the four-column choice omits the first middle vertical required by $a$. Thus $Q_w*M(H)$ has no face containing $p_{w'}$. The argument uses no restrictions on how the added graph edges meet each other.

Let $Y$ consist of the matchings containing none of the $p_w$. Begin with $Y$ and adjoin each $Q_w*M(H)$ once, in any order. The resulting union is $M(G)$. At the step for $w$ the intersection with the preceding union is exactly

$$
D(Q_w,p_w)*M(H),
$$

which is nonempty and contractible even when $H$ has no edges. Again $Y$ has the same connected $1$-skeleton as $M(G)$, since each forbidden face has at least three edges and the initial grid contains a matching of size three. The gluing fact proves the splitting. The number of words is $F_{m+1}$ by conditioning on their first part. For the pure grid the fundamental cycles of the joined spheres are the stated basis by the rank and basis theorem. $\square$

**Attachment sites.** The same proof permits additions from any grid vertices to $H$ if one retains just the words whose matchings $p_w$ cover every grid endpoint of the added edges. Define $Y$ by forbidding precisely those retained patterns and replace $F_{m+1}$ by their number. For example, attaching also at the third row of the first column preserves all the summands, since both initial choices cover that vertex.

**Example.** Taking $H=K_7$ gives a direct summand $(\mathbb Z/3)^{F_{m+1}}$ in $\widetilde H_{3m+1}(M(G);\mathbb Z)$ by Bouc's computation of $\widetilde H_1(M(K_7);\mathbb Z)$, as stated in [Jonsson, Theorem 4.2](https://arxiv.org/pdf/1203.5641v1#page=13). These decompositions leave the homotopy type of the remaining subcomplex open.
