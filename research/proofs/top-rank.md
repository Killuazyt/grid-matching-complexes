# The highest rank at multiples of ten

**[PROVED, computer-assisted finite input]** For every $q\ge1$,

$$
\widetilde H_{11q-1}(M_{10q};\mathbb Z)\cong\mathbb Z^{2^q}.
$$

The group one degree lower is torsion-free. Use the notation of the
[six-family support proof](support.md), working over an arbitrary field.
A term at weight equality $10j=n+u_X$ will be called an equality term.

## From the ordinary strip to one outer leaf

The $A$ recurrence at $n=10q$ has only one term that can attain equality,
namely $C_{10q-2}$. In its recurrence only the two copies of $D_{10q-3}$
can attain it. Consequently

$$
[t^q]A_{10q}\le 2[t^q]D_{10q-3}.
$$

The case $q=1$ is in the [finite lemma](../lemmas/strip-chains.md).
For $q\ge2$ set $m=10(q-1)$. Split $D_{m+7}$ after its seventh column.
The pendant at its original bottom left stays in the left block.

## Two ways to split a seam edge

Consider a seam edge $e=vw$ from left to right. Each split replaces it
by local modifications of its endpoints. R means retaining the vertex,
D deleting it, and P attaching a new leaf. The third entry of each triple counts the
extra matching edges charged at this step.

| Split | First branch | Second branch |
|---|---|---|
| 0 | $(R,R,0)$ | $(D,D,1)$ |
| 1 | $(D,P,0)$ | $(P,R,0)$ |

Split 0 is absence/presence. Split 1 first uses the subcomplex where $v$
is not covered by any edge other than $e$. In this part $e$ becomes a leaf
at $w$. In the quotient, $e$ is absent and $v$ must be covered in the
remaining graph. This is computed by attaching a leaf at $v$, by the
coverage rule. In both splits the two homology terms give coefficientwise
upper bounds. They may be split again independently. This works also when
other seam edges remain, since the rule is a statement for one edge of
an arbitrary graph. Each cut endpoint occurs in only one seam edge.

First use split 0 in the bottom row. On its **first** branch use split 0
on the top edge, then split 0 or 1 on the middle edge according to whether
the top choice was first or second. On the bottom edge's **second** branch
use split 1 on the middle edge, then split 0 or 1 on the top edge according
to whether the middle choice was first or second. After the three steps
the two sides are disjoint.

## The eight terminal cases

The left word records the right boundary of the seven-column block with
the original bottom-left pendant. Its polynomial $L$ uses size minus
seven. The right word records the left boundary of the remaining $m$
columns. Let $h$ be the charge from the splits. The last column is the
largest possible value of $10j-(m+7)-3$ in the product
$t^h L(t)Y_m(t)$, using the upper estimate $10j_Y\le m+u_Y$.

| Left | Right $Y$ | $h$ | $L(t)$ | $u_Y$ | Upper estimate |
|---|---|---:|---:|---:|---:|
| RRR | RRR | 0 | $26+t$ | 0 | 0 |
| RDR | RDR | 1 | $18$ | -5 | -5 |
| DDR | DPR | 1 | $5t^{-1}+4$ | -1 | -1 |
| DPR | DRR | 1 | $29$ | -3 | -3 |
| RDD | RPD | 1 | $4t^{-1}+2$ | -1 | -1 |
| DDD | DPD | 2 | $17t^{-1}$ | -6 | -6 |
| DPD | PRD | 1 | $10$ | -1 | -1 |
| PPD | RRD | 1 | $19$ | -3 | -3 |

The small integer computations for $L$ are reproduced in both edge
orders by [check_support.py](../../experiments/verification/check_support.py).
Every group is free, so the table applies over every field. The right
weights follow from the six-family bounds and these identities for
$m\ge10$. In normalized degrees RDR gives $t^{-1}G_{m-1}$ since it
consists of two leaves at the start of the suffix. DPD gives RDR at
length $m-1$ by the leaf rule. RPD and DPR give
$A_{m-1}+I_{m-1}$, while PRD gives $A_{m-1}$ plus DPR at length $m-1$.

Only the first row and only its term $t$ can attain equality. Thus

$$
[t^q] D_{m+7}\le [t^{q-1}] A_m .
$$

Iterating yields the bound $2^q$ over every field. The
[direct summands](propagation.md) give the reverse inequality. The top
integral group is already free by the support theorem. Equality between
its rank and its dimension after computing homology over every prime
field also rules out torsion one degree lower, by universal coefficients.
$\square$
