# A sign obstruction at length 17

**[PROVED]** The reduced Euler characteristic of the matching complex of
$P_3\square P_{17}$ is $-320$. Consequently [Conjecture 4.1 of Chauhan,
Sharma and Shukla](https://arxiv.org/pdf/2609.27366v1#page=22) is **[REFUTED]**.

The [SCOPE half-turn calculation](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md#L72-L85) already
gives this sign obstruction. [Read's 1982 formula](https://doi.org/10.1007/BF02193034)
also specializes to the same series. See the
[historical comparison](../../docs/three-row-literature.md).
The following proof is an independent derivation.

## Proof

Write $m_k$ for the number of matchings with $k$ edges in $G_n$, including
$m_0=1$. Since such a face has dimension $k-1$, put

$$
a_n=(-1)^{n-1}\widetilde\chi(M_n)
    =(-1)^n\sum_{k\geq0}(-1)^k m_k.
$$

The conjectured wedge has $a_n$ equal to its number of spheres. We compute
this integer by sweeping the columns from left to right.

An incoming mask $S$ lists the rows occupied by horizontal edges from the
preceding column. An outgoing mask $T$ records horizontal edges starting in
the present column and ending in the next. They must be disjoint. Charge a
horizontal edge at its start, giving weight $(-1)^{|T|}$. Among the remaining
vertices one can use no vertical edge or exactly one available adjacent pair,
as the two vertical edges share their middle vertex. Including one minus
sign per column, the transfer entry is

$$
A_{T,S}=
\begin{cases}
(-1)^{1+|T|}\big(1-\mathbf1_{\{1,2\}\cap(S\cup T)=\varnothing}
                   -\mathbf1_{\{2,3\}\cap(S\cup T)=\varnothing}\big)
   & S\cap T=\varnothing,\\
0 & \text{otherwise}.
\end{cases}
$$

Start and end at the empty mask. A sequence of masks with its vertical
choices specifies a unique matching and each matching is obtained once.
The sign of its weight is $(-1)^{n+k}$. Hence
$a_n=(A^n)_{\varnothing,\varnothing}$.

Reflection of the three rows leaves the initial vector and the transfer
invariant. Keep the common entry **per mask**, in the order
$\varnothing,1,2,12,13,123$, where $1$ also represents $3$ and $12$ also
represents $23$. In these coordinates the update is

$$
B=\begin{pmatrix}
1&0&-1&-2&-1&-1\\
0&1&1&1&0&0\\
1&2&0&0&1&0\\
-1&-1&0&0&0&0\\
-1&0&-1&0&0&0\\
1&0&0&0&0&0
\end{pmatrix}.
$$

The following integer calculation suffices. Each row is $B$ times the
previous row viewed as a column.

~~~text
 n     ∅       1      2     12     13    123
 0     1       0      0      0      0      0
 1     1       0      1     -1     -1      1
 2     2       0      0     -1     -2      1
 3     5      -1      0     -2     -2      2
 4     9      -3      1     -4     -5      5
 5    16      -6     -2     -6    -10      9
 6    31     -14     -6    -10    -14     16
 7    55     -30    -11    -17    -25     31
 8    94     -58    -30    -25    -44     55
 9   163    -113    -66    -36    -64     94
10   271    -215   -127    -50    -97    163
11   432    -392   -256    -56   -144    271
12   673    -704   -496    -40   -176    432
13   993   -1240   -911     31   -177    673
14  1346   -2120  -1664    247    -82    993
15  1605   -3537  -2976    774    318   1346
16  1369   -5739  -5151   1932   1371   1605
17  -320   -8958  -8738   4370   3782   1369
~~~

In particular $a_{17}=1369+5151-2(1932)-1371-1605=-320$.
As $17-1=16$ is even, this is exactly
$\widetilde\chi(M_{17})$. A wedge of $16$-spheres has nonnegative reduced
Euler characteristic, a contradiction. $\square$

## What follows

The sum of all odd-dimensional rational Betti numbers at length 17 exceeds
the even-dimensional reduced sum by 320. The computation alone locates
neither the nonzero odd groups nor the first failure of the conjecture.
It does not rule out a wedge in multiple dimensions.

A second calculation uses deletion of a vertex. For every finite graph and
vertex $v$, a matching either misses $v$ or pairs it with one neighbor $w$.
Thus $Z_G(t)=Z_{G-v}(t)+t\sum_{w\sim v} Z_{G-\{v,w\}}(t)$.
[The independent verifier](../../experiments/verification/deletion.py)
computes all coefficients using this identity and no column masks.

[FORMALIZED] The [Lean proof](../../formalization/lean) verifies the signed
enumeration from endpoint choices, including the empty matching, exact
integer reduction to six states and the first negative sign. It uses the
same coordinate order as the hand calculation.

The [full comparison](../../experiments/verification/check_euler.py)
retains the size as an extra coordinate in the transfer before assigning
any signs. It compares all 1,261 coefficients from lengths zero through
40 against vertex deletion.
