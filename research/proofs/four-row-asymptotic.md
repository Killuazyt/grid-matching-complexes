# Two asymptotic terms in every fixed four-row deficit

**[PROVED, computer-assisted]** Write $X_n=M(P_4\square P_n)$.
Fix an integer $d\ge0$. Write $d=2j+\epsilon$ with
$\epsilon\in\{0,1\}$ and put $n=2m+\epsilon$. For any field $K$ set
$$
\beta_{n,d}(K)=
\dim_K\widetilde H_{\lfloor3n/2\rfloor-1-j}(X_n;K).
$$
This is the group of deficit $d=3n-2k$ in size $k$. Put
$$
\varphi=\frac{1+\sqrt5}{2},\qquad r=\varphi^{-1},\qquad
q=1+r^2,\qquad \gamma=20+11\sqrt5 .
$$
Then, uniformly in the coefficient field,
$$
\beta_{2m+\epsilon,d}(K)
=\frac{r^j\gamma^d}{q}\binom{m+d}{d}\varphi^m
+O_d\big((m+1)^{d-1}\varphi^m\big).
\tag{1}
$$
The same holds for the free integral rank. The explicit sphere
summands in the [attachment theorem](four-row-returns.md) account
for a proportion tending to one in every such degree.

Here is the sharper two-term version. Use $Q=1-z-z^2$ and
$$
A_1(z)=\frac{1+7z+21z^2+64z^3+60z^4+11z^5-2z^6}{1-z^2},
\qquad
A_2(z)=\frac{z P_2(z)}{(1-z)^3(1+z)^2},
$$
where $P_2$ is the degree-thirteen polynomial in
[the even second-highest series](four-row-even-second.md). Set
$$
B_2=\frac{A_2-A_1^2}{Q}.
$$
This is regular at $r$. For $d\ge1$ put
$$
\begin{aligned}
a_d&=\frac{r^j\gamma^d}{q},\\
b_d&=-r\left.\frac{d}{dz}
 \frac{z^j A_1(z)^d}{(1+rz)^{d+1}}\right|_{z=r}
+\frac{(d-1)r^j A_1(r)^{d-2}B_2(r)}{q^d}.
\end{aligned}
$$
For $d=1$ omit the second summand in $b_d$. Then
$$
\boxed{\displaystyle
\beta_{2m+\epsilon,d}(K)=
\varphi^m\left(a_d\binom{m+d}{d}
+b_d\binom{m+d-1}{d-1}\right)
+O_d\big((m+1)^{d-2}\varphi^m\big).}
\tag{2}
$$
For $d=0$ the exact Fibonacci formula applies. In particular, for
$d\ge2$ the number of $p$-primary cyclic summands in this integral
group and its predecessor together is $O_d((m+1)^{d-2}\varphi^m)$,
uniformly in $p$, by subtracting the rational rank from the
mod-$p$ dimension. This says nothing about their individual orders.
The limits in this note keep $d$ fixed.

## 1. What is left after the two end expansions?

Keep the notation of [the odd second-highest proof](four-row-odd-second.md),
including the five ends of weights $p_i$, the 72 residual types,
their offsets $c_D,c_E$, and the right delays $e_E\in\{0,1,2\}$.
Use **all** deficits, with no truncation of the series in $y$.
For a gap $h$ between two of the five starting ends let
$$
 F_{ij}(x,y)=\sum_{h,d\ge0}
   \dim_K H_{(p_i+p_j+3h-d)/2}(G_h(C_i,C_j);K)\,x^h y^d .
$$
A nonintegral subscript gives zero. For each return of length $u$,
shift $s$ and target $j$ from end $i$, add $x^u y^{p_i-p_j+3u-2s}$
to $R_{ij}$. Use the five-by-five version, without identifying
the two signs of a disc. The [even calculation](four-row-even-second.md)
proves that negative deficits vanish and that the shifts of
deficit in $R$ are nonnegative. Write
$$
C=(I-R)F(I-R)^{\mathsf T}.
\tag{3}
$$
For $h\ge L_i+L_j$ the coefficient of $C$ is exactly the sum of
contributions from pairs of residual ends. This follows in every
size from the simultaneous chain direct sums, before using any
degree bounds. Earlier coefficients have finite length support.
Each residual contribution at deficit $d$ has the form
$$
\dim_K H_k(G_g(D,E);K),\qquad
2k=3g-c_D-c_E-d ,
\tag{4}
$$
where the difference between $h$ and $g$ is one of finitely many
nonnegative integers. The widths in the disc exceptions are seven.
An ordinary unstopped disc branch is taken at width six, moving
its last column into the gap.

For $d\le2$ the residuals in (4) vanish, and at $d=3$ they are
eventually periodic, all by the cited proofs. The main new bound is,
for $\lambda=\sqrt{\varphi}$ and $d\ge4$,
$$
\dim_K H_k(G_g(D,E);K)
=O_d\big(\lambda^g(g+1)^{d-4}\big).
\tag{5}
$$
The proof tracks precisely the cubes discarded in earlier
truncations.

## 2. A loss at each discarded cube

Fix the right residual end $E$. For a left labelled complex $Y$
with integer target $t$, remaining length $a\ge e_E$, and integer
$b$, write $f(Y,t,a,b)$ for the dimension at
$$
2k=3a+t-1-c_E-b
$$
of $G_a(Y,E)$. Formula (4) starts with $Y=D$, $t=-2-c_D$,
$a=g$ and $b=d-3$. The finitely many gaps below $e_E$ do not
affect (5).

For the cube $K_M$ of the [bottom-rank proof](four-row-bottom.md)
put
$$
p(M)=B(W_M)+2(4-|M|).
$$
Here $B$ is the upper table in [the odd top proof](four-row-odd.md),
and $W_M$ retains precisely the rows of $M$, deleting all other
rows. The cube rule pairs $K_M$ with $T^a E$ by forcing crossings
on the other $4-|M|$ rows. By the improved right profile bound
(5) of the odd second-highest proof,
$$
f(K_M,p(M),a,b)=0 \qquad (b<0,\ a\ge e_E).
\tag{6}
$$

Apply the same upper truncation to $Y$ as there, with **fixed**
target $t$ regardless of $b$. At mask $M$ select coordinates in
sizes $s$ satisfying $\delta=t-p(M)-2s>0$. If $Y'$ is the mapping
fiber of the map to the corresponding sum of $K_M[s]$, exactness
gives
$$
f(Y,t,a,b)\ \le\ f(Y',t,a,b)+
\sum_{\text{selected coordinates}} f(K_M,p(M),a,b-\delta).
\tag{7}
$$
Indeed the homology sequence contains the map from the fiber to
the original complex and then to the cubes. Gluing preserves this
triangle by the graded-split cone construction. The equation for
the size of a cube after removing its shift is
$2(k-s)=3a+p(M)-1-c_E-(b-\delta)$. All the chain maps in this
calculation are verified over the integers. No assumption that a
discarded summand actually splits off is used in (7).

Apply (7) over all masks in increasing order. The terms on the
right with smaller $b$ are recorded individually, with multiplicity.
The remaining complex splits into its differential components.
Translating down by $s$ changes $t$ to $t-2s$. If $a>e_E$, applying
one column $T$ on the left changes $a$ to $a-1$ and $t$ to $t+3$.
Thus (7) is repeated with the same rule and fewer columns. At
$a=e_E$ stop and bound the required dimension by the number of
generators. The sets of terminal states, delays and right ends are
finite, so this number is bounded independently of $K$ and the
original gap.

## 3. The two finite graphs

The [checker](../../experiments/verification/check_four_row_asymptotic.py)
builds two graphs. A vertex stores a target and the signed labelled
boundary matrix of a component translated to minimum size zero.
An edge advances one column, applies the mappings in (7) and
keeps one of the resulting differential components. Equal outputs
give parallel edges. These are the transitions that preserve $b$.
The other terms of (7) always enter the second graph at a cube
with a smaller $b$.

* Start the first graph with the 72 residuals at $t=-2-c_D$.
  Apply the truncation already at the start, including its possible
  positive losses. This gives the same states as in the deficit-three
  calculation.
* Start the second graph with the 16 pairs $(K_M,p(M))$. At each
  start take its differential components without an initial truncation.
  Thus (7) for a cube is applied only **after** advancing a column.
  The bound for zero remaining steps uses the whole cube.

The exact graph data are as follows. A singleton without a loop is
called acyclic. Cycles here have multiplicity one on every edge.
Only edges internal to a strongly connected component enter its
description.

| Graph | States | Largest state | Edges counted with multiplicity | Acyclic singletons | Other components |
|---|---:|---:|---:|---:|---|
| Residuals | 331 | 1,070 | 1,576 | 319 | Three 4-cycles |
| Cubes | 265 | 1,161 | 1,465 | 233 | Four 4-cycles, one 12-cycle and the component below |

The last component has four vertices with just the five edges
$$
 A\to B,\quad B\to A,\quad B\to C,\quad C\to D,\quad D\to A.
$$
Its returns to $A$ concatenate loops of lengths two and four.
Internal walks of length $l$ have multiplicity $O(\lambda^l)$,
by the series $1/(1-x^2-x^4)$ with bounded initial and final
segments. The full second graph has the same bound. Indeed a walk
visits any given component in one interval. There are only finitely
many paths in the acyclic graph of components. Each cycle component
contributes a series with radius one, finite at $1/\lambda$, and
there is only one component with this exponential growth. In the
first graph walk multiplicities grow at most polynomially.

It follows by induction on $b\ge0$ that the second graph bounds
each cube term by
$$
 O_b\big(\lambda^a(a+1)^b\big).
\tag{8}
$$
For $b=0$ all discarded terms vanish by (6). For $b>0$ group the
terms by the number of initial steps with no loss before the first
discard. There are $O(\lambda^l)$ such walks of length $l$. Each
can discard at the next column a bounded number of cubes of cost
at least one. The resulting bound summed over $l$ is a constant
times
$$
 \lambda^a\sum_{l=0}^{a-1}(a-l)^{b-1}=O_b(\lambda^a(a+1)^b).
$$
Terms without a discard obey the same bound. This proof uses only
the vanishing for a negative $b$ **at a cube**, where (6) applies.

For the first graph with $b=d-3\ge1$, the initial walk multiplicity
is polynomial. Its convolution with (8) for the first discarded cube
is $O_b(\lambda^a(a+1)^{b-1})$ because any fixed polynomial times
$\lambda^{-l}$ is summable. The possible initial discards also obey
this estimate, and the walks with no loss contribute at most a
polynomial. This proves (5).

## 4. Isolating the singular factor

Use $z=x^2$ and $u=xy$, so that $x^h y^d=z^{(h-d)/2}u^d$.
Only $h\equiv d\pmod2$ occurs since the five weights $p_i$ are
even. For every monomial of $R$ the deficit is also at most the
length, as is visible in the folded table with positive counts.
Thus $R$ has only nonnegative powers of $z$. For each $u$-degree this is a Laurent series in $z$ with
only finitely many negative powers. Put
$$
F_* = F_{JJ},\qquad F_{*,d}=[u^d]F_* .
$$
For the ordinary ranks we need $[z^m]z^j F_{*,d}$. The empty
ordinary strip contributes one constant at $d=0$.

Let $U$ index the other four ends, $V=(I-R_{UU})^{-1}$,
$v=(1,R_{JU}V)$ and
$$
Q_* = 1-R_{JJ}-R_{JU}V R_{UJ}.
$$
Solving for the first row of $(I-R)^{-1}$ in (3) gives
$$
Q_*^2 F_* = v C v^{\mathsf T} = T .
\tag{9}
$$
At $u=0$, the auxiliary determinant is $(1-z^2)^3$. Indeed each
disc has its own loop of length four, the two $E$ ends exchange
in two steps, and the only other auxiliary transitions at weight
zero go from discs to $E$ ends. All fixed coefficients of $V$
and $v$ are therefore rational functions regular for $|z|<1$.
The same holds for $Q_*$. By equivalence of the two signs in
the folded return table, §2 of the [growth proof](four-row-growth.md)
gives
$$
 Q_*=Q-uW(z)+O(u^2).
$$
The notation $O(u^2)$ here and below denotes formal divisibility
by $u^2$. The coefficient $W$ is the polynomial quotient in that proof.

By (5) and eventual periodicity through deficit three the coefficients
$T_d=[u^d]T$ have the following properties.

* For $d\le3$, they are rational with no poles in $0<|z|<1$.
* For $d\ge4$,
  $[z^m]T_d=O_d(\varphi^m(m+1)^{d-4})$.

Indeed the same statements hold first for $C$ by (3) and (4).
Multiplication by any of the fixed coefficients of $v$ preserves
the bounds, since their coefficients grow at most polynomially.
This step requires no rationality of the higher true series.

## 5. Matching two terms

Compare with the formal series
$$
 Q^\circ=Q-u A_1-u^2 B_2,\qquad F^\circ=1/Q^\circ.
$$
By the exact ranks at deficits zero, one and two,
$$
 [u^i]F^\circ=F_{*,i}\quad(0\le i\le2).
$$
In this change of variables the series at deficit two has been
divided by $z$, explaining the single factor $z$ in $A_2$.
Direct polynomial division gives
$$
 A_1-W=Q\,\frac{1+7z+13z^2-3z^3}{1-z},
 \qquad Q\mid (A_2-A_1^2)
$$
where the last divisibility is after clearing powers of $1\pm z$.
Both identities are checked by the finite program. Hence
$Q_*-Q^\circ$ starts at degree one in $u$, with first coefficient
divisible by $Q$ in the ring of functions regular at $r$.

Set $T^\circ=Q_*^2 F^\circ$. The identity
$$
 T^\circ=2Q_*-Q^\circ+(Q_*-Q^\circ)^2/Q^\circ
$$
shows that $[u^d]T^\circ$ satisfies the two estimates for $T_d$
in §4. In detail, $[u^l]1/Q^\circ$ has pole order at most $l+1$
at $r$. In the square, the coefficient of $u^2$ carries two
factors of $Q$, that of $u^3$ at least one, and higher terms need
none. Thus the pole order at $r$ is at most $\max(0,d-3)$.
Every other pole except a possible finite Laurent part at zero
has modulus at least one. This proves the asserted estimates
by partial fractions.

It follows that $T-T^\circ$ starts in degree at least three in $u$.
The $u^3$ term has coefficients of polynomial growth. For each
$l\ge0$ the rational function $[u^l]Q_*^{-2}$ has pole order at
most $l+2$ at $r$, giving coefficients
$O_l(\varphi^m(m+1)^{l+1})$. Multiply
$$
 F_*-F^\circ=(T-T^\circ)Q_*^{-2}.
$$
The product with the $u^3$ term contributes
$O_d(\varphi^m(m+1)^{d-2})$ at $u^d z^m$. For a term $u^a$ of
$T-T^\circ$ with $a\ge4$, the convolution has polynomial exponent
$(a-4)+(d-a+1)+1=d-2$. There are finitely many terms at each fixed
$d$. This proves
$$
 [z^m]z^j(F_{*,d}-[u^d]F^\circ)
  =O_d(\varphi^m(m+1)^{d-2}).
\tag{10}
$$

Finally, up to pole order at most $d-1$ at $r$, the coefficient
$z^j[u^d]F^\circ$ for $d\ge1$ is
$$
 \frac{z^j A_1^d}{Q^{d+1}}
 +\frac{(d-1) z^j A_1^{d-2} B_2}{Q^d}.
$$
These are the choices of zero or one quadratic term in the expansion
of the inverse. Use $Q=(1-z/r)(1+rz)$ and $A_1(r)=q\gamma$.
The two leading pole coefficients are $a_d$ and $b_d$ as stated.
Partial fractions and (10) give (2). Combining the leading term
with the [guaranteed sphere count](four-row-growth.md) proves the
last assertion of (1). $\square$

## Reproduction

~~~sh
make check-four-second
~~~

The program constructs the transfer graphs over the integers and
recognizes their components by mutual reachability. It also checks
the polynomial divisions and a consistency condition using the exact
odd second-highest formula. The estimates use no numerical fit or
approximation to an eigenvalue. The [independent audit](../reviews/four-asymptotic.md)
rederives the two graphs and the first three second-order terms.
