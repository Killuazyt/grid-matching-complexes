# Top ranks for odd four-row strips

**[PROVED, computer-assisted]** Let $X_n=M(P_4\square P_n)$
and $a_m=\operatorname{rank}\widetilde H_{3m}(X_{2m+1};\mathbb Z)$.
The [support theorem](four-row-support.md) places this group at the
top. We have

$$
\sum_{m\ge0}a_m z^m =
\frac{1+7z+21z^2+64z^3+60z^4+11z^5-2z^6}
     {(1-z^2)(1-z-z^2)^2}.
\tag{1}
$$

The same dimensions hold over every field. In particular the homology
one dimension below the top is torsion-free. Together with
[the even-length theorem](four-row-top.md), this gives the top rank and
torsion-freeness in the two highest dimensions for every four-row strip.

We use the patterns $a,b$ and cycles $z_2,z_4$ of the even-length
proof, and the size grading, labelled integral chains, transfer $T$ and
cubes $K_S$ of [the bottom-rank proof](four-row-bottom.md). The letter
$a$ without a subscript denotes the pattern, distinct from the ranks
$a_m$. All statements of support and rank below hold over every field.

## 1. Removing the patterns at both ends

Write $Y_n$ for the subcomplex obtained by forbidding $a,b$ at the left,
and $Z_n$ for the subcomplex also forbidding their reflections at the
right. For $n\ge8$ the first and last four columns are disjoint. Hence
the direct sum splitting at one end in the even-length proof respects
the restrictions on the other. The homology size polynomial of $Z_n$
is obtained from the ordinary polynomials $P_j$ by applying twice the
operation

$$
P_n\longmapsto P_n-t^3P_{n-2}-t^6P_{n-4}.
$$

Indeed the quotient maps and chain sections at a given end use only
patterns and cycles on its own four columns. In particular at $n=2m+1$
with $m\ge4$, the rank at size $3m+1$ in $Z_n$ is

$$
c_m=a_m-2a_{m-1}-a_{m-2}+2a_{m-3}+a_{m-4}.
\tag{2}
$$

We will show that $c_4=82$ and $c_m=81-(-1)^m$ for $m\ge5$.

For a general labelled complex $C$ and $r\ge4$, let $R_r(C)$ denote
$T^r C$ with the rightmost two patterns forbidden, forgetting labels
at the end. More precisely, add all fresh edges by cones, retaining
only terms whose fresh edge set avoids both patterns. Thus $R_r$ is
defined before any unit cancellations in the last four columns.
This operation preserves labelled chain homotopy equivalences and
graded-split exact sequences. For each fixed set of fresh edges,
the permitted old generators form the subcomplex avoiding the
incoming endpoints it uses. A map or homotopy restricts to each such
subcomplex and lifts just as for ordinary edge cones. Omitting the
forbidden fresh sets respects these lifts and the differential.
For $r\ge5$ one has $R_r(C)=R_{r-1}(TC)$ up to the natural identification.

There is an unlabelled chain splitting, with the usual suspension signs,

$$
T^r C\cong R_r(C)\oplus (T^{r-2}C)[3]\oplus (T^{r-4}C)[6].
\tag{3}
$$

Here is a verification for arbitrary $C$. Write a generator before
forgetting the final labels as $[F;x]$, where $x$ is a basis element
of $C$ and $F$ is an oriented matching of the fresh edges, including
any edges from the old endpoints into the first fresh column. Such an
edge is allowed exactly when its old endpoint is outside the label of
$x$. Reordering the edges of $F$ changes the sign by the orientation
sign. Putting all fresh edges before $x$ gives

$$
d[F;x]=[dF;x]+(-1)^{|F|}[F;dx].
$$

This follows from the cone formula for adding one edge at a time.
The second term is defined because labels can only decrease in $dx$.

In the quotient by $R_r(C)$ partition the remaining basis according
to the reflected pattern $p$ contained in $F$. The two patterns are
incompatible. If $p$ uses the last $h=2$ or $4$ columns then $F$
has the unique form $p\cup F'$ where $F'$ uses only the transfer
through column $r-h$. In fact $p$ is maximal inside its block and
covers its whole first column, so a crossing into its block is impossible.
Conversely any allowed $[F';x]$ of $T^{r-h}C$ can be used. When $r=h=4$
this says precisely that $F'$ is empty and $x$ is arbitrary, even if
its label is nonempty. Orient $p$ first. Every term deleting an edge
of $p$ vanishes in the quotient. The other terms give the differential
of $[F';x]$ multiplied by $(-1)^{|p|}$, including the term from $dx$.

Send $[F';x]$ to the signed sum $[z_h*F';x]$, using the reflected
cycle with coefficient $+1$ on $p$. Its edges are internal to the
last block and do not touch $x$ or $F'$. The displayed differential
shows this is a chain map from the shifted complex. The section for
$h=2$ omits the seam edges required by the four-column pattern. The
one for $h=4$ omits the extreme middle vertical of the two-column
pattern. Thus each section projects to the identity in its own
quotient component and to zero in the other. This proves (3) over
$\mathbb Z$ and over any field. There is no condition on the homology
of $C$.

## 2. Improved weights at the right end

Modify the **first** column of an ordinary strip by a word $W$ of the
support proof, and forbid the reflected patterns at the **last** four
columns. For $r\ge5$ any nonzero size $k$ satisfies

$$
2k-3r\le B(W)
$$

where, in the order RR, RD, RP, DR, DD, DP, PR, PD, PP on each pair
of letters,

$$
B=\begin{pmatrix}
-1&-2&0&-2&-2&-1&0&-1&0\\
-2&-3&-1&-3&-3&-2&-1&-2&-1\\
0&-1&0&-1&-2&-1&0&-1&1\\
-2&-2&-1&-3&-3&-2&-1&-2&-1\\
-2&-3&-2&-3&-4&-3&-2&-3&-1\\
-1&-2&-1&-2&-3&-2&-1&-2&0\\
0&-1&0&-1&-2&-1&0&-1&1\\
-1&-2&-1&-2&-3&-1&-1&-2&0\\
0&-1&1&-1&-1&0&1&0&1
\end{pmatrix}.
$$

At $r=5$ check the sizes in the polynomial
$P_5(W)-t^3P_3(W)-t^6P_1(W)$, using the far-end splitting.
For $r\ge6$ cut after column one. Both rules of the support proof
apply unchanged since the forbidden patterns are strictly to the
right of the cut. As there, choose a row and rule adaptively, requiring
both branches to succeed. For a local forest size $q$, total branch
shift $h$ and suffix word $W'$, check
$2(q+h)-3+B(W')\le B(W)$. The checker verifies every word.

For $S$ a row set let $W_S$ have R on $S$ and D on its complement.
We also need the bound at $r=4$ for these deletion words. The reflected
two-column pattern still splits off. Any deleted vertex makes the
reflected four-column pattern impossible. Thus the polynomial to check
is

$$
P_4(W_S)-t^3P_2(W_S)-\mathbf 1_{\{S={\rm all}\}}t^6 .
$$

All these tests use integral edge cones with zero residual differential,
so the bounds are valid in every characteristic.

Apply this to the cubes of the bottom-rank proof. The optional leaf in
each row outside $S$ forces the entering edge, deleting its first-column
endpoint and shifting size by one. The leaf rule applies even at $r=4$
since the leaf and entering edge are absent from the forbidden patterns.
In particular for any $d$ and $r\ge4$,

$$
H_k(R_r(K_S[d]))\ne0\ \Longrightarrow\
2k-3r\le B(W_S)+2(4-|S|+d).
\tag{4}
$$

## 3. Truncating at the upper end

Given $(C,u)$ we seek the homology of $R_r(C)$ on $2k-3r=u$
simultaneously for every $r\ge4$. The upper calculation uses
the cube map directly on $C$. For a direct
sum $K$ of terms $K_S[d]$ with

$$
B(W_S)+2(4-|S|+d)<u,
\tag{5}
$$

take a labelled map $f:C\to K$ and replace $C$ by its mapping fiber
$C'=C\oplus K[-1]$, with differential $(x,y)\mapsto(dx,fx-dy)$.
The graded-split sequence

$$
0\longrightarrow K[-1]\longrightarrow C'\longrightarrow C
\longrightarrow0
$$

remains exact after $R_r$. By (4) the homology of $R_r(K)$ vanishes
in sizes $k,k+1$, whose weights are $u,u+2$. The long exact sequence
therefore gives

$$
H_k(R_r(C'))\cong H_k(R_r(C)).
\tag{6}
$$

The checker takes masks $S=0,\ldots,15$ in sequence. At each mask
it selects every generator of label $S$ and size $d$ satisfying (5),
then constructs $f$ by the coordinate and exterior insertion rule
of the bottom-rank proof. The common routine verifies the full signed
fiber differential, including the map identity, before performing any
cancellations. Everything works over $\mathbb Z$ and over each field
by the same argument.

For output evaluation we need only ordinary $T^r C$ at fixed horizons
$r\le4$. At a positive horizon replace $B(W_S)$ in (5) by each
$2q-3r$ with $q$ in the ordinary support of $P_r(W_S)$, requiring the
strict inequality for **every** such $q$. For empty support the
condition is vacuous. This follows by the same leaf argument for the
ordinary cube and the same exact sequence, now at this single horizon.
We then pass to $TC$, reduce $r$ by one and increase $u$ by three.
At zero horizon forget the labels, cancel integral units and verify
zero remaining differential.

## 4. The finite calculation

The [checker](../../experiments/verification/check_four_row_odd.py)
starts with the labelled chains of $Y_4$. To construct this complex,
give each of the nine tracked edges of $a,b$ an additional distinct
bit. When a block is complete discard generators containing the entire
pattern and then forget its tracked bits. This restriction is a
subcomplex since labels only decrease. The same restriction applies
to all intermediate maps and homotopies, justifying the unit
cancellations made while those bits are retained.

Starting target $u=-1+3\cdot4=11$ accounts for the four columns
already built. Truncate by (5), separate the connected components of
the differential and translate each down by its minimum size $s$,
changing its target to $u-2s$. Reuse only exactly identical target and
signed matrix descriptions. From each state apply $T$, increase the
target by three, and again truncate and split. This advances a strip
with at least five remaining columns. With exactly four remaining,
the output is zero for odd $u$. For even $u$ use (3) to subtract from
the rank of $T^4 C$ the ranks for $T^2 C$ and $C$, each at its own
size satisfying $2k-3r=u$. The shifts in (3) preserve that weight.
These three values are evaluated by the fixed-horizon rule above.

Run from the repository root.

~~~sh
python3 experiments/verification/check_four_row_support.py
python3 experiments/verification/check_four_row_odd.py
~~~

The computed system has $N=47$ states with at most 631 generators per
state. If $v$ counts the initial blocks, $A$ counts transitions and $w$
lists the outputs, put $d_i=vA^i w$. Equations (3) and (6) and direct
sums show that $d_i$ gives the rank in $Z_{8+i}$ at $2k-3(8+i)=-1$,
with zero when $k$ is nonintegral. The checker verifies

$$
(d_0,d_1,\ldots,d_6)=(0,82,0,82,0,80,0).
$$

The columns $A^j(A^4-I)w$ for $j=0,1,2$ have respectively $1,1,0$
nonzero entries. Thus $A^2(A^4-I)w=0$. Multiplication on the left by
$vA^{i-2}$ gives $d_{i+4}=d_i$ for all $i\ge2$.
As $c_m=d_{2m-7}$ for $m\ge4$, this proves the assertion following (2).

Finally the ordinary checker gives
$(a_0,\ldots,a_4)=(1,9,41,160,424)$ over every field. Multiplication
by $(1-z-z^2)^2$ gives coefficients $1,7,22,71,82$ followed by
$82,80,82,80,\ldots$ according to (2). Multiplying by $1-z^2$ gives
(1). Since the top integral group is free and all field dimensions
agree there, the universal coefficient theorem excludes torsion in
the next lower group. $\square$
