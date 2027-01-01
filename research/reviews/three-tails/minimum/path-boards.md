# Pointwise classification for a fixed path tail

This optional companion to **triangle.md** concerns $P_3$ on the same three vertices. It gives an independent explanation of why pointwise splitting does not decide naturality. Notation for the terminal states, row masks, normalizations and shifts is as in that companion.

Let $x,y$ be the leaves and $z$ the centre. Use the two tail edges $a=zx,\ b=zy$. Let $R\subseteq\{1,2,4\}$ consist of rows in which the joining edge $g_r=(r,z)$ is present. For each $r\in R$, there are zero, one or two complete three-rook placements containing $g_r$. Let $c$ count the rows with at least one such completion and $d$ the rows with both. Then the total number of placements is $t=c+d$. As before, $N_r$ counts pairs of rooks leaving row $r$ unused.

## Statements

1. At every individual board, the old image is a direct summand in homology, for every coefficient group. For every nonzero coefficient group the old source injects precisely when $n\le7$ or $d=0$. On the full diagram a natural image retraction exists precisely for $1\le n\le7$. The obstruction for larger $n$ already involves three boards with $d=0$.
2. The only possible integral torsion is $\mathbb Z/3$, entirely in the old image. It occurs just when $n\ge8$ and $d\ge2$. Equivalently, all six possible joins to the leaves are present and there are at least two joins to the centre. Four of the 512 boards meet that condition. On these boards the torsion multiplicities in degree $n+j$ are the full-triangle multiplicities
   $$
   [x^n]\,U(x)^j\frac{2x^7s(x)}{(1-x-x^3)(1-x)}
   $$
   of **triangle.md**. In particular, deleting the tail edge $xy$ on the full joining board preserves all these torsion multiplicities.
3. Each individual space is homotopy equivalent to a wedge of spheres and Moore spaces $M(\mathbb Z/3,m)=S^m\cup_3 e^{m+1}$. For $n=1$ the only possible disconnected case is a connected graph up to homotopy together with an isolated point.

### Rank formulas

The following formulas are in normalized size degree. An occurrence translated by $r$ puts degree $i$ in simplicial degree $r+i-1$. Reflected states use reflected row bits. Write $h_i$ for the free rank. All unlisted groups vanish. The only possible torsion is specified explicitly below.

* $J_u$ contributes $h_1=1+\#\{r\in R:r\notin u\}$, where bit containment is intended. The state $E$ contributes $h_1=1+|R\cap\{1,2\}|$. In each case one generator is old.
* $D$ contributes $h_2=N_1+N_2-t$, with no old classes.
* $G$ contributes $h_2=1+|R\cap\{1,4\}|+N_4-t$. One generator is old.
* For $A_k$ put $e=\mathbf1_{\{2\in R,\ k\equiv0\bmod3\}}$. Put $e'=e$ if a leaf join in either outer row is present, and $e'=0$ otherwise. Then
  $$
  h_1=e-e',\qquad h_2=b_k+(N_1+N_4-t)(p+1-l)+N_2(p+1)-e'.
  $$
  The old rank is $b_k$ in degree two.
* $C_0$ contributes $h_1=\mathbf1_{\{4\in R\}}$. For $C_k,\ k\ge1$, and each $r\in R$, take the maximal nonempty runs of the coloured path avoiding colour $r$. A run is hit if one of its vertices has colour $i$ and the row distinct from $r,i$ contains a leaf join. Let $u$ count all these runs over all $r$, and $u'$ count those hit. Then $h_1=u-u'$ and $h_2=\sum_i N_{\chi_i}-u'$, where the sum is over the path vertices of colours $\chi_i$. There is no old image.
* In $B_k$ write $s=s_k,\ b=s+1$. Let
  $$
  J_s(d)=
  \begin{cases}
  \mathbb Z^b & s=0\ \text{or } d=0,\\
  \mathbb Z & s>0,\ d=1,\\
  \mathbb Z/3 &s>0,\ d\ge2 .
  \end{cases}
  $$
  The actual old image is $J_s(d)$ in size degree two. The entire group in that degree is its direct sum with a free group of rank
  $$
  b\,|R\cap\{1,4\}|+(p+1)\mathbf1_{2\in R}-sc+
      \mathbf1_{k\equiv0\bmod3}(N_2-t).
  $$
  Size degree three is free of rank $sd-b+\operatorname{rank} J_s(d)$.

## Derivation

Use the filtration and exterior signs of **triangle.md**. At zero joins the old homology is $(a-b)H_*(W)$ raised by one. At one join a leaf join has a remaining tail edge, so its quotient summand is acyclic. A centre join $g_r$ has no remaining tail edge. The chain map taking an allowed old chain $u$ to $(g_r-b)u$ splits this one-join quotient summand, with the usual differential sign for a suspension. Indeed
$$
 \partial((g_r-b)u)=-(g_r-b)\partial u.
$$
Consequently the homology of $C_{\le1}$ is the direct sum of the old group and one copy of $H_*(W(7-r))$ raised by one for each $r\in R$.

In $Q=C(F)/C_{\le1}$ the pair and triple layers are unchanged from the triangle. Their exact sequence identifies $H_2(Q)$ with the free group of unfilled pair vertices modulo the disjoint signed relations from triples, and $H_3(Q)$ with the free group on the all-filled columns. More explicitly, projecting the boundary of $fghv$ into the three pair homologies gives the alternating sum over its unfilled faces. Distinct triples use disjoint pairs. An all-filled column occurs precisely in $B_k$ at $v_i$ for $i\in I_k$. The singleton table in **triangle.md** gives all the entries here.

The remaining exact sequence is
$$
 0\longrightarrow H_3(C(F))\longrightarrow H_3(Q)
 \xrightarrow{\Delta_3} H_2(C_{\le1})
 \longrightarrow H_2(C(F))\longrightarrow H_2(Q)
 \xrightarrow{\Delta_2} H_1(C_{\le1})
 \longrightarrow H_1(C(F))\longrightarrow 0 .
$$
All groups of $C_{\le1}$ and $Q$ displayed here are free. In particular the extension by $\ker\Delta_2$ splits at every individual board.

### The lower connecting map

A pair $fh$ over an unfilled vertex $v$ maps to $hv-fv$. A leaf join may be replaced here by its unique disjoint tail edge, by taking the boundary of the disjoint product with $v$. In every state allowing pairs $H_0(W)=0$, so the old part of this difference vanishes. There can be at most one centre join in a pair. Its contribution in row $r$ is, up to sign, $[v]$ in $H_0(W(7-r))$.

In $A_k$ the only available coordinate is $v_0$ in the row-2 summand for residue zero. It is hit exactly in the case counted by $e'$. In $C_k$ the degree-zero basis in each proper level is the set of components of its induced subpath. Thus each column hits a single run or zero, giving the stated count. At $C_0$ only row 4 can contribute and no pair is allowed. The two-bit levels of $B_k,G,D$ have no degree-zero homology. For $J_u,E$ there are no pairs, and their two-bit restrictions give exactly the extra size-one coordinates in the list. These observations calculate $\Delta_2$, including primitivity of its image.

### The upper connecting map

Use $B_k$ and the notation $t_1=a_i,\ t_2=\beta_i,\ t_4=\gamma_{i+1}$ from **triangle.md**. For $T=(f,g,h)$ in row order the relative cycle
$$
 fghv_i-fg t_4+fh t_2-gh t_1
$$
has boundary
$$
 h(t_2-t_1)+f(t_4-t_2)-g(t_4-t_1).
$$
Each joining edge multiplies a cycle in its allowed two-bit restriction. Its class in the full old state is respectively $w_{i-1},w_i-w_{i-1},w_i$. A leaf join at $y$ can be replaced by $a$, and one at $x$ by $b$. Write a centre join $g_r$ as $b+(g_r-b)$. These formulas compute the image in $H_2(C_{\le1})$.

For each fixed centre row the first available triple, at all $s$ indices, gives the following coordinates in its own $(g_r-b)$ summand. The final column gives the old relations obtained by subtracting the two possible triple orientations at that centre if both occur, up to a common sign and with the old factor $a-b$ suppressed.

| Centre row $r$ | Coordinates in its own summand | Relations if both orientations occur |
|---|---|---|
| 1 | $w_i-w_{i-1}$ | $w_{i-1}+w_i$ |
| 2 | $-w_i$ | $2w_{i-1}-w_i$ |
| 4 | $w_{i-1}$ | $2w_i-w_{i-1}$ |

The coordinates shown use the known injections of the two-bit homologies into $H_1(B_k)$. For outer rows these are isomorphisms. For row 2 the image omits only the extra $w_{-1}$ in residue two. Therefore every first group of $s$ columns is a primitive independent family in its own summand. For row 1 the consecutive differences extend to a basis by adding the first vector of the original chain. For the other rows this is a subset of a basis. Eliminating these $sc$ pivots leaves precisely the old relations in the last column of the table. This uses no division and changes no old generator. Different centres have separate summands, so there are no other relations on the old image.

After numbering the consecutive indices from 0 through $s$, one row of relations leaves a free cyclic group when $s\ge1$. The second or third row alone uses forward or backward elimination respectively. Any two rows imply the third since the first is the sum of the other two. Together they imply $w_i=-w_{i-1}$ and $3w_{i-1}=0$. The assignment $w_i\mapsto(-1)^i\bmod3$ proves that the surviving group is exactly $\mathbb Z/3$. There are $st$ original columns and their rank is $sc+b-\operatorname{rank}J_s(d)$. This gives the asserted size-three rank, including the case $s=0$.

The calculations use free presentations with the old part preserved under the eliminations. For arbitrary coefficients, the same exact sequence and pivots work after tensoring the free layers. The kernel of the lower connecting map is a direct summand of the free integral pair quotient, and a chosen integral splitting into $H_2(C(F))$ gives a splitting for these coordinates after changing coefficients. The image is therefore a direct summand at each board for every coefficient group. In the $B$ case its size-two group becomes $J_s(d)\otimes D'$ for coefficients $D'$. As in the triangle, the upper group can gain $D'[3]$.

If two rows have both completions then all three rows have both leaf joins, since the two complementary pairs of rows cover all rows. The converse follows by taking both orders of the leaves. This proves the characterization of the four torsion boards. The counting of terminal $B_k,\ k\ge1$, is the same as for the full triangle. The $B_1$ summand in every length from eight onward gives the injection threshold, because a single relation in the last column of the table has a unit coefficient. The naturality question is settled separately in **report.md**, where the two forcing boards have just one triple each.

### Homotopy types

At $n\ge4$ use the labelled grid wedge and its extended terminal spaces as in **triangle.md**. They are simply connected. Each has reduced homology supported in at most two consecutive dimensions $m,m+1$, $m\ge2$, with the upper group free. The following argument permits torsion in the lower group. Use Hurewicz to represent its free generators and its order-three generators by $m$-spheres. Each of the latter maps extends across the degree-three attachment by the same Hurewicz isomorphism. The resulting wedge $A$ of lower spheres and Moore spaces maps to the terminal space $Y$ by an isomorphism on $H_m$ and has zero $H_{m+1}$. In the mapping cylinder the pair $(Y,A)$ is $m$-connected. Relative Hurewicz identifies $\pi_{m+1}(Y,A)$ with $H_{m+1}(Y,A)\cong H_{m+1}(Y)$. Every such class lifts to an absolute sphere map, since $\pi_m(A)\to\pi_m(Y)$ is injective. Add these spheres on a basis and use the homological Whitehead theorem.

For $n=2,3$ the old grid complex is connected. For the single centre join, the attaching base is the grid matching complex with the corresponding last-column vertex forbidden. For $n=2$ these three bases are the trees $U_r$ in **targets.tex**. For $n=3$ each contains the connected $M_2$ and every added last-column edge avoids an edge of the first column. Thus the single-join attaching bases are connected, including the leaf joins with a residual point factor. The pair and triple attaching bases are connected for the same reason as in the triangle proof. Van Kampen gives simple connectivity, and the ranks above at $A_1,A_2,J_3,J_6$ give only free homology in dimension $n$.

For $n=1$ every triangle collapses across a free edge by the six-vertex argument. Reduced $H_0$ has rank $e-e'$. When positive, the centre join in row 2 is an isolated vertex of the matching complex, since it conflicts with the two grid edges, both tail edges, and every present join. The remaining component is connected. This gives the asserted wedge convention, including one $S^0$ exactly when necessary.

The check **verify.py --part minimum** compares the full formulas and the quotient by old classes with integer matrices at all 512 boards for each tested terminal. The direct grid test also compares both tails on the full board and selected smaller boards through length ten.
