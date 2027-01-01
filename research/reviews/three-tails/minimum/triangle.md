# A fixed triangular tail on a three-row grid

This is a separate argument for the complete three-vertex tail. It uses the labelled transition proposition in **states.tex**, the chain extension in **exterior.tex**, the labelled realization lemma and diagram proposition in **geometry.tex**, and the space extension lemma in **continuations.tex**. The derivation of the triangle formulas below is independent of the proposed path proof.

## 1. Result

Let $G_n=P_3\square P_n$, $n\ge1$. Its three last-column rows have bit names $1,2,4$. Fix $H=K_3$ on three new vertices. For any of the $2^9$ boards $F$ of joining edges, put
$$
 X_F=\mathcal M(G_n\sqcup H+F),\qquad
 I_d(F;D)=\operatorname{im}\big(\widetilde H_d(X_\varnothing;D)
                  \longrightarrow\widetilde H_d(X_F;D)\big).
$$
Write $t$ for the number of three-rook placements in $F$ and $N_r$ for the number of two-rook placements leaving row $r$ unused. The possible $t$ are $0,1,2,3,4,6$. The respective numbers of boards are $265,150,69,18,9,1$.

* For every abelian coefficient group $D$, the actual graded image is a natural retract as $F$ varies by inclusion. The homological splitting below also commutes with homomorphisms of coefficient groups and relabellings of the three tail vertices.
* The whole old source injects on a given board, over any nonzero $D$, exactly when $n\le7$ or $t=0$. In each of these cases the injection splits. Beginning at length eight every board with a three-rook placement loses old classes.
* All integral torsion has order three and belongs to the old image. The exact groups, free ranks and degrees are given below. In particular the full board at $n=8$ has
  $$
  \widetilde H_8(X_F;\mathbb Z)=\mathbb Z^{438}\oplus(\mathbb Z/3)^2,\qquad
  \widetilde H_9(X_F;\mathbb Z)=\mathbb Z^{16},
  $$
  with all other reduced groups zero.
* At each individual board the space is a wedge of spheres and Moore spaces
  $$
  M(\mathbb Z/3,d)=S^d\cup_{3}e^{d+1}.
  $$
  This convention places the sole nonzero reduced homology of the Moore space in degree $d$. The number of $d$-spheres is the free rank in that degree and the number of these Moore spaces is the number of order-three factors in that degree. A labelled wedge of models before diagonalization, each supported in at most two consecutive degrees and indexed by a terminal copy, is compatible with all board inclusions for $n\ge2$. The choices diagonalizing individual attaching matrices need not be compatible.

### Exact multiplicities by terminal state

Use the transitions of the grid, including reflections and multiplicities. For a path of length $n$ with $j$ positive returns to $J_7$, ending at $W$, the size translation is
$$
 r=n+j-a(W),\qquad
 a(W)=\begin{cases}1&W=A_k,B_k,D,G,\\0&\text{otherwise}.\end{cases}
$$
For a reflection, permute row indices in the formulas. A normalized size degree $i$ contributes in simplicial degree $r+i-1$. Here $D$ in a list of states is the intermediate state of that name.

Each $J_3,J_6,J_7,E$ contributes precisely $\mathbb Z^2$ in normalized size degree one, entirely from the old source. For every other state the answer is
$$
 H_2=I\oplus\mathbb Z^{u},\qquad H_3=\mathbb Z^h,
$$
in normalized size degrees, with all other groups zero. The old image is $I$ in size two and zero elsewhere. Write $p=\lfloor(2k+1)/3\rfloor$, $l=\mathbf1_{k\equiv1\bmod3}$, $s=s_k=\lfloor(2k+2)/3\rfloor$, $b_k=s_k+1$. For the coloured path $C_k$ let $\chi_i$ be the bit colour of its $i$-th vertex, in the prescribed order.

| State | $I$ | $u$ | $h$ |
|---|---|---|---|
| $A_k$ | $\mathbb Z^{2b_k}$ | $(N_1+N_4-t)(p+1-l)+N_2(p+1)$ | $0$ |
| $D$ | $0$ | $N_1+N_2-t$ | $0$ |
| $G$ | $\mathbb Z^2$ | $N_4-t$ | $0$ |
| $C_k$ | $0$ | $\sum_{i=1}^k N_{\chi_i}$ | $0$ |
| $B_k$ | $L_s(t)$ | $\mathbf1_{k\equiv0\bmod3}(N_2-t)$ | $ts-2(s+1)+\operatorname{rank} L_s(t)$ |

The sum for $C_0$ is empty. The group in the last row is $L_0(t)=\mathbb Z^2$. For $s\ge1$ it is
$$
 L_s(t)=
 \begin{cases}
 \mathbb Z^{2s+2}&t=0,\\
 \mathbb Z^{s+2}&t=1,\\
 \mathbb Z^2&t=2,\\
 \mathbb Z&t=3,\ s=1,\\
 \mathbb Z/3&t=3,\ s\ge2,\ \text{or }t=4,6.
 \end{cases}
$$
For coefficients in an abelian group, tensor the size-two formula with the group. In size three one must also account for the torsion product with $I$, as described by the free chain model below.

### Torsion series

Let $s(x)=(x+x^2)/((1-x)(1-x^3))$, $c(x)=x s(x)$, and let
$$
 U(x)=\frac{2x^7 s(x)c(x)(1+2x s(x))}{1-x-x^3}
$$
be the paper's first-return series $R/Q$. The multiplicity of $\mathbb Z/3$ in simplicial degree $n+j$, for $j\ge0$, is zero for $t\le2$. For the other boards it is
$$
 \boxed{\ [x^n]\,U(x)^j
 \frac{2x^{7+\mathbf1_{t=3}}s(x)}{(1-x-x^3)(1-x)}\ } .
$$
There is no torsion in any other degree. The first length giving torsion in this diagonal is $8+10j+\mathbf1_{t=3}$, with multiplicity $2^{j+1}$ there.

Indeed a terminal $B_k$ contributes one copy exactly if $k\ge1$ for $t=4,6$, or $k\ge2$ for $t=3$. After the last return the successive weights to reach $J_3$ or $J_6$, then $G$ up to reflection, then $B_0$ are
$$
 2x^2s(x),\qquad x^3/(1-x-x^3),\qquad x.
$$
The stays in the $B$ family sum to $x/(1-x)$ or $x^2/(1-x)$. Prepend the $j$ first returns. Since $a(B_k)=1$, its size-two contribution is in simplicial degree $n+j$. This gives the formula and the leading term. It also shows that a $B_1$ occurs at every length from eight onward, by taking the exit from $A_{n-7}$.

## 2. Constructing a natural chain model

Work with augmented chains in size grading, one unshifted terminal state $W$ at a time. Let $C(F)$ denote its extension and let $C_{\le i}$ consist of products with at most $i$ joining edges. Tail edges are also exterior. Products are oriented in the order written, with exterior factors first. Thus
$$
 \partial(\sigma z)=(\partial\sigma)z+(-1)^{|\sigma|}\sigma\partial z .
$$
For a joining edge $f$ let $q_f$ be the unique tail edge disjoint from $f$. This depends only on its tail endpoint. Let $V$ be the kernel of the sum of coefficients on the three tail edges, a free rank-two group.

In the filtration by joining edges the successive homologies of the associated quotients have a particularly short description.

1. At zero joins one has $V\otimes H_*(W)$ raised by one, since the tail matching complex is three points.
2. For one join the unused tail is one edge. Its matching complex is a point. Its augmented chains are a contractible unit pair.
3. For a pair leaving row $i$, no tail edge remains. The quotient summand is $W(i)[2]$.
4. For a triple the quotient summand is $W(0)[3]$.

Here $W(i)$ is the level of masks contained in the bit $i$. At every singleton level, replace the $\alpha_i$ of $B_k$ at row 1 by the cumulative basis $a_i=\sum_{j=l}^i\alpha_j$. All present one-cells at singleton levels are then separate fillings of individual zero-mask vertices. Every singleton homology is freely generated in degree zero by its unfilled vertices. The following list records all vertices relevant to pairs and triples.

| State | Zero-mask vertices | Rows having singleton fillings at such a vertex | Additional singleton vertices |
|---|---|---|---|
| $A_k$ | $v_l,\ldots,v_p$ | none | $v_0$ at row 2 if $l=1$ |
| $B_k$ | $v_l,\ldots,v_p$ | all rows for $i\in I_k$, rows 1 and 4 for the remaining $v_0$ | none |
| $G$ | $x_0$ | 1 and 2 | none |
| $D$ | $x_0$ | 4 | none |
| $C_k,\ k\ge1$ | none | none | one per coloured vertex at its colour |
| $C_0,J_3,J_6,J_7,E$ | none | none | none |

Here $I_k=\{0,\ldots,p\}$ in residue two and $\{1,\ldots,p\}$ otherwise. At $v_i$ in $B_k$ the fillings in order are $a_i,\beta_i,\gamma_{i+1}$ when present. In residue one the exceptional $\gamma_1$ has mask 5 and is absent from all singleton levels. In $D$ the filling is $e_4$, and in $G$ the fillings are $e_1,e_2$. In particular the zero-mask vertices are exactly the degree-zero basis of $W(0)$, with no higher generators there.

For $J_a,E$ only the zero-join homology occurs. Representatives of its basis give a natural quasi-isomorphism from that group in size one. For all other states $H_0(W)=0$, so choose a fixed whole-state filling $t_v$ with $\partial t_v=v$ for every relevant vertex. Choose representatives of a basis of $H_1(W)$. The old group is
$$
 O=V\otimes H_1(W)
$$
in degree two. Represent $O$ on chains by the products of tail differences with the chosen cycles, writing $\iota$ for this inclusion of representatives.

### Pair cycles and the triple differential

A pair $f,h$ in increasing row order carries a vertex $v$ whenever its mask is contained in the unused row $i$. For any whole-state filling $t$ of $v$ use
$$
 Z(f,h;t)=fhv+q_f f v-q_h h v+(q_h-q_f)t .
$$
This is a cycle. Its first three terms have boundary $(q_h-q_f)v$, and its last term has the opposite boundary. Its leading term in the pair quotient is $fhv$.

If $v$ has an allowed singleton filling $t_i$ in the remaining row, then
$$
 B(f,h;t_i)=fh t_i+q_f f t_i-q_h h t_i,\qquad
 \partial B(f,h;t_i)=Z(f,h;t_i).
$$
Consequently $Z(f,h;t_v)$ is then homologous to the old cycle
$$
 O_{fh,v}=(q_h-q_f)(t_v-t_i).
$$
These products only require $q_f$ to avoid $f$, and $q_h$ to avoid $h$.

For a triple $T=(f,g,h)$ in row order, let its faces $gh,fh,fg$ have signs $+,-,+$, denoted by $\varepsilon_P$. For each zero-mask vertex,
$$
 Z(g,h;t_v)-Z(f,h;t_v)+Z(f,g;t_v)=\partial(fghv).
$$
All terms beyond the leading pair terms cancel as chains.

Define a free chain complex $N(F)$ in degrees two and three. Its degree-two group is $O$ together with one symbol $p_{P,v}$ for each unfilled vertex of an allowed pair. Its degree-three group has one symbol $y_{T,v}$ for each present triple and each zero-mask vertex. Use the differential
$$
 d y_{T,v}=
   \sum_{\rm unfilled}\varepsilon_P p_{P,v}
   +\sum_{\rm filled}\varepsilon_P [O_{P,v}] .
$$
The old summand is present on the empty board. Each other symbol first occurs at its own pair or triple. All maps between boards are inclusions of these generators.

There is an explicit chain map $N(F)\to C(F)$. Send $O$ by $\iota$, send $p_{fh,v}$ to $Z(f,h;t_v)$, and send $y_{T,v}$ to
$$
 fghv-\sum_{\rm filled}\varepsilon_P B(P;t_i)-L_{T,v}.
$$
Choose $L_{T,v}$ in the old complex so that
$$
 \partial L_{T,v}=
 \sum_{\rm filled}\varepsilon_P\big(O_{P,v}-\iota[O_{P,v}]\big).
$$
It exists by the definition of homology. These choices can be made linearly in tail differences, by choosing a whole-state filling of each old difference between a cycle and its chosen homology representative and multiplying by the negative of the tail difference. This construction therefore respects permutations of the tail. All choices occur at the smallest board of the corresponding generator.

Filter $N$ by these same numbers of joining edges. The map induces a homology isomorphism on each associated quotient by the four computations above. The filtration is finite, so this is a natural quasi-isomorphism on every board. The quotient computations use only split free homology and contractible pairs, hence apply after tensoring with any abelian group. This also proves that the displayed differential accounts for every relation, even when several triples are present.

### Splitting off the old image

Each pair has a unique possible completion to a triple in the full $3$-by-$3$ board. For a triple and vertex with at least one unfilled pair, eliminate the old term in the displayed differential by adding its signed value to one unfilled generator. This integral change of basis is allowable already at the pair board, since the added term is old. Select the first unfilled face in row order. A generator can be changed for just one triple, so all changes are compatible. The only columns still using $O$ are the triples with all three faces filled.

The complex is now the direct sum of two natural complexes.

* One has $O$ and the columns with all three faces filled. Its size-two homology is the actual old image.
* The other has unfilled pairs and the remaining columns. Each such column has a unit coefficient on a private pair generator. At any board its size-three homology vanishes and its size-two homology is free.

The latter rank is obtained by counting all unfilled pair generators and subtracting one per present triple at each relevant zero-mask vertex having an unfilled face. This gives exactly the table for $u$. Projection to the first complex in degree-two homology, and zero in degree three, gives the required natural retraction. For $J_a,E$ use the entire degree-one group. Direct sums and the natural labelled equivalence transport these maps to the original arrows. The construction makes no choice of a lift in a torsion quotient. The unique-completion property is essential for the simultaneous changes at pair boards.

## 3. All old relations and their integer quotient

Only $B_k$ has all three faces filled at a vertex, precisely at $v_i$ for $i\in I_k$. For such a vertex put $t_1=a_i,\ t_2=\beta_i,\ t_4=\gamma_{i+1}$. The all-filled column is
$$
 \begin{aligned}
 D_{T,i}
 &= (q_h-q_f)[t_2-t_1]+(q_f-q_g)[t_4-t_1]\\
 &= (q_h-q_f)w_{i-1}+(q_f-q_g)w_i .
 \end{aligned}
$$
Indeed all terms with $t_v$ telescope. The identity for the first difference uses
$\partial r_i=\alpha_i-\beta_i+\gamma_i$ for $i\ge1$, and the definition of $w_{-1}$ for $i=0$ in residue two. In residue one $a_0=0$ and $w_0=[\gamma_1]$, including for $B_1$. Thus the exceptional mask-5 cell contributes to the homology basis and supplies no extra pair filling.

The indices form a single consecutive chain of $s+1$ old basis elements. Relabel these as $w_0,\ldots,w_s$ for this computation, so $i=1,\ldots,s$ in the displayed formula. In residue two this increases every original index by one. The old presentation has $2(s+1)$ generators and $ts$ relations. Its kernel of relations is free of rank $ts-2(s+1)+\operatorname{rank}L_s(t)$. This proves the top-rank formula once the quotient is known.

Assume $s\ge1$ and $t>0$. Choose one present triple and name the three tail edges $A=q_h,B=q_f,C=q_g$ for it. All other triples act by permuting $(A,B,C)$. Use the integral basis $X=A-B,\ Y=B-C$ of $V$. Write $X_j=Xw_j,\ Y_j=Yw_j$. The chosen identity triple gives $X_{j-1}+Y_j=0$ for $1\le j\le s$. Eliminate these $Y_j$ and set $X_{-1}=-Y_0$, leaving $X_{-1},X_0,\ldots,X_s$. In this basis the other possible triples impose the following equations for every $1\le j\le s$.

| Permutation | Equation |
|---|---|
| Either nonidentity even permutation | $X_j+X_{j-2}=X_{j-1}$ |
| Exchange $A,B$ | $X_j=2X_{j-1}$ |
| Exchange $B,C$ | $X_{j-2}=2X_{j-1}$ |
| Exchange $A,C$ | $X_j=X_{j-2}$ |

For example a cyclic permutation sends $X$ to $Y$ and $Y$ to $-X-Y$, giving the first row. Both nonidentity even relations are equivalent after eliminating the identity column. All equations are integral.

* At $t=1$ no further equation occurs. At $t=2$ any one row of the table permits successive eliminations leaving two free generators. Use the reverse order for the exchange $B,C$.
* Three permutations of one parity cover the whole board, forcing all six triples. Thus $t=5$ is impossible, $t=4$ has two of each parity, and at $t=3$ we can choose the identity to be the unique member in the minority parity. The other two are transpositions.
* Any two transposition rows yield $X_j=X_{j-2}=2X_{j-1}$. For $s=1$ this leaves precisely $X_0$ free. For $s\ge2$, the next step gives $X_0=2X_1=4X_0$, hence $3X_0=0$. The remaining equations leave a cyclic quotient generated by $X_0$.
* At $t=4,6$ there is also a nonidentity even equation. Already at $j=1$ this imposes $4X_0=X_0$. In every case where $3X_0=0$ was obtained, the assignment $X_j\mapsto(-1)^j\bmod3$ for $-1\le j\le s$ satisfies all the equations. The quotient is exactly $\mathbb Z/3$.

This proves the complete table. For $s=0$ there are no columns, and for $t=0$ no triples, giving the remaining cases directly. When $t>0$ and $s>0$, even one relation has a unit coordinate in a free basis. It kills a nonzero old element with any nonzero coefficient group. This proves the asserted threshold for injection.

At a board with torsion, size-three homology over a group $D'$ acquires a copy of $D'[3]=\{z\in D':3z=0\}$ in addition to $(D')^h$, up to isomorphism. Size-two old homology in that summand is $D'/3D'$. These assertions follow by diagonalizing the free presentation at that board.

## 4. Realization and the small lengths

For $n\ge4$ use the labelled wedge model of the grid and the space extension lemma. Each extended terminal summand $Y_F$ has a CW structure with cells indexed by an old nonbasepoint cell and a permitted exterior matching. The dimension is the old dimension plus the number of exterior edges. Orient the exterior simplex first, with the cone vertex last. The opposite face is collapsed, so its cellular differential is precisely the exterior-first differential used above. The translation to simplicial dimensions is $i\mapsto r+i-1$. Each $Y_F$ is simply connected since every nonbasepoint cell has dimension at least two.

Give cells the minimal board consisting of their joining edges, using the Boolean poset of boards. The natural chain map from the model above is label-nonincreasing. Its source on each terminal summand has just one or two adjacent degrees, say $m,m+1$ with $m\ge2$. The labelled realization lemma applies with bottom dimension $m$ and no cells in degree $m+2$, so its additional vanishing hypothesis is vacuous. The resulting labelled model is a wedge of $m$-spheres with cells attached by the indicated columns. After the triangular change of generators its two subcomplexes can be realized as a wedge, because the attaching vectors use disjoint blocks. This gives a natural model up to the labelled equivalences. It does not identify the whole first subcomplex with the homology image, since this subcomplex can also carry free top homology.

At an individual board the model is the homotopy cofibre of a map between finite wedges of $m$-spheres. Integral row and column operations on the degree matrix are realized by self-equivalences of the sphere wedges, since $m\ge2$ and Hurewicz identifies maps out of each $m$-sphere by their degrees. Smith reduction gives contractible pairs for the unit pivots, Moore spaces for pivots 3, and spheres for the unused rows and columns. This proves the asserted homotopy type without requiring a natural choice of Smith bases.

For $n=2,3$ the terminal lists are $A_1[1]$ and $A_2[2]\oplus (J_3\oplus J_6)[3]$. The displayed chain model has homology only in simplicial degree $n$, freely generated. We check simple connectivity directly. The old matching complex of the grid is connected in these lengths. For two columns this follows from the connected disjointness graph of the seven grid edges. For three columns the connected old two-column complex meets the link of each extra edge, since each new edge avoids at least one left-column vertical. The join of a connected complex with the three tail points is simply connected, being three cones on a common connected base.

Now filter the actual complex by the number of joining edges. A specified $j$-matching of joining edges adds a simplex joined with the matching complex of the remaining grid and remaining tail, attached along the boundary of that simplex joined with the same base. The new piece is contractible. At $j=1$ the base is contractible because the remaining tail has one edge and there are no other joins in this piece. At $j=2$ the attaching space is a suspension of a nonempty complex, since the left column still has a vertical edge. At $j=3$ it is a join with a circle. In each case the attaching space is connected. Distinct pieces in a layer intersect inside earlier layers. Van Kampen therefore preserves simple connectivity. Hurewicz and homological Whitehead give the wedge of $n$-spheres.

For compatibility of the pre-diagonalized model in these two lengths, use the natural chain equivalence from the terminal sum to the actual augmented chains, then project to chains relative to a fixed grid vertex. The discarded unit pair consists of that vertex and the empty matching, both with smallest board empty. All sublevels are simply connected as just shown. The labelled realization lemma now applies directly to the combined two-degree model with $m=n$.

For $n=1$ there are six graph vertices. Every two-edge matching has at most one possible completion to a three-edge matching. Every triangular face of the matching complex thus has a free edge, and all such triangles collapse successively leaving a graph. The list contains just $A_0$, giving zero reduced $H_0$ and free first homology of rank $2+N_1+N_2+N_4-t$. The graph is connected and is homotopy equivalent to the stated wedge of circles.

## 5. Checks

Run the accompanying **verify.py** using Python 3.9 or later, with assertions enabled. It uses only the standard library. The integer boundary computations, direct grid computations, tests of the chain identities, board counts, and generating-series checks are summarized in **report.md**. They are finite independent tests of the formulas. The arguments above cover all indices and lengths.
