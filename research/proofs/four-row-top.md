# Fibonacci ranks at the top of even four-row strips

**[PROVED, computer-assisted]** Let $X_n=M(P_4\square P_n)$.
Write $F_0=0$, $F_1=1$, $F_{m+2}=F_{m+1}+F_m$ for the Fibonacci numbers.
For all $m\ge1$,

$$
\widetilde H_{3m-1}(X_{2m};\mathbb Z)
\cong \mathbb Z^{F_{m+1}}.
$$

The group one dimension lower is torsion-free. There is an explicit
integral basis at the top indexed by compositions of $m$ with parts
$1,2$. Each basis element is a join of two-column and four-column cycles.

Use the edge names and the size grading of
[the support proof](four-row-support.md). The proof below takes two
summands out of the augmented chain complex before estimating the
homology of the remainder.

## 1. Two patterns

Write $z_2$ for the twelve-term cycle of the support proof and put

$$
a=(M_1,L_2,N_2).
$$

The coefficient of $a$ in $z_2$ is $1$. It is a maximal matching of
the two-column block, and it covers the entire second column.

For the second cycle view the $4\times4$ square as two $2\times4$
rectangles stacked vertically. In the two copies of the twelve-term
formula substitute for the digits $0,\ldots,7$ the following lists
respectively, retaining the displayed orientations of the ordered triples.

$$
\begin{array}{cccccccc}
A_1&A_2&A_3&B_1&B_2&B_3&L_1&L_4\\
C_1&C_2&C_3&D_1&D_2&D_3&N_1&N_4
\end{array}
$$

These substitutions are graph isomorphisms of the two-column block onto
the respective rectangles, restricted to the eight edges used. Join
the two resulting cycles to get a cycle in size six. The matching

$$
b=(L_4,N_4,A_1,C_1,B_2,D_2)
$$

arises from the triple $047$ in each factor, and its coefficient is
a unit. Choose the overall sign to make this coefficient $1$ and call
the result $z_4$. The unmatched vertices of $b$ are in rows two and four
of the first column and rows one and three of the third column. They
are independent. Thus $b$ is maximal and covers the entire fourth column.

For $n\ge4$ let $Y_n\subseteq X_n$ consist of the matchings containing
neither $a$ nor $b$ as a subset. The definition also applies when the
last column is modified and $n\ge5$. Write $C$ for augmented chains in
the size grading and $S^r C$ for translation up by $r$ with differential
$(-1)^r d$. There is a direct sum of integral chain complexes

$$
C(X_n)\cong C(Y_n)\oplus S^3C(X_{n-2})\oplus S^6C(X_{n-4}).
\tag{1}
$$

Here $X_0=\{\varnothing\}$, and any modification of the last column
stays on the last column of each term.

Indeed, a matching containing either pattern is that pattern followed
by an arbitrary matching of the remaining columns. This uses maximality
in its block and full coverage of the last column of that block.
The two patterns are incompatible. Modulo $C(Y_n)$, deleting an edge of
a pattern gives zero, and deleting a later edge gives exactly the shifted
differential, orienting the block first. A chain section is given by
joining with $z_2$ or $z_4$. The image of $z_2$ joined with a suffix
avoids $b$ because it omits the seam edges $B_2,D_2$. The image of
$z_4$ joined with a suffix avoids $a$ because it omits $M_1$.
The two diagonal coefficients are $1$. This proves (1).

## 2. A strict bound after five columns

For every field $K$ and $n\ge6$ we claim

$$
\widetilde H_{k-1}(Y_n;K)\ne0\quad\Longrightarrow\quad 2k<3n .
\tag{2}
$$

Cut between columns five and six using Rules 0 and 1 from §1 of the
support proof. The forbidden patterns use only columns one through four.
The proofs of both rules still apply with these patterns forbidden.
In particular when a cone vertex is added or removed at this cut it
does not change either forbidden-pattern condition.

Use $A,B,C,D$ for the four rows in order. The following string gives the
decision tree by preorder, visiting the first branch of a rule before
its second branch. Each entry gives the next row and rule at an internal
node. Stop after four decisions on any path.

~~~text
B0 A0 C0 D0 D0 C0 D0 D1 D0 C0 A0 A1 A1 C0 C1
~~~

A terminal branch has a left word $W$ on column five, a right word $Z$
on column six and total shift $h$. With $W$ acting on the last column of the ordinary $r$-column block, put

$$
P_r(W)=\sum_k \dim_K \widetilde H_{k-1}(M(G_r(W));K)\,t^k.
$$

Reflection exchanges the first and last columns. These polynomials count
homology generators by size.
By (1) the size polynomial of the left remainder is

$$
L(W)=P_5(W)-t^3 P_3(W)-t^6 P_1(W).
$$

The following values hold over every field. For a nonzero term of
size $q$ on the left, the right factor is bounded by $U(Z)$ of the
support proof. The last column lists the maximum of
$2(q+h)-15+U(Z)$, an upper bound on $2k-3n$ for this branch.

| $W$ | $Z$ | $h$ | $L(W)$ | $U(Z)$ | Maximum |
|---|---|---:|---|---:|---:|
| RRRR | RRRR | 0 | $31t^7$ | 0 | -1 |
| RRRD | RRRD | 1 | $8t^6$ | -1 | -2 |
| RRDR | RRDR | 1 | $7t^6$ | -1 | -2 |
| RRDD | RRDD | 2 | $16t^6$ | -2 | -1 |
| DRRR | DRRR | 1 | $8t^6$ | -1 | -2 |
| DRRD | DRRD | 2 | $17t^6$ | -2 | -1 |
| DRDD | DRDP | 2 | $4t^5+5t^6$ | -2 | -1 |
| DRDP | DRDR | 2 | $17t^6$ | -2 | -1 |
| RDRR | RDRR | 1 | $7t^6$ | -1 | -2 |
| DDRR | DDRR | 2 | $16t^6$ | -2 | -1 |
| DDDR | PDDR | 2 | $8t^6$ | -2 | -1 |
| PDDR | RDDR | 2 | $9t^6$ | -2 | -1 |
| DDRD | PDRD | 2 | $4t^5+5t^6$ | -2 | -1 |
| DDDD | PDDD | 3 | $6t^5$ | -2 | -1 |
| PDDD | RDPD | 2 | $14t^6$ | -2 | -1 |
| PDPD | RDRD | 2 | $3t^6$ | -2 | -1 |

The [finite checker](../../experiments/verification/check_four_row_top.py)
computes the three ordinary polynomials for each row in both edge orders
by [integral edge cones](../lemmas/edge-verification.md). Every ordinary
calculation ends with zero residual differential. The checker verifies
the two cochain pairings, the initial ranks, the tree and all sixteen
strict inequalities. The support certificate provides the weights.
A [second calculation](../reviews/four_checker.py) constructs the 16
forbidden-pattern complexes directly and reads the values to be tested
from the table above.

~~~sh
python3 experiments/verification/check_four_row_support.py
python3 experiments/verification/check_four_row_top.py
~~~

This proves (2). In particular the top homology of $Y_{2m}$ vanishes
integrally by the universal coefficient theorem.

## 3. The basis and the recurrence

In sizes $3,6$ the blocks $X_2,X_4$ have respective ranks $1,2$ over
every field by the same finite check. The groups in these sizes are
free by the support proof. For $X_2$ the class of $z_2$ is primitive
by its pairing. For $X_4$, equation (1) and these ranks show that
$z_2*z_2$ and $z_4$ give a basis at the top.

For $m\ge3$, (1) and (2) identify the top group of $X_{2m}$ with the
direct sum of the top groups of $X_{2m-2}$ and $X_{2m-4}$. The sections
prepend $z_2$ and $z_4$. This gives the asserted basis and the Fibonacci
rank by induction. The same ranks hold over all prime fields, so the
universal coefficient theorem excludes torsion in the group one dimension
below the top. $\square$
