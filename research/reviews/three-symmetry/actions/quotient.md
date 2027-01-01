# Independent audit of the quotient homology formulas

## Verdict and hypotheses

The proposed formulas follow by ordinary exact sequences in the stated grading. The only fixed complex needed is the span of the fixed simplices after removing inversions. The larger invariant chain module includes sums of the two simplices in a free orbit and would give the wrong calculation.

Here is a proof independent of a classification by equivariant homotopy type. It applies to a finite simplicial involution with the following properties, in addition to the grid example.

* The original integral reduced homology is free. Its rank in size $q$ is $d_q$, the trace is $\tau_q$, and the defect is $\delta_q$.
* The original reduced homology is supported in sizes at least $n$, and the reduced fixed-space homology is supported in sizes less than $n$.
* The total fixed-space rank equals $\sum_q\delta_q$.

Use $f_q$ for the fixed-space ranks and put
$$
 w_q=(d_q-\delta_q)/2,\qquad
 a_q=(\delta_q+\tau_q)/2,\qquad b_q=(\delta_q-\tau_q)/2.
$$
All indices are sizes, one greater than the reduced homology dimensions. Terms outside the support are zero. For the three actions on the grid take $n\ge2$. The restriction on $n$ avoids the identity column action on the first grid, where the supports overlap.

## 1. The quotient chain model and transfer

Pass to the barycentric subdivision. Each simplex is a strict flag, so its stabilizer fixes all its vertices. Orbit cells give the quotient a cellular structure, with one generator for each orbit and with boundary obtained by projecting the oriented simplicial boundary. This remains true if several orbit cells have the same sets of vertices. The empty flag is included once. Thus the augmented quotient chain complex is the coinvariant complex.

Over $\mathbb Z$ let $p$ denote projection and use $T([x])=x+gx$ for transfer. This is well defined, including on fixed simplices and the empty flag. The equalities $pT=2$ and $Tp=1+g$ give rational rank
$$
 \nu_q=(d_q+\tau_q)/2=w_q+a_q.
$$
Every torsion class maps by $T$ into the torsion-free original homology and hence to zero. It is therefore killed by two. This excludes all odd torsion and also higher powers of two.

## 2. The nonnegative resolution

For this section use $\mathbb F_2$. Let $K$ be the subdivided augmented chains and $L$ the augmented chains of the fixed subcomplex, including the empty face. Write $N=1+g$. Define
$$
 B(K)_q=\bigoplus_{p\ge0} K_{q-p}e_p,\qquad
 D(xe_p)=(dx)e_p+[p>0](Nx)e_{p-1}.
$$
In each degree this is a finite sum and $D^2=0$. The fixed subcomplex has zero $N$, so $B_+(L)=\bigoplus_{p>0}Le_p$ is a subcomplex of $B(K)$.

Project $B(K)/B_+(L)$ onto $K_G$ using the zeroth column. Filter by the ordinary chain degree $q-p$, which lies in a fixed finite interval. On a graded piece of ordinary degree $i$ one has $K_i$ in column zero and $K_i/L_i$ in every positive column. The latter is a free binary group module, and $N$ from the first column lands in the norm subspace of $K_i$. Thus all positive-column homology vanishes and the zeroth homology is the coinvariant space of $K_i$. This proves the projection is a quasi-isomorphism, either by successive short exact sequences of the filtration or by the spectral sequence of this finite filtration.

Similarly $B(K)/B(L)=B(K/L)$ is quasi-isomorphic to $(K/L)_G$ and has bounded homology. Consequently
$$
 H_q B(L)\longrightarrow H_q B(K)
$$
is an isomorphism in all sufficiently large degrees. The dimensions there are the total binary Betti number of the fixed space. This comparison uses no equivariant formality assumption.

## 3. Stabilization and the rank of the fixed-space map

Delete column zero and lower every other column index by one. This gives a chain map $t:B(K)\to B(K)[1]$ with kernel $K$ and with all columns of the target hit. The relevant exact sequence is
$$
 H_qB(K)\xrightarrow{\partial_q}H_qK\xrightarrow{i_q}H_qB(K)
 \xrightarrow{t_q}H_{q-1}B(K)\xrightarrow{\partial_{q-1}}H_{q-1}K .
$$
The first map is the connecting map, using $H_{q+1}(B(K)[1])=H_qB(K)$. Lifting a zeroth-column cycle to the first column gives $\partial_q i_q=N$ on $H_qK$. Integral freeness and natural reduction identify the rank of this norm with $w_q$.

Set $c_q=\operatorname{rank}\partial_q$ and $\beta_q=\dim H_qB(K)$. Exactness gives
$$
 c_q\ge w_q,\qquad
 \beta_q-\beta_{q-1}=d_q-c_q-c_{q-1}.
$$
Summing from below the support to a sufficiently large $q$ gives
$$
 \sum_i\dim H_i(L;\mathbb F_2)=
 \sum_i d_i-2\sum_i c_i
 \le \sum_i \delta_i.
$$
If $f_i$ was defined as an integral rank, the universal coefficient theorem gives the reverse inequality under the total-rank hypothesis. If $f_i$ was already the binary dimension, equality is immediate. In either convention $f_i=\dim H_i(L;\mathbb F_2)$ and $c_i=w_i$ for every $i$. In particular,
$$
 \beta_q=w_q+\sum_{i\le q}\delta_i,\qquad
 \dim\ker\partial_q=\sum_{i\le q}\delta_i.
$$

The stabilization of images requires a small argument beyond stabilization of their dimensions. Since $\partial_q i_q=N$ has the same rank as $\partial_q$, the images of the two maps coincide. For $z\in H_q B(K)$ choose $x$ with $\partial_q z=Nx$. Then $z-i_qx$ belongs to $\ker\partial_q$ and has the same image under $t_q$. It follows that $t_q$ maps $\ker\partial_q$ onto $\ker\partial_{q-1}$. By induction every positive power of the deletion map ending in degree $q$ has image $\ker\partial_q$.

Write $j_q:H_q B_+(L)\to H_q B(K)$. For $q<n$ the target is zero by the dimension formula. For $q\ge n$ one has $H_q(L)=0$, so $H_qB_+(L)=H_qB(L)$. The deletion map on the latter is surjective from each higher degree. Choose a sufficiently high source where inclusion of the fixed complex is an isomorphism and commute the inclusion past the deletions. This proves
$$
 \operatorname{rank}j_q=\sum_{i\le q}\delta_i
$$
in every degree. The separation of the two supports is used exactly here.

## 4. The integral answer

Use the exact sequence with subcomplex $B_+(L)$ and quotient quasi-isomorphic to $K_G$. In size $q$, the binary dimension is
$$
 h_q=\beta_q-\operatorname{rank}j_q+\sum_{i\le q-2}f_i-\operatorname{rank}j_{q-1}
     =w_q+\sum_{i\le q-2}f_i-\sum_{i<q}\delta_i .
$$
The two-step shift in the fixed contribution comes from the positive columns and the connecting map to the preceding total degree.

Let $T_q$ be the number of cyclic torsion factors, all of order two by transfer. The universal coefficient theorem gives $h_q=w_q+a_q+T_q+T_{q-1}$. Solving this recurrence from below the support gives
$$
 T_q=\sum_{\ell\ge0}\bigl(f_{q-2-2\ell}-a_{q-2\ell}-b_{q-1-2\ell}\bigr).
$$
A useful nonnegative form of the result is
$$
 \boxed{\displaystyle
 T_q=\begin{cases}
 \sum_{\ell\ge0}f_{q-2-2\ell},&q<n,\\[2pt]
 \sum_{\ell\ge0}(a_{q+2+2\ell}+b_{q+1+2\ell}),&q\ge n.
 \end{cases}}
$$
Indeed the ordinary Lefschetz identity on subdivided augmented chains gives $\sum_i(-1)^i f_i=\sum_j(-1)^j\tau_j$. Together with $\sum_i f_i=\sum_j\delta_j$, this says that the sum of $f_i$ over $i\equiv q\bmod2$ equals the sum of $a_j$ on that parity and $b_j$ on the other parity. For $q\ge n$ all fixed classes on that parity have already appeared in the first sum of the alternating formula. The result follows by subtracting the terms already used. For $q<n$ the original classes are all absent.

## 5. Verification of the grid inputs

A fixed matching gives a simplex of the fixed space on its edge orbits. Two different orbits are compatible if their union is a matching. The fixed point has equal barycentric coordinates on all edges of an orbit. Use the orbit weights as its coordinates. For the row action this gives the join of the matching complexes of two paths on $n$ vertices. For a path the size-graded homology is one copy in size $\lfloor n/3\rfloor$ when $n\not\equiv2\bmod3$ and is zero otherwise. One proof is to use the independence complex of the line graph of the path. Splitting at the penultimate vertex gives two cones with intersection the independence complex on three fewer vertices. The initial cases give the assertion including the augmented empty complex. The row-fixed contribution is therefore one in size $2\lfloor n/3\rfloor$ when nonzero.

For the other two actions write $n=2m+\epsilon$ and let the half state $W$ have $j$ returns and shift $m+j-a(W)$. Use the following rule on each actual path copy. Let $u$ be its signed table entry before the character parity factor. It contributes $|u|$ fixed classes in size
$$
 m+j+[u<0].
$$
Here is an independent explanation of the rule. For even $C$ or $H$, the available central orbits form a simplex or are absent. Project the augmented orbit complex to the quotient retaining the half cells which have no available orbit. The kernel is acyclic by the half-degree filtration. The retained labels are respectively $7$ or $3,6,7$. Reading the state differentials gives the full-mask cells for $C$. For $H$ the point and $A$ classes are in their ordinary normalized degree and the $B,C$ classes one degree higher. The others vanish. For odd $C$ the two central verticals simply suspend the half. For odd $H$ the two central pairs attach cones over levels $6,3$. Their cone map to $W$ has cokernel only for $J_7,A_k$, and kernel only for $G,B_k,C_k$. The first contributes in ordinary normalized size, the second one higher. These projections and cones respect labelled homotopies. In particular the ranks are integral and free, including the path-state restrictions.

Thus the total fixed rank equals the sum of the individual absolute diagonal weights, namely $\sum\delta_q$. The return bound gives $m+j+1\le m+\lfloor m/10\rfloor+1<n$ for $m\ge2$, and also for odd $n=3$. For $n=2$ the sole state $A_0$ gives no even $C$ fixed classes and two even $H$ classes in size one. This finishes the input checks.

For example, at $n=24$ and $g=C$, the fixed ranks are $f_{13}=1057,\ f_{14}=2$. The torsion counts are 1057 in sizes $15,17,19,21,23$, two in sizes $16,18,20,22,24$, and thirty in size 25. Every other torsion count is zero.

## 6. Direct integral tests

Run the following command in the directory containing this report and *direct.py*.

    python3 quotient.py

The program constructs the full barycentric subdivision for $2\le n\le4$ and takes the actual quotient boundary of each flag. At length four this includes 144,501 flags before taking orbits. It independently subdivides just the edges whose ends are interchanged by the involution, for every $2\le n\le6$. These edges have disjoint vertex sets. After their stellar subdivisions no simplex contains both vertices of an exchanged pair. All stabilizers therefore act pointwise. The old vertices are ordered by orbits with transposed pairs consecutive and all new midpoints fixed, so the action preserves each induced simplex ordering. The two subdivisions agree wherever both are computed.

Integral Euclidean operations reduce each boundary separately. The torsion of its cokernel is the torsion of homology one size lower, since the quotient by homology is a free boundary group. The calculation does not impose any torsion exponent. It checks the resulting free and torsion counts against the formulas using independent grid action matrices. The first nonzero torsion in this test occurs in the two half-turn quotients below.

| Length | Action | Nonzero fixed ranks by size | Nonzero reduced quotient homology by size |
|---:|---|---|---|
| 2 | $H$ | $f_1=2$ | none |
| 3 | $H$ | $f_1=1$ | $H_3=\mathbb Z^3$ |
| 4 | $C$ | $f_3=1$ | $H_4=\mathbb Z^4$ |
| 4 | $H$ | $f_2=3$ | $H_4=\mathbb Z^6$ |
| 5 | $H$ | $f_2=2$ | $H_4=(\mathbb Z/2)^2,\ H_5=\mathbb Z^7$ |
| 6 | $H$ | $f_3=5$ | $H_5=(\mathbb Z/2)^5,\ H_6=\mathbb Z^{13}$ |

The subscripts in the table are matching sizes, including for the quotient. Subtract one to obtain ordinary reduced homology dimensions.

## 7. A direct quotient calculation with more than one original homology degree

The following supplementary test works directly with orbit cells of the stellarly subdivided whole grid.

    python3 quotient_morse.py 10
    python3 quotient_morse.py 2 3 4 5 6 7 8 9 10 11

The first command is the shortest check of a grid with two original homology degrees. The second also compares the small cases above. The upper lengths need more memory for the projected boundaries. The grid action formulas enter only when comparing the output.

The subdivided complex is described as a flag complex. The new midpoint of a transposed compatible pair is compatible with both old endpoints, and with any other vertex compatible with its whole carrier. A pair of transposed old vertices is now incompatible. For two new midpoints test compatibility of the two carriers. This describes the successive stellar subdivisions because the subdivided edges have disjoint endpoint sets.

List the nonfixed old vertices first, in consecutive transposed pairs. All fixed vertices follow. A nonfixed orbit cell has a unique representative containing the first member of its earliest occupied transposed pair. Partition the orbit cells by that earliest pair, putting the purely fixed cells last. Within a nonfixed layer force that first member, remove its incompatible vertices and prohibit earlier pairs. Thus each layer is expressed by independent sets of a residual conflict graph. A face deletion either stays in its layer or goes to a later layer. In particular the differential on the last layer alone is the actual augmented fixed chain differential.

Within a layer choose a residual vertex $p$ of minimum conflict degree, resolving ties in the given order. Pair every residual face with no neighbour of $p$ by toggling $p$. Partition the remaining faces by their first selected neighbour $v$, force it, delete its closed neighbourhood and all earlier candidate neighbours, and repeat. An empty residual graph gives one critical cell. Order the branches at each split by selected neighbour, placing the no-neighbour branch last.

For an upper matched face, deleting a vertex other than the pivot or one of the earlier forced choices leaves an upper face. Deleting a forced choice moves to a later layer or a later branch at the first differing step. It follows that the boundary component from upper to lower matched cells is triangular with unit diagonal. Distinct faces of one simplex cannot be identified in the orbit projection, because its vertices belong to distinct vertex orbits. The action preserves the simplex ordering. The incidence coefficients in this argument are therefore the usual alternating signs.

Write $U$ for the span of all upper cells. Quotient by $U+dU$, an acyclic direct sum of free pairs. The quotient has the critical cells as an integral basis. To project a lower face, set the boundary of its matched upper face to zero and solve for it using its unit coefficient. The resulting recursion terminates by the preceding order. The fixed layer is preserved in this operation. The script checks the resulting matrices square to zero and uses sparse integral unit elimination followed by Euclidean diagonalization. It does not infer the torsion exponent from a Betti number computation.

At length ten the three reduced quotient complexes have 1,366, 1,477 and 1,518 critical generators for $R,C,H$, respectively. The direct integral results are as follows.

| Action | Free ranks by size | Numbers of order-two factors by size |
|---|---|---|
| $R$ | $137$ at 10 and $1$ at 11 | $1$ at 8 |
| $C$ | $141$ at 10 | $11$ at 8 and $2$ at 10 |
| $H$ | $129$ at 10 and $1$ at 11 | $15$ at 7 and $15$ at 9 |

In particular the column quotient has both free homology and torsion in size ten. Its two torsion factors there are predicted by the sign lines in original size eleven. This case tests the connecting term across the boundary between the low- and high-degree formulas.

At length eleven the direct calculation also agrees in every size. For $R,C,H$ respectively, the free ranks in size eleven are $222,214,224$ and in size twelve they are all six. The row quotient has no torsion. The column quotient has sixteen order-two factors in each of sizes eight and ten. The half-turn quotient has four in each of sizes seven and nine. All thirty fixed and quotient calculations for the three involutions and lengths two through eleven agree with the path predictions. The longest run used approximately two gigabytes of memory.
