# Independent review of the coefficient bounds and the valley theorem

**Verdict.** I found no counterexample or substantive gap in the three arguments in `sharp`. The componentwise minima in `valley.md` hold for all indicated primes and starting levels, including presentations with shifted rows. I recommend retaining the theorem and shortening its lower-bound proof as below. The optimization in `moving.md` applies only to the stated independent groups and order rule. The claims concern presentations over $\mathbb Z[u,v]$ in degrees zero and one, with finite $p$-primary components and free affine terms. They give no optimality result for graph attachments. I have not assessed priority.

For clarity, in the valley problem the first nonzero onset occurs at $a$, with $S,r,S,S,\ldots$ thereafter and $1\le r<S$. Write $k_0=\lfloor S/(r+1)\rfloor$ and $g_k=\max(0,\lceil(S-k)/r\rceil-k-1)$. In the order $(b_0,b_1,c_0,c_1)$ the two answers are

- **Scalar onsets.** The minimal tuples are $(S+k,g_k,S+k,S+1+g_k)$ for integers $0\le k\le k_0$. The least generator count is $S+k_0$.
- **Exactly one unit at each positive onset.** The unique minimal tuple is $(2S-r,0,2S-r,S+1)$.

Every listed tuple admits the least possible exponent $p^{a+2}$. Here $b_i$ and $c_i$ count generators and relation columns in degree $i$.

## 1. The finite-group argument in `report.md`

**Coefficient reduction and paths, lines 13–54.** First impose the degree-zero relations. The degree-one image is a subgroup $Q$ of $X^2\oplus L$ with $L$ free on the shifted rows. At level $j$ one must take the ambient image $Q_j$ before imposing zero shifted coordinate. For each of the $m$ degree-$(m-1)$ monomials the shifted entry occupies its own slot. Thus the displayed map $\psi_j$ has cokernel $W_m/p^j W_m$ and kernel the group of length-$m$ paths from zero to zero. Its first two kernel lengths vanish at $m=0,1$. Taking lengths and summing second differences proves (1) and (2), with $(m-h)_+$ in (2).

In the restricted relation $T$ both projections are onto. The projections of $T\cap(E_i\times C)$ have respective kernels $E_1$ and $E_i\cap F$, with $|E_1|=|F|$. Thus the increments of $\ell E_i$ decrease weakly. The endpoint map on length-$m$ paths from zero in $T$ has image $E_m$ and equal fiber sizes. This gives $k_j(m)=m\ell E_1-\ell E_m$ and $\ell(C/E_m)=\sum_h\mu_{h,j}(h-m)_+$. The opposite directions of these two positive parts are correct. In particular $B_j=\sum_h h\mu_{h,j}=\ell C_j$ and $r_j=\sum_h\mu_{h,j}=\ell T_j-\ell C_j$.

The identification with full irrelevant torsion is justified. At Koszul degrees at least two the first homology vanishes because the relation module is generated in degrees at most one. For $w$ of degree $m\ge1$ killed by $u^a,v^b$, repeatedly solving $u(u^{a-i}w)=vz_{i-1}$ from $z_0=0$ gives $w=vz_a$, $u^az_a=v^{b+1}z_a=0$. The final Koszul degree is $m+1$. Hence $H_m=v^mC$ and the endpoint calculation gives $H_m\simeq C/E_m$. The quotient by $H$ has no simultaneous $u,v$ annihilator, as used in the Koszul comparison.

For the field step the identity $T(U+pC)=T(U)+pC$ follows by lifting one correction through each projection. The image relation on $C/pC$ therefore fills this space for the first time at $s_j$. Before then all steps are strict. This proves $d_p(C)\ge s_j$ and the column bound when $s_j>0$. No injection $C/pC\to X_j/pX_j$ is needed.

**Capacity and kernel quotient, lines 58–129.** On a cyclic summand of order $p^n$, set $d=\min(n,j)$. The common reduction and multiplication kernel has length
$$
\bigl[d-\max(a-1,\min(n,z+1)+j-z-1)\bigr]_+ .
$$
This is $w_j(n)$. For a terminal interval remove the second term inside the maximum. Counting contributing factors gives (3), and the exponent bound on $T_j\le Q_j$ gives $\tau_j c_1\ge B_j+r_j$. The endpoint claims include $a=1$ and $a=z$.

For (4), the vanishing of $k_{z+1}$ forces $\ker\psi\subset p^{z+1}A$. If $p^j\widehat w=\psi\rho$, the class of $\rho$ in $A/p^j A$ is independent of both choices. Every kernel element has a lift with image in $p^jP$. A class killed at $a-1$ permits $\rho=p^{j-a+1}\sigma$ with $\sigma\in p^{a-1}A$ by lower-end injectivity. A class coming from $p^{z+1-j}D[p^{z+1}]$ permits $\rho\in p^{z+1}A$ by upper-end injectivity. On a cyclic summand the denominator has length
$$
\max\{\min(n,a-1),\ (\min(n,z+1)-(z+1-j))_+\}.
$$
Subtracting from $d$ recovers the same weight. This verifies the surjection and (5) without assuming $Q$ is saturated.

Taking limits at fixed coefficient indices preserves the ordering of the layer dimensions. The weighted sum of their successive slope drops bounds $r_j$, and $w_j(n)\le\tau_j$ gives (6) by integrality. Subtraction at $z+1,z$ gives (7) with both $k_z$ and the difference of relation-image lengths on the right. The latter is nonnegative by surjective reduction. The finite suffix intervals occupy disjoint ranges of slope drops, so their lower bounds telescope to (8). A final infinite interval contributes its state count and requires no slope drop.

**Sharpness, lines 133–143.** The isolated guard has an independent target of order $p$ above its exceptional level. Removing it gives the constant tail. Direct sums realize the asserted elementary discrepancies. The regularity argument uses degree-zero generators, giving the two upper bounds $\operatorname{end}H^1\le-1$ and $\operatorname{end}H^2\le-2$ by the two-variable Čech sequence. The bounded orders of a finite homogeneous generating list force eventual stabilization.

For the separated intervals, induction gives $w_i\le\max r_i$ for the number of pending columns. The $F$ assignments therefore fit before allocating the $I$ assignments. Expanding $w_i=r_i^*+(w_{i-1}-B_i)_+$ gives $w_t=N-B$, also when a terminal interval leaves earlier guards pending. Along a column the inequalities $d\ge d'+l'$ and $n\ge n'+1$ hold even across skipped intervals. Before a current $F$ becomes active, its preceding $I$ target dominates its order unless it vanishes. After a finite endpoint the next $I$ target or final guard dominates it. Distinct columns have disjoint target supports. Inside the interval the target condition forces divisibility by $p^{n-1}$ in each current column, and that same multiple isolates the desired pair because $d+l_i+n-1=z_i$ for a finite current interval. In a terminal assignment there are no later entries. This proves the exact restriction in both directions. Multiplication by $p^n$ in a guarded column kills its unshifted part and supplies the claimed shifted order bound. The dominance argument with $g=\max(0,N-b_0)$ is valid. For scalar competitors whose other differences vary, only the first and last endpoint estimates are needed.

## 2. The moving arc

At a positive run endpoint $t$, each cyclic factor whose coordinate realizes $d(t)$ must have order $p^t$. Otherwise the coordinate would have attained the same value earlier or increased at the next step. The reverse construction with valuation $t-d(t)$ gives the desired maximum, so one factor per run is optimal for each independent site.

At level $j$ all targets are in independent groups. Prescribing the second component in the active elementary span forces each coefficient to be divisible by $p^{c_j}$. The resulting edges give one standard string per maximal active arc, and induction backwards from zero excludes additional states. The empty arc has injective second projection. The fixed suffix construction satisfies the same order test. Stabilization begins at the prescribed final change, which also forces the minimal exponent for a nonzero array.

The run count is the sum of $|I_j\setminus I_{j-1}|$. Consecutive rises have zero overlap. Consecutive falls delete disjoint subsets, fixing their overlap. At a rise of size $b$ followed by a fall, at most $\min(b,s_j)$ new sites can survive. At a fall followed by a rise of size $b$, at most $\min(b,K-s_{j-2})$ additions can come from outside the pre-fall arc. Removing the oldest sites and adding at the other end attains both maxima simultaneously, including a fall to zero when the next insertion position is retained. Plateaus give empty increment sets. These bounds also apply to disconnected nested subsets. The comparison with the fixed suffix follows without asserting global minimality.

## 3. Valley lower bounds and suggested simplifications

**The window argument, lines 33–40.** The supplied complement-basis proof works. Its short embedding sentence uses both the restriction to $C_a$ by forward and backward induction and the decomposition of the restricted relation into blocks. One can avoid both steps by selecting a single longest path directly.

Write states in forward traversal order. Since $C_a$ is elementary and $E_{S-1}\ne E_S$, the increment formula gives $y_S\in F\setminus E_{S-1}$. Choose a path
$$
0\longrightarrow y_1\longrightarrow\cdots\longrightarrow y_S\longrightarrow 0 .
$$
A shorter prefix to $y_i$ would give a shorter path to $y_S$. Hence $y_i\in E_i\setminus E_{i-1}$. The vectors $v^r y_{r+1},\ldots,v^r y_S$ are independent in the actual module because $\ker(v^r|_{C_a})=E_r$. With out-of-range states zero,
$$
u^h v^{r-h}y_i=v^r y_{i+h}.
$$
For $0\le h\le r$ the surviving indices $r-h+1,\ldots,S-h$ cover all $S$ states. This proves (3) without any splitting assumption.

**The layer estimate, lines 42–56 and 76–84.** In $D=W_r$, the group $(H_a)_r$ occupies exact-order-$p^a$ factors and $(H_{a+2})_r$ occupies factors of order at least $p^{a+2}$. Each is elementary of length at least $S-r$. The two sets of factors are disjoint, yielding $\lambda_a(D)\ge2(S-r)$. The $r(S+1)$ indicated relations are independent because a nonzero returning path in the selected string needs at least $S+1$ steps.

An alternative derivation gives a stronger profile bound. When $s_{a-1}=0<s_a$, $T_a\subseteq\ker(Q_a\to Q_{a-1})$ since both state entries reduce to zero. Thus $\ell Q_a-\ell Q_{a-1}\ge B_a+r_a$, and $k_{a-1}(m)=0$. Subtracting (1) of the report at these two levels yields
$$
\lambda_a(W_m)\le(m+1)\lambda_a(X)+m b_1
-\sum_h\mu_{h,a}\bigl[m(h+1)-(m-h)_+\bigr].
$$
All bracketed terms are nonnegative. Taking just $h=s_a>m$ gives the proposed upper bound. For the lower bound over arbitrary changes, reduction of $C_j/E_m$ modulo $p$ leaves at least $s_j-m$ strict steps when $s_j>m$. The two maps at the neighboring levels where $s\le m$ confine $(H_j)_m$ to the cyclic factors indexed by its interval. A last infinite interval only uses the left neighbor. Summing the maximum over each interval is justified by disjoint supports. This includes $m=0$.

**The columns, lines 58–74.** Put $b=\dim C_a$. The image from $C_{a+2}$ to $C_a$ is annihilated by $I^r$ after factoring through $C_{a+1}$. The kernel of this map lies in $p^aX_{a+2}$, which needs exactly $\sum_{n\ge a+1}m_n(X)$ generators. Combining (3) with $d_p(C_{a+2})\ge S$ gives at least $2S-b$ such factors. Multiplication by $p$ out of $C_a$ loses at most $m_a(X)$ dimensions. Consequently
$$
d_p(C_{a+1})\ge b-m_a(X)\ge 2S-b_0.
$$
Thus a unit middle discrepancy forces $b_0\ge2S-r$. For scalar data the field relation fills dimension at least $t=S-k$ in $r$ steps. Its nonincreasing increments give (6).

There is a stronger shortcut for the scalar column count. The **terminal** onset is $S$, since $W$ itself has bounded exponent. Its integral shifted block has full row rank $b_1$ by finiteness of $W_1$. The effective degree-zero relation is an image of that block's integral kernel of rank $c_1-b_1$. The field argument therefore gives
$$
c_1\ge b_1+S+1.
$$
This use of the integral kernel is specific to the stabilized module. At intermediate coefficient levels the ambient image remains essential.

## 4. Valley constructions and minimality

For $1\le k\le S-r$ there are $k+1$ inactive sites available for $\lceil(S-k)/r\rceil$ boundaries, leaving exactly $g_k$ splits. The orders of the distinguished elements at the three levels are as stated. At level one only site $0$ vanishes. At level two only active sites have order $p^2$, and each extra column separates an internal edge into two endpoint edges. Independent targets force all cyclic coefficients into $p\mathbb Z$ when the second component lies in the active elementary span. From level three the distinct shifted entries force every extra coefficient into $p\mathbb Z$, killing its unshifted term. Only $\delta$ has the smaller order. This also covers adjacent inactive sites and $k=S-r$.

For $k=0$, at level two the terminal coefficient is divisible by $p$. Modulo $pX$ the remaining relation has injective second projection, placing all returning paths in $pX$. Each cut $tr$ lies strictly below $S$. At $j\ge3$ the shared shifted row imposes $d+pb'\equiv0\pmod{p^{j-1}}$. Since the states have order $p^2$, the terminal contributions span precisely $p(x_S-x_r)$, attained by $d=p,b'=-1$. Other extra terms vanish. Subtracting the earlier edge at distance $S-r$ gives the displayed triangular basis, including the initial edge when the earlier index is zero. This works in characteristic two.

For delay $a-1$, multiplication by $p^{a-1}$ identifies each old cyclic quotient at $j-a+1$ with the indicated subgroup in the enlarged quotient at $j$. The same argument applies to each free shifted coordinate. All degree-one entries must be scaled. Below $a$ their images vanish. Every shifted order bound becomes $p^{a+2}$ because the same old column combinations now multiply the shifted entries by the extra factor. The change from $a+1$ to $a+2$ proves optimality.

Finally, with $k=b_0-S$, the layer bound gives $(r+1)k+r b_1\ge S-r$ and hence $b_1\ge g_k$. The first zero of $g_k$ is $k_0=\lfloor S/(r+1)\rfloor$, and $g_k$ drops by at least one at each prior step. Thus $k+g_k\ge k_0$. The tuple at $k_0$ is componentwise no larger than any candidate with $k>k_0$, and the displayed tuples are pairwise incomparable. Finiteness gives $c_0\ge b_0$. For the single-unit specification the case $k=S-r$ attains all four coordinate minima.

## 5. Independent checks

The accompanying [audit.py](audit.py) uses only the Python standard library. Run `python3 -B audit.py` with assertions enabled. It builds signed integer relations in homogeneous degree, inserts the diagonal coefficient bounds, and computes an integral lattice index by triangular elimination with Bézout operations. It repeats the calculation independently at each level. It checks second differences through $b_0+1$, using $s_j\le b_0$, and checks stabilization one coefficient level past the predicted exponent.

All checks passed.

| Check | Coverage |
|---|---|
| Valley matrices | 704 cases, every $2\le S\le12$, $1\le r<S$, $0\le k\le S-r$. Each triple uses $p=2,a=1$ and one additional prime from $3,5,11,101$ with a start from 2 through 8. Gap placements and special sites vary. |
| Moving arc | 842,000 labelled nested schedules for all 3,124 nonzero words of length five over $0,\ldots,4$, including disconnected sets. Integer matrices cover all 255 nonzero words of length four over $0,\ldots,3$. |
| Intervals | 39 shuffled separated constructions and six changing arrays. Checks include the weighted inequalities, terminal and finite cases, skipped intervals, and pending guards. |
| Cyclic weights | 72,800 individual comparisons of the common kernel and torsion quotient formulas. |

For the smallest valley $p=2,a=1,S=2,r=1$, the first four lengths $f_j(0),\ldots,f_j(3)$ expose the difference between the two specifications.

| $(b_0,b_1,c_0,c_1)$ | $j=1$ | $j=2$ | $j=3$ |
|---|---|---|---|
| $(2,1,2,4)$ | $2,2,2,3$ | $4,3,4,5$ | $4,4,4,5$ |
| $(3,0,3,3)$ | $3,3,3,4$ | $5,5,6,7$ | $6,6,6,7$ |

Both have onsets $2,1,2$. The shifted example has $\mu_{1,2}=2$, while the unshifted example has $\mu_{1,2}=1$. These computations test the constructions and several necessary inequalities. The universal minima follow from the proofs above.
