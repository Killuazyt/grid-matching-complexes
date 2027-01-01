# Geometric fixed spaces of the three-row grid

This review assumes the open-grid theorem, the integral labelled chain transitions and their simultaneous topological realization on the eight boundary levels for lengths at least four. Under those hypotheses all three proposed ranges hold. In even width the half-turn needs a separate argument because one orbit uses two boundary rows at once.

## Statement and exact multiplicities

Write $M_n=\mathcal M(P_3\square P_n)$, with column reversal $C$ and half-turn $H$. The spaces below are fixed points of the geometric realization. In the following three cases take $m\ge1$. The fixed space is a wedge of spheres of dimensions $m+j-1$. An empty range means a contractible space.

| Space | Range of $j$ |
|---|---|
| $\lvert M_{2m}\rvert^C$ | $1\le j\le 1+\lfloor(m-2)/10\rfloor$ |
| $\lvert M_{2m}\rvert^H$ | $0\le j\le \lfloor(m+2)/10\rfloor$ |
| $\lvert M_{2m+1}\rvert^H$ | $0\le j\le \lfloor(m+4)/10\rfloor$ |

For odd width, $\lvert M_{2m+1}\rvert^C\simeq \Sigma M_m$ for $m\ge1$. The multiplicity of $S^{m+j}$ is $[x^m](P/Q)(R/Q)^j$ for $0\le j\le\lfloor m/10\rfloor$, in the notation of the open-grid theorem. At width one the column reversal fixes $S^0$ and the half-turn fixes the empty space.

For the three rows of the table set

$$
\begin{aligned}
 L&=(1-x)(1-x^3), & D&=1-x-x^3, & d&=(1-x)^{-1},\\
 s&=(x+x^2)/L, & p&=(x+x^3)/L, & b&=d+s,\\
 u&=x^2s/D, & h&=d+xs, & B&=R/Q
 =2x^{8}s^2(1+2xs)/D .
\end{aligned}
$$

The open-grid polynomials are

$$
\begin{aligned}
 P &=L(1+x^2)(1-2x+x^2+3x^4-3x^5+x^6+x^7+2x^8),\\
 Q &=L^3D,\\
 R &=2x^{10}(1+x+x^2+4x^3+5x^4+3x^5+x^6).
\end{aligned}
$$

For each row define $A,Z$ by

$$
\begin{aligned}
 A_{C,\mathrm{even}} &= 1,\\
 Z_{C,\mathrm{even}} &= xp+2u\big[x+x^2+x^3\{1+x(p+2d)+xd(1+2xs)\}\big],\\[2pt]
 A_{H,\mathrm{even}} &= 1+x(p+2d)+2u,\\
 Z_{H,\mathrm{even}} &= 2ux^4(p+s+2xs^2),\\[2pt]
 A_{H,\mathrm{odd}} &=1+xb,\\
 Z_{H,\mathrm{odd}} &=2ux^3\big[1+xb+xh(1+2xs)\big].
\end{aligned}
$$

Then the multiplicity of $S^{m+j-1}$ is

$$
 [x^mt^j]\frac{A+tZ}{1-tB}
 =
 \begin{cases}
 {[x^m]A} & j=0,\\
 {[x^m](AB+Z)B^{j-1}}& j\ge1.
 \end{cases}
$$

The term at $m=0$ is formal and is excluded from the table. Every series used as a factor in the coefficient formulas has nonnegative coefficients. Multiplying the numerator and denominator by $Q$ gives a polynomial numerator and the open-grid denominator $Q-tR$.

## Why these are geometric fixed spaces

For a simplicial action on a finite complex, an invariant point has equal barycentric coordinates on each orbit of vertices. The orbits of vertices that are themselves faces form the vertex set of a new complex. Several orbits form a face precisely when their union is a face. Sending each selected orbit to its barycenter and extending affinely gives a homeomorphism from this new realization to the geometric fixed set. The inverse adds the barycentric coordinates within each orbit. This also handles an empty vertex set.

For a matching complex the test on an orbit is internal disjointness of its grid edges. Two allowed orbits are compatible exactly when their endpoint sets are disjoint. Away from the middle, a paired orbit is specified by its left-hand edge. The compatibility condition on these orbits is exactly the condition in $M_m$. For the remaining orbits use row bits $1,2,4$ from top to bottom.

* In even width, column reversal fixes the three individual edges across the middle. They give three mutually compatible extra vertices of masks $1,2,4$.
* In even width, the half-turn fixes the middle-row crossing edge and exchanges the two outer crossing edges. They give two mutually compatible extra vertices of masks $2,5$. The second behaves as a new edge between the outer vertices of the last left-hand column.
* In odd width, column reversal fixes the two central vertical edges. Each horizontal orbit reaching the central column has a repeated endpoint and is excluded. The two verticals contribute a disjoint join factor $S^0$.
* In odd width, the half-turn exchanges the two central vertical edges, which meet. The middle horizontal orbit also meets itself. The two remaining crossing orbits each use both outer vertices of the central column and are incompatible with one another. They give two extra vertices of masks $1,4$ sharing a common new endpoint in the folded model.

## Quotients and cones

Write $W(S)$ for the subcomplex whose labels are contained in $S$, and $W=W(7)$. For an even-width action collapse the union of the closed stars of the added vertices. It is contractible. Indeed the added vertices span a simplex, compatibility is pairwise, and every nonempty intersection of these stars is the closed star of the corresponding face. All simplices using an added vertex are in that union. Its intersection with the old complex is

$$
 P_C=W(3)\cup W(5)\cup W(6),\qquad
 P_H=W(2)\cup W(5)
$$

respectively. For nonempty $P$ the resulting quotient is $W/P$. The special case $m=1$ for $H$ has empty intersection and is treated directly below. In relative cellular chains the surviving masks are $7$ for $C$ and $3,6,7$ for $H$.

In odd width for $H$, attach separate cones on levels $3$ and $6$. When a common basepoint is available, collapsing the two intervals from that point to the cone tips gives the reduced mapping cone of

$$
 W(3)\vee W(6)\longrightarrow W,
$$

whose map is the sum of the two inclusions on reduced homology. The two cone tips must remain distinct before this interval collapse. Identifying them without the intervals can change the answer.

For $m\ge4$ these operations transport through the simultaneous level equivalences of the paper. Intersections of levels are levels, and inclusions of the indicated subcomplexes are cofibrations. Gluing first gives equivalences on unions and then on the quotients or cones. Both constructions commute with based wedges. Every resulting terminal space has no positive-dimensional cells below dimension two, and has one basepoint as its only zero-cell. Thus it is simply connected.

In the size grading the same computations work on augmented chains at all positive half-lengths. A labelled chain homotopy preserves every level and their unions, hence descends to the relative complexes. For the empty intersection at $m=1$ in even width for $H$, the quotient by the chains of the empty face leaves the two old points as independent generators, in agreement with the additional contractible component. The cone differential uses the two inclusions on the augmented chains. This justifies the integral rank calculations even before the topological model is available. The low-dimensional homotopy checks are given separately below.

## Terminal calculation over the integers

Use the potential $a=1$ on $A_k,B_k,D,G$, and $a=0$ on the other states. If the unshifted terminal after applying the indicated operation has homology of rank $r_i$ in degree $i$, record the weight $\sum_i r_i t^{i-a}$. Put

$$
 p_k=\lfloor(2k+1)/3\rfloor,\quad
 s_k=\lfloor(2k+2)/3\rfloor,\quad
 b_k=1+s_k,\quad h_k=1+\lfloor2k/3\rfloor .
$$

Their ordinary series are $p,s,b,h$ above. The reflected states have the same entries.

| State | Even $C$ | Even $H$ | Odd $H$ |
|---|---:|---:|---:|
| $J_7$ | 1 | 1 | 1 |
| $J_3,J_6$ | 0 | 1 | 0 |
| $A_k$ | $p_kt$ | $p_k+2$ | $b_k$ |
| $D$ | $t$ | 0 | 0 |
| $E$ | $t$ | 0 | 0 |
| $G$ | $t$ | 0 | $t$ |
| $B_k$ | $(p_k+2)t$ | $p_kt$ | $b_kt$ |
| $C_k$ | $t$ | $s_kt$ | $h_kt$ |

For even $C$ only full-mask generators remain. Their differentials are zero in the quotient. Counting them gives the first column.

For even $H$, in $A_k$ the surviving generators in degree one are $\alpha_i,\gamma_i,\mu,\nu$. Each degree-two relation becomes $\alpha_i+\gamma_i$, eliminating a distinct generator with coefficient one. There are $p_k+2$ free classes. In $B_k$ the only degree-one survivors are $L_6,R_3$. The two end relations cancel these by unit pivots and leave $p_k$ free degree-two classes. In each of $D,E,G$ one unit pair survives. The same holds for $C_0$. For $C_k$ with $k\ge1$, all path vertices disappear and the surviving one-cells are the full-mask filling and those path edges incident with colour $2$. The number of such edges is $s_k-1$. Indeed for $k=3r,3r+1,3r+2$ the counts are respectively $2r-1,2r,2r+1$, by the starting and ending colours of the word.

For odd $H$, both levels of $A_k$ are acyclic, so its ordinary homology survives. In $B_k$ and $G$ both inclusions are integral homology isomorphisms. Their sum is split surjective with kernel isomorphic to one copy of the old homology. The cone places that kernel one degree higher. In $E$ just one level supplies the full class, and in $D$ both levels and the whole state are acyclic. For $C_0$ only level $3$ contributes one generator. For $C_k$, $k\ge1$, the two proper levels are forests and the full state is acyclic. The two forests have a combined $k+\lfloor(k+1)/3\rfloor$ vertices, since each colour $2$ is counted twice. They have a combined $s_k-1$ edges. Subtraction gives $h_k$ components, each yielding a free class one degree higher. The entries for the single-generator states follow directly.

Thus each individual terminal has free reduced integral homology concentrated in at most one degree. For $m\ge4$, simple connectivity and successive Hurewicz isomorphisms represent a basis by spheres in that degree. Homological Whitehead gives the wedge equivalence. An acyclic terminal is contractible by the same theorem. This argument applies before taking the wedge over all paths. A conclusion from the total Betti numbers alone would leave the attaching maps unaccounted for.

## Summing the paths

For a transition from $X$ to $Y[r]$, the quantity $r-1+a(Y)-a(X)$ is one on entering $J_7$ and zero elsewhere. A path of length $m$ with $q$ returns therefore shifts a terminal class of degree $i$ to dimension $m+q-1+i-a$. The series for a first return is

$$
 (2x^2s)\frac{x^3}{D}\,x(1+2xs)\,(x^2ts)=tB .
$$

Here the polynomial $D=1-x-x^3$ is distinct from the terminal state named $D$. The factor $D^{-1}$ counts the one-step and three-step loops among the two orientations of the intermediate states.

For a terminal weight $w_W$, let $W_A,W_B,W_C$ denote the $x$-series of the weights along the three families in increasing index order. By stopping before the first return, the series is

$$
 N=w_{J_7}+xW_A+
 2u\big[w_{J_3}+xw_D+x^2w_E+
 x^3\{w_G+xW_B+x(1+2xs)W_C\}\big].
$$

Indeed the first arrival at an orientation of $J_3$ has combined weight $2x^2s$. From $G$ one can enter $C_0$ directly or via the $B$ family. After adjoining any number of first returns as a prefix the full series is $N/(1-tB)$. Substitution gives exactly $N=A+tZ$ in each case.

All coefficients of $B$ from degree ten onward are positive, with initial term $2x^{10}$. In the order even $C$, even $H$, odd $H$, the series $Z$ have initial terms $x^2,4x^8,2x^6$ respectively, followed by positive coefficients in every higher degree. For $C$ this follows already from $xp$, and for $H$ from $u$ and the displayed positive factors. The two half-turn series $A$ are positive in every degree, whereas even $C$ has $A=1$. The ranges follow with no gaps. For $q\ge0$, at the first appearance of excess $q+1$, the top multiplicities are $2^q,4\cdot2^q,2\cdot2^q$ at $m=2+10q,8+10q,6+10q$, respectively.

## Direct homotopy checks at short lengths

| Half-length $m$ | Even $C$ | Even $H$ | Odd $H$ |
|---|---|---|---|
| 1 | point up to homotopy | $\bigvee^2 S^0$ | $S^0$ |
| 2 | $S^2$ | $\bigvee^3 S^1$ | $\bigvee^2 S^1$ |
| 3 | $S^3$ | $\bigvee^5 S^2$ | $\bigvee^3 S^2$ |

At $m=1$ the two old vertical edges give two points. For even $C$ both belong to the contractible union of stars, which covers the space. For even $H$ neither is compatible with either added vertex. The fixed complex consists of a closed interval and two isolated points. For odd $H$ the two disjoint intervals give $S^0$ up to homotopy.

At $m=2$ name the left vertices $a,b,c$ and the right vertices $A,B,C$ in row order. Write

$$
 x=ab,\quad y=bc,\quad u=aA,\quad v=bB,\quad w=cC,
 \qquad \alpha=AB,\quad\beta=BC.
$$

The three triangles are $xw\alpha,yu\beta,uvw$. For even $C$ collapse the first two across the full-mask edges $w\alpha,u\beta$, respectively. These are all the full-mask edges. In the quotient the last triangle has its entire boundary collapsed, giving $S^2$. For even $H$ collapse the triangles instead across $x\alpha,y\beta,uv$, respectively. Each is a free edge with surviving mask, so these are collapses relative to $P_H$. The remaining quotient is a connected graph of first Betti number three. For odd $H$ the levels $3,6$ are the trees $x\alpha yuv$ and $y\beta xwv$. Coning each preserves the homotopy type of $M_2$.

At $m=3$ each relevant level contains the connected $M_2$, and each edge using the third column is disjoint from some edge of the first two. Hence all the levels and their required unions are path connected. Since $M_3$ is simply connected, both quotient constructions and the two cone attachments yield simply connected spaces by van Kampen. The integral chain calculation gives the single homology degrees and ranks in the table. Hurewicz and homological Whitehead finish these cases.

## Independent finite checks

The companion program `check.py` uses the Python standard library. It constructs edge orbits directly in the original grid. It computes integral ranks by Euclidean column operations and verifies that every surviving leading coefficient is a unit. Such columns have a unimodular minor of full image rank. Consequently each boundary image is primitive and the corresponding homology is free. The larger runs use relative chains for the union of the closed stars of a greedily chosen simplex of orbit vertices. A separate deletion and contraction calculation evaluates the orbit face enumerator at $-1$.

The full augmented boundary matrices were checked for both actions through $n=15$. The supplementary relative computation was checked for both through $n=23$ and for column reversal at $n=24$. Signed enumeration was checked for both through $n=161$. All agree with the formulas. In particular

$$
 \lvert M_{13}\rvert^H\simeq\bigvee^5 S^5\vee\bigvee^2 S^6,\quad
 \lvert M_{16}\rvert^H\simeq\bigvee^{57} S^7\vee\bigvee^4 S^8,\quad
 \lvert M_{24}\rvert^C\simeq\bigvee^{1057} S^{12}\vee\bigvee^2 S^{13}.
$$

The finite computations check the ranks. The sphere decompositions use the topological arguments above.

Reproduce the checks from the directory containing the program.

```sh
python3 -B check.py --max-m 7 --relative-m 11 --euler-m 80
python3 -B - <<'PY'
from check import homology, orbit_masks, predictions
answer, cells = homology(orbit_masks(24, "C"), relative=True)
assert answer == predictions(12)["C", 0, 12] == {12: 1057, 13: 2}
print(cells, answer)
PY
```
