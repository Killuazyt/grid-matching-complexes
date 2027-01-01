# Exact counts for a drop followed by an immediate recovery

This is an additional case beyond constant separated intervals. It also shows why replacing an entire changing positive interval by its largest onset can give an incorrect generator minimum.

Use the definitions and hypotheses of the [referee report](report.md), in particular finite $p$-primary homogeneous components and only generator and relation degrees zero and one. Fix $a\ge1$ and $1\le r<S$. Prescribe the scalar onsets by
$$
 s_j=0\ (j<a),\qquad s_a=S,\qquad s_{a+1}=r,\qquad
 s_j=S\ (j\ge a+2).
$$
All affine terms are free.

**Theorem.** Put
$$
 k_0=\left\lceil\frac{S-r}{r+1}\right\rceil=\left\lfloor\frac{S}{r+1}\right\rfloor,
 \qquad
 g_k=\max\left(0,\left\lceil\frac{S-k}{r}\right\rceil-k-1\right).
$$
The componentwise minimal tuples $(b_0,b_1,c_0,c_1)$ are exactly
$$
 \boxed{(S+k,\ g_k,\ S+k,\ S+1+g_k),\qquad 0\le k\le k_0,\quad k\in\mathbb Z.}
 \tag{1}
$$
The least total number of generators is $S+k_0$. This minimum can be attained without shifted generators, with $S+1$ degree-one columns, and with exponent $p^{a+2}$. The exponent is minimal for every tuple in (1).

If instead the full array is prescribed to have a single unit second difference at each positive onset and zero elsewhere, the unique minimal tuple is
$$
 \boxed{(2S-r,\ 0,\ 2S-r,\ S+1).} \tag{2}
$$
The exponent $p^{a+2}$ is again attainable.

## Lower bounds

Write $I=(u,v)$, $H_j=H^0_I(W/p^jW)$, and $C_j=(H_j)_0$. The first active group $C_a$ lies in $p^{a-1}X/p^aX$ and is elementary. Put $b=\dim C_a\ge S$. In the elementary relation on $C_a$, take a standard string of length $S$. For completeness, the field reduction used here is the elementary basis argument of §4 of the [source report](../relations/report.md). For the reachability filtration $E_i$, choose a successive complement basis of $E_i\cap F$ modulo $E_{i-1}\cap F$, where $F$ is the first axis. Lift each selected vector to a path of length $i$ from zero and append the edge to zero. At position $h$ the states are independent modulo $E_{h-1}$. Indeed a dependence with largest path length $t$ can be continued for $t-h$ steps, padding shorter paths with zeros. It would put a nontrivial combination of the selected endpoints of length $t$ in $E_{t-1}\cap F$. The increment identity in the report shows the number of states so chosen is $\dim C_a$. The paths therefore give the string basis, and their edges give a relation basis by projecting the edges with nonzero first state and then using independence of the initial targets.

Within a length-$S$ string no nonzero degree-zero vector is killed by $I^r$ for $r<S$. In the order $x_1,\ldots,x_S$ with $ux_1=vx_S=0$ and $ux_i=vx_{i-1}$, the monomial $u^h v^{r-h}$ retains the window of coordinates $h+1,\ldots,h+S-r$, with independent images. These windows for $0\le h\le r$ cover every coordinate. The string submodule embeds because a sum of consecutive relations supported in $C_a$ has every state in $C_a$, by forward and backward induction. Thus
$$
 \dim(0:_{C_a} I^r)\le b-S .
 \tag{3}
$$
In particular $b_0\ge S$ and $c_1\ge S+1$.

**The constraint on shifted rows.** Work in graded degree $r$, and set $D=W_r$. The torsion group $(H_{a+1})_r$ is zero. The groups $(H_a)_r$ and $(H_{a+2})_r$ both have length at least $S-r$. The first lies simultaneously in the kernel of reduction to $a-1$ and the kernel of multiplication by $p$ to $a+1$. The second lies in the kernel of reduction to $a+1$. In a cyclic decomposition of $D$, we obtain
$$
 m_a(D)\ge S-r,\qquad \sum_{n\ge a+2}m_n(D)\ge S-r .
$$
Consequently $\lambda_a(D)=\ell(p^{a-1}D/p^aD)\ge2(S-r)$.

In degree $r$, the ambient group before degree-one relations is $P=X^{r+1}\oplus L^r$. The length-$S$ string at level $a$ supplies $r(S+1)$ independent relations inside its $a$-th layer $p^{a-1}P/p^a P$. Indeed each selected edge is in $Q_a$ with both unshifted components in the indicated layer and shifted part zero. The consecutive-difference map on $r$ copies of this string has zero kernel, because a nonzero zero-return path needs at least $S+1$ edges. All these relations map to zero in the layer of $D$. Hence
$$
 2(S-r)\le\lambda_a(D)\le (r+1)b_0+r b_1-r(S+1).
$$
Writing $k=b_0-S$, this is
$$
 (r+1)k+r b_1\ge S-r,\qquad b_1\ge g_k .
 \tag{4}
$$

**The constraint on columns.** The image of $C_{a+2}$ under reduction to level $a$ factors through $C_{a+1}$, so is killed by $I^r$. By (3) its rank is at most $b-S$. Its kernel is a subgroup of $p^aX_{a+2}$. Lifting generators of the image and adjoining generators of the kernel gives $S\le d_p(C_{a+2})\le b-S+d_p(p^aX_{a+2})$. Hence
$$
 \sum_{n\ge a+1}m_n(X)\ge 2S-b .
$$
On the other hand multiplication by $p$ from $C_a$ to $C_{a+1}$ loses at most $m_a(X)$ dimensions. Combining these two inequalities gives
$$
 d_p(C_{a+1})\ge b-m_a(X)\ge 2S-b_0=S-k .
 \tag{5}
$$
For $k\le k_0$ put $t=S-k>0$. The image relation in $(C_{a+1}/pC_{a+1})^2$ reaches a space of dimension at least $t$ in $r$ steps. Its increments are nonincreasing, so the first increment is at least $\lceil t/r\rceil$. As a subquotient of $Q_{a+1}$ the relation has dimension at most $c_1$, whence
$$
 c_1\ge\max(S+1,t+\lceil t/r\rceil)=S+1+g_k .
 \tag{6}
$$
When the single-unit array is required, $\ell C_{a+1}=r$ also holds. Equation (5) then gives $b_0\ge2S-r$.

Finally $c_0\ge b_0$ by finiteness of $X$. The change between $a+1$ and $a+2$ requires exponent at least $p^{a+2}$. These arguments impose no restriction on the number or placement of shifted generators or on the affine terms.

## A bound for an arbitrary number of changes

The degree argument in (4) applies to any eventually constant onset sequence. Suppose $s_{a-1}=0$, with $s_0=0$, and $s_a>m\ge0$. In the suffix from $a$ onwards, let $J$ range over the maximal intervals on which $s_j>m$. Then
$$
 \sum_J\max_{j\in J}(s_j-m)
 \ \le\ \lambda_a(W_m)
 \ \le\ (m+1)b_0+m b_1-m(s_a+1).
$$
For the left inequality, the group $(H_j)_m$ has generator count at least $s_j-m$ by reducing the relation on $C_j$ modulo $pC_j$. Indeed $(H_j)_m/p(H_j)_m\simeq C_j/(E_m+pC_j)$, with $E_m$ computed in the level-$j$ relation, and the reduced reachability filtration still has $s_j-m$ strict enlargements left. At the two ends of $J$ the same reduction and multiplication argument as in §2 of the [report](report.md), now applied to $D=W_m$, places this group on factors with order exponents belonging to $J$. For an infinite final interval only the reduction is needed. Distinct intervals use disjoint factors. The right inequality is the same layer calculation with a length-$s_a$ string and $m$ copies of its edges.

## Constructions at $a=1$

Write a column as $(x,y,z)$ for $ux-vy+z$, with $z$ in the free group on the shifted rows. Every cyclic degree-zero generator receives its diagonal order relation.

### The case $1\le k\le k_0$ and the single-unit construction

The following works for all $1\le k\le S-r$, so includes the choice $k=S-r$ used in (2). Write $t=S-k$ and $h=\lceil t/r\rceil$. Partition $t$ sites into $h$ consecutive strings of lengths $r,\ldots,r,t-(h-1)r$. Place them on a circle of $S+1$ sites with $k+1$ inactive sites. Use inactive sites to separate as many of the cyclic string boundaries as possible, placing any spare inactive sites beside an existing gap. There are precisely $g_k=(h-k-1)_+$ boundaries between consecutive active sites still needing a split. Name two distinct inactive sites $0,\delta$.

Assign a distinguished element $y_i$ to every site. All underlying cyclic factors are independent, with orders in the following table.

| Site | $y_i$ | Orders of the underlying generators |
|---|---|---|
| Active | $x_i$ | $p^2$ |
| $0$ | $p z_0$ | $p^3$ for $z_0$ |
| $\delta$ | $x_\delta$ | $p$ |
| Other inactive | $x_i+p z_i$ | $p$ for $x_i$, $p^3$ for $z_i$ |

There are $t+2+2(k-1)=S+k$ degree-zero generators. Use the $S+1$ cyclic columns $(y_i,y_{i+1},0)$. At each boundary still needing a split, say from $i$ to $i+1$, add one column
$$
 (p y_i,0,p^2 e)
$$
using a distinct new shifted generator $e$. Each such generator is killed by $p^3$ by multiplying this relation by $p$. No further columns are required.

At level one all the $y_i$ have order $p$ except $y_0=0$, and all extra columns vanish. This gives a single length-$S$ string. At level two precisely the active sites have order $p^2$, the others having order $p$. Multiplying the cyclic columns by $p$ gives the elementary strings on the active arcs. Each extra column adds the edge $(p y_i,0)$ and hence also $(0,p y_{i+1})$ by subtraction. It splits the indicated edge into the two desired end edges. Conversely, in any combination whose second coordinate is in the active elementary span all cyclic coefficients must be divisible by $p$, by independence of targets. The extra columns are already supported on this span. Backward induction from zero therefore verifies the exact restriction and gives onset $r$.

From level three onwards all sites except $\delta$ have order $p^2$, and $y_\delta$ has order $p$. A combination with zero shifted coordinates uses each extra column with coefficient divisible by $p$, killing its unshifted contribution. The cyclic columns give exactly one elementary string of length $S$, by the same target argument. When $k=S-r$, the middle level also has exactly one string, giving (2).

### The case $k=0$

Here $g_0=\lceil S/r\rceil-1\ge1$. Take $x_1,\ldots,x_S$ of order $p^2$ and shifted generators $e_1,\ldots,e_{g_0}$. Use the columns
$$
 (0,x_1,0),\qquad (x_i,x_{i+1},0)\ (1\le i<S),\qquad
 (x_S,0,p e_1),\qquad
 (p x_{tr},0,p^2 e_t)\ (1\le t\le g_0).
$$
Every shifted generator is killed by $p^3$. At level one the columns give the length-$S$ string. At level two the shifted constraint forces the coefficient of the $x_S$ column to be divisible by $p$. Modulo $pX$ the remaining relation has injective second projection, so the zero-return subgroup lies in $pX$. To have second coordinate in $pX$, all of the first $S$ coefficients must be divisible by $p$. The restriction to $pX$ is thus the full scaled string with cuts after $r,2r,\ldots,g_0r$. Its onset is $r$.

At every level $j\ge3$, the shifted constraint eliminates the extra columns with $t>1$ from the effective relation, because their coefficients are divisible by $p$. If the terminal coefficient is $d$ and the coefficient of the first extra column is $b'$, then $d+p b'\equiv0\bmod p^{j-1}$. The effective terminal pair is therefore $(p(x_S-x_r),0)$. The same projection argument puts the zero-return subgroup in $pX$. Inside $pX$ the restriction consists of the initial and interior scaled edges and this new terminal pair. It is one string of length $S$. Indeed for $d'=S-r>0$ set
$$
 w_i=p x_i-p x_{i-d'},\qquad x_l=0\quad(l\le0).
$$
The $w_i$ form a triangular basis. Subtracting the edge at index $i-d'$ from the edge at index $i$, with initial edge at index zero and zero edges at negative indices, gives $(w_i,w_{i+1})$ for $1\le i<S$. The initial and terminal edges are $(0,w_1)$ and $(w_S,0)$. Their number is $S+1$, and they span the entire restricted relation. This works also in characteristic two.

## Delaying the start and completing the minimum proof

For arbitrary $a$, increase every degree-zero order exponent by $a-1$ and multiply all entries of all degree-one columns, including shifted entries, by $p^{a-1}$. Below $a$ the relation vanishes. For $j\ge a$ identify the old ambient group reduced at $j-a+1$ with the $p^{a-1}$-multiple subgroup of the enlarged ambient group reduced at $j$, coordinate by coordinate. The degree-one relation images correspond under this identification. All states on zero-return paths lie in that subgroup. The resulting array is exactly the delayed one. The same column multiples as before force the shifted generators to be killed by $p^{a+2}$.

For $0\le k\le k_0$ the constructions attain all lower bounds in (1). For $k>k_0$, the tuple at $k_0$ dominates every candidate. The $g_k$ decrease strictly up to $k_0$, where they reach zero, so the listed tuples are incomparable. The total generator minimum follows from $k+g_k\ge k_0$. The single-unit lower bound and the construction at $k=S-r$ prove (2).

For example $S=2,r=1,a=1$ gives the tuples $(2,1,2,4)$ and $(3,0,3,3)$. The latter needs just the three pairs $(x,pz),(pz,y),(y,x)$ with orders $p,p^2,p^3$ for $x,y,z$. Both tuples require three generators despite a single uninterrupted positive interval with maximum two. For $S=3,r=1$ the scalar minimum is four generators, while the single-unit array requires five.

The [construction tests](valley.py) check 74 instances by the independent walk method in [check.py](check.py), with primes $2,3,5$, starts $1,3$, all displayed minimal choices in the tested ranges, and the single-unit choice. A second method tests 215 presentations, with primes $2,3,7$ and peak heights through $11$, using the actual homogeneous matrices. It splits an entry of smallest valuation modulo $p^{a+3}$, clears that row, and accounts for the resulting cyclic factor simultaneously at all coefficient levels. All other entries of the pivot column can be cleared by row operations because they are divisible by the pivot and its row has no remaining nonzero entries. This independently verifies the second differences and the last coefficient stabilization on the tested range. See [the log](valley.log). Run with Python 3.9 or later.

    python3 -B valley.py
