# Referee report on the edgeless-exterior theorem

I examined the frozen version of **targets.tex**, using the adjacent frozen files for definitions and dependencies. Line numbers below refer to that version. The scope is the target classification and the results it uses. This report makes no claim about other sections, bibliographic priority, or an external review process.

## Verdict

I found no counterexample to the classification, no missing short length, and no obstruction to the asserted integral freeness. One explanatory claim in lines 243–245 needs correction. The proposed use of the simultaneous image splitting is valid but unnecessary. A terminal state cannot have both bottom and top nonzero homology in the three-degree range mentioned there. This gives a shorter proof with fewer dependencies. A second improvement computes every top rank by elementary column counts.

## Main correction, lines 225–245

**For each terminal, $h_1h_3=0$.** This is nearly immediate from the two rank formulas, but the proof must account for the extra $\iota$ term.

* If $h_3>0$, one augmented board has a placement of three rooks. At most one uses the extra column. The original board therefore has a disjoint pair, meeting at least one outer row. This already kills the entire old image for $B_k,G$, including their reflections. In $D$ the old image is always zero.
* In $A_k$ the extra column is empty. All three rooks lie in $F$, hence $S=7$ and the old image is zero. Any middle-row cell is disjoint from at least one of the two outer rooks, since those have distinct columns. Thus $\iota=0$ as well.

The rank formulas also give $h_0=0$ in these four families. In $J_a,E,C_k$ the two-degree support is explicit. The global wedge can span a wider range because translates of different terminals need not coincide. The proof only uses the support of one terminal at a time. In particular, the last sentence of lines 243–245 describes at best an apparent possibility before applying the formulas. The argument does not need the geometric part of the image theorem.

Suggested replacement for lines 226–245 follows.

~~~tex
For $n\ge4$ apply Proposition~\ref{prop:diagram} and
Lemma~\ref{lem:extension}. Each enlarged terminal is simply
connected, since its nonbasepoint cells have dimension at least
two. It suffices to show that its reduced homology is supported in
at most two consecutive degrees. This has already been proved for
$J_a,E,C_k$. For $A_k,B_k,D,G$ we have $h_0=0$. Suppose $h_3>0$.
Some $F^{U_v}$ admits three nonattacking rooks. At least two lie
in $F$, so an outer row is met. Hence $h_1=0$ for $B_k,D,G$.
In $A_k$ the added column is empty, so all three rooks lie in $F$
and $r_W=0$. Each middle-row cell is disjoint from at least one of
the two outer rooks, which occupy distinct columns. Thus $\iota=0$
and $h_1=0$ also in this case. This proves the required support,
including reflections. The preceding two-degree argument applies
to each terminal separately.
~~~

If the original proof is retained, the old level of mask 5 for residue-zero $A_k$ is a sphere of dimension $d$ by the filling basis and simple connectivity. With an isolated joining edge restored, the cone map factors through the old $d$-connected state, splits off $S^{d+1}$, and preserves the old subspace up to a homotopy relative to it. This proves the old image is unchanged even if the own family changes after removing edges. The splitting in **patterns.tex** is constructed separately on terminals, so its complement in a given terminal is indeed a homotopy retract. No comparison of retractions across distinct own families is required. These checks remove a possible concern about naturality, although the shorter proof bypasses it.

## Optional stronger counting formula, lines 169–210

One may eliminate the triangle-boundary rank computation in lines 189–190. This is a consequence of the existing proof of the board lemma. Let $P$ be any board, including an augmented board in the theorem. Write $B(P)=\operatorname{rank}H_2(\mathcal R(P);\mathbb Z)$. Discard empty columns.

For at most four columns $B(P)$ is the indicator of the full $3\times4$ board. Otherwise choose a row through a one-cell column if there is one, or a row of maximum size if there is none. Its column set is $C$, and those of the other two rows are $A,B$. Missing rows have empty column sets. Define
$$
 \phi(A,B)=\big[(|A|-1)_+(|B|-1)_+-|A\cap B|\big]_+,
 \qquad x_+=\max(x,0).
$$
Then
$$
 B(P)=\sum_{c\in C}\phi(A\setminus\{c\},B\setminus\{c\})-\phi(A,B).
$$

Indeed, the two-row graph $L$ has first Betti number $\phi(A,B)$. It is a forest if one side has at most one vertex. If both sides have at least two vertices and one side has at least three, any two vertices on the smaller side share a neighbor on the larger side and every vertex has a neighbor. The graph is connected and has $|A||B|-|A\cap B|$ edges. For two vertices on each side the four-cycle survives exactly when no equal-column pair was removed.

Let $L_c$ be $L$ with column $c$ deleted. The relative chain groups for $(\mathcal R(P),L)$ are the sum of the relative groups for the cones on $L_c$. Cones only intersect one another in $L$. In degree two the long exact sequence gives
$$
 0\longrightarrow H_2(\mathcal R(P))
 \longrightarrow\bigoplus_{c\in C}H_1(L_c)
 \longrightarrow H_1(L).
$$
The last map comprises the inclusions up to signs. It is onto because a one-cell column gives $L_c=L$, or because the chordless-cycle argument of lines 59–71 supplies normal generators and hence generators after abelianization. Taking ranks gives the formula. Empty bases cause no problem in relative degree two. For a fixed row the summands depend only on membership of $c$ in the other two rows, so the seven column multiplicities suffice. This also yields an economical independent implementation of the high-degree ranks.

## Detailed proof audit

### Board classification and the first length, lines 22–94

* At most four columns can be embedded in the full $3\times4$ board. The full complex is connected, has vertex links $K_{3,3}$ minus a perfect matching, and has face counts $12,36,24$. Two adjacent triangles exchange the unused column with the chosen column of the same row. This reverses the sign prescribed in row order, and the common edge has the same incidence-position sign. The closed surface is orientable with Euler characteristic zero. Every cell is in a triangle, so a proper board misses a triangle. In the connected triangle adjacency graph any nonempty set of remaining triangles has an edge across its boundary. The shared one-simplex is still in the remaining triangle and has no second coface, hence is free. This proves the whole collapse even after several deletions.
* If $e$ is alone in its column, the link of any distinct cell in its row lies in the star of $e$. Any face outside that star uses exactly one such cell. Collapsing the star produces one unreduced suspension per nonempty link, with a separate isolated point for every empty link. A disconnected graph suspends to a wedge of circles and two-spheres, as seen by contracting a spanning forest and a suspension arc. The empty board has no components and is harmless at $n=1$.
* In the remaining case at least ten cells give a row with at least four members. Deleting that row leaves every column occupied. In the two-row graph an induced cycle of length $2k$ forces $k-2\le1$ by counting forbidden opposite neighbors at any vertex. For $k=3$ the three missing pairs identify three columns, while a square uses four columns. A square covering all four permitted columns splits across a two-edge path through a vertex in a fifth column. For precision at lines 68–69, say “between the two vertices of the square in the row opposite to the chosen vertex.” Both new squares omit a member of $C$. Adding separate cones over connected bases yields the quotient of each component group by the normal closure of the base loops, with no new generator. Identifying a set of split tips is modeled by attaching a tree on those tips and collapsing it. The tree contraction is a homotopy equivalence, and the added edges only connect components or contribute circles. This handles disconnected bases.
* At $n=1$ each vertical edge is an apex over the opposite outer row, which is discrete. The two vertical edges cannot occur in one matching. For the full board each apex adds three circles. The torus retract leaves a nonzero product of positive-degree classes. This rules out a wedge of spheres, whose positive-degree products all vanish. In the disconnected cases, two components containing a one-simplex force a four-cycle on the original graph vertices by the cross-intersection argument. Every additional graph edge must be supported on the four vertices and has at most one disjoint partner. Hence all components in that case are points or intervals. This justifies using zero-spheres for extra components.

### Integral formulas, lines 98–210

* The telescoping shift of a path ending at $W$ is $n+j-a(W)$ in size grading. Converting to simplicial dimension subtracts one. A cell over $z$ permits exactly the rook placements in the complementary row set. Degree-zero cells can carry at most three rooks, degree-one cells at most two, and every old degree-two cell has full mask.
* For $J_a$ there is at most one usable row. In $E$ the two vertices of masks 5 and 6 can respectively accept rows 2 and 1. The relation identifies the vertices, and the first available exterior cell kills the remaining generator primitively. For $C_k$, quotienting by the acyclic old complex leaves the unsigned choice of orientations of the ordinary graph incidence differential. Explicitly, the boundary of a pair over one path vertex is a difference of singleton copies, and a singleton over a path edge is the difference of endpoint copies up to sign. Full-mask fillings have no copy. At $k=0$ only isolated singleton copies in row 4 remain.
* The image calculation of **patterns.tex** for short lengths only requires the integral chain maps. For $A_k$ with no pair, the quotient by the old state is a sum of shifted two-bit restrictions with zero degree-one homology before translation. Thus no old degree-one class dies. For pair types $5,6,3$, respectively, the relations eliminate all $w_i$ with $i\ge0$, all $w_{i-1}$ for $i\in I$, or all differences $w_i-w_{i-1}$ for $i\in I$. The surviving classes have primitive detectors $\beta_0^*$ when present, $\nu^*$, or $-\mu^*$. For mask 7 the three selected cells have a connected graph of disjointness because a disjoint pair has distinct exterior endpoints. The residue-one exceptional vertex can be replaced by $w_0=[\beta_1-a_1]$. For $B_k,G$ either outer row kills the old group, with the middle-row detectors as stated. The image table is therefore integral and applies even to the augmented size-graded complexes below length four.
* Modulo the old state, degree one is generated by singleton copies of old vertices. Quotient by boundaries of singleton copies of old one-cells first. The resulting group is the direct sum of the $H_0$ of the complementary levels, **before** imposing relations from rook pairs. Only the mask-5 exception in residue-zero $A_k$ contributes. Any disjoint partner kills this relative generator. With no partner the coordinate $fv_0$ is absent from every boundary, and $fv_0-a_0$ is a cycle. The remaining classes therefore have independent primitive coordinate detectors. As the old $H_0$ vanishes, the relative $H_1$ is exactly the quotient of $H_1$ by the old image. This proves low-degree freeness without any extension ambiguity.
* In the top matrix, a pair over a singleton-mask filling $x$ with $dx=v$ has boundary $gx-fx+fgv$ for exterior order $f,g$. This is the oriented triangle with the added-column rook last. In $B_k$, replacing $\alpha_i$ by $a_i$ is unimodular inside every allowed copy since all these cells have the same mask. The available fillings at $v_i$ are $a_i,\gamma_{i+1}$, and $\beta_i$ precisely for $i\in I$. The zero-boundary exceptional $\gamma_1$ cannot occur. For $A_k,D,G$ the extra column masks are $0,4,3$. All two-cell coordinates used in one block are distinct from those of the others. The cokernel of a triangle boundary map is an extension of the free image of the edge boundary by free $H_1$. Its freeness implies the second homology is free as a subgroup of the full top cokernel. The Euler sign is correct. At lines 169–170, explicitly describe $F^U$ as “$F$ with one additional column of mask $U$” and state $F^0=F$ after discarding empty columns.

### Homotopy and the short lengths, lines 214–301

* The two-degree lemma is correct. Successive absolute Hurewicz first implies $(m-1)$-connectivity. The map from the $m$-sphere wedge induces an isomorphism on $\pi_m$. Hence the mapping-cylinder pair is $m$-connected and both spaces are simply connected, including at $m=2$. Relative Hurewicz identifies the relative $\pi_{m+1}$ with relative homology, and the absolute classes lift because the map on $\pi_m$ is injective. The zero-rank cases permit a point as the empty wedge. Homological Whitehead now applies.
* At $n=3$ the four-edge matching $47,89,12,56$ and the link lists in **geometry.tex** line 231 onward give the stated simple connectivity. When adding joining edges one by one, at least three of those four edges remain in each link. Any vertex of the link is either a specified matching edge or disjoint from at least one of the three. Thus the link is connected, and van Kampen applies. Here only $A_2[2]$ can supply dimension four. A triple in $F$ kills its possible degree-two image as well as those from both $J$ states. Therefore only dimensions $2,3$ or $3,4$ occur.
* At $n=2$ the three indicated free edges are distinct and each has exactly one triangle. The retraction of $[w,u]$ through $v$ explains why the path in $U_2$ maps to $P_0$. The three singleton domains really are the displayed trees. One may retract their cones relative to the old complex because the base inclusions are cofibrations and homotopy equivalences. For a disjoint pair, the new piece is $\Delta^1*(U_r\cap U_s)$ with attaching subcomplex $\partial\Delta^1*(U_r\cap U_s)$. These are CW cofibrations, so attaching the contractible piece is a homotopy cofiber operation. The adjacent pairs have one attaching loop each, given by the two tree paths from $x$ to $y$. For the outer pair the second loop, comparing paths from $x$ to $v$, is
$$
 (xwv)(x\alpha yuv)^{-1}=P_0P_\alpha^{-1}.
$$
Together with $P_\beta P_\alpha^{-1}$ this kills both free generators. In the single adjacent-type case the first loop is a free basis element, so the cofiber leaves one circle. Every repetition contributes a two-sphere, and no triple occurs in that case. With both adjacent types, or with the outer type, the space is simply connected. Each triple attaches a contractible $\Delta^2*M_1$ along $S^1*S^0=S^2$. The remaining possible dimensions are two and three. The proof covers arbitrary multiplicity of exterior endpoints.

## Reproducible finite tests

In the directory containing this report, run the following commands with Python 3.9 or later and assertions enabled. They use only the standard library.

~~~sh
python3 -B check.py
python3 -B pi.py
python3 -B board.py
~~~

The captured successful runs are **checks.log**, **presentations.log**, and **board.log**. Enumeration uses multisets of nonempty column masks $1,\ldots,7$, including repeated columns and the empty board. It identifies column permutations only.

| Test | Range | Cases |
|---|---|---:|
| Literal matching complexes of the augmented grid, absolute ranks and old image | $n=1,2,3,4,5$ with up to $7,6,5,3,2$ columns, respectively | 6,096 |
| Explicit signed terminal matrices with all compatible exterior matchings | $J_3,J_6,J_7,D,E,G$, and $A_k,B_k,C_k$ for $0\le k\le8$, each with up to six columns | 56,628 |
| Fundamental group presentations from actual two-skeleta | Board alone up to seven columns, then $n=1,2,3,4$ with up to $7,6,5,3$ columns | 9,492 |
| Optional two-row counting formula against the integral rook matrices | Up to nine columns | 11,440 |

**check.py** generates literal graph matchings by disjoint endpoint masks and forms their signed deletion matrices. This part does not require the transition construction. A separate check uses the displayed state matrices and the exterior differential. Each matrix reduction uses integer column operations and Euclidean swaps. The old columns are processed first, and the greatest available row index gives preference to exterior rows. Final pivots are all units, checked separately at the end of the old columns and the entire reduction. A triangular unit minor proves primitivity for each differential. The new-row pivots give the relative ranks because projection to the quotient removes all old rows. With $C\subset D$, the image rank is computed as
$$
 \dim Z_i(C)-\operatorname{rank} d_{i+1}^D+
       \operatorname{rank} d_{i+1}^{D/C}.
$$
The state comparison includes the assertion $h_1h_3=0$. Columns of reflected states are covered by reflecting the board. The tests use integral arithmetic throughout.

**pi.py** contracts a spanning forest, forms oriented triangle relations, then freely and cyclically reduces the words and eliminates generators occurring exactly once in a defining relation. It computes the free product of the component groups when the complex is disconnected. All tested presentations reduce to the expected number of free generators and no relations, except the full $3\times4$ board with or without the first grid column. Those leave one commutator on two distinct generators among respectively two and eight generators.

**board.py** checks the optional formula independently against rook-chain matrices. It covers the sparse and dense cases and the exceptional torus. The finite tests do not establish the general theorem, the homotopy equivalences, or their naturality. Those conclusions depend on the arguments above.
