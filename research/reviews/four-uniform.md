# Internal audit of the four-row uniform and denominator arguments

The first review identified one sign error in the comparison for
extracting an exterior product. The revised [uniform proof](../proofs/four-row-uniform.md)
corrects it. The audit found no further gap there or in the
[denominator proof](../proofs/four-row-denominator.md). A separate
[conditional result](../proofs/four-row-torsion-propagation.md)
strengthens the bound on primary multiplicities.

## Checks of the uniform argument

* If $r$ is the size in $U$, a cycle of the comparison source gives
  the inclusion with sign $(-1)^{r(r-1)/2}$. For a cocycle $w$ the
  equation is $w_{u,dx}=(-1)^{r+1}\sum_v d_{u,v}w_{vx}$. The
  projection therefore has sign $(-1)^{r(r+1)/2}$. The previous
  choice for the projection gave an anticommuting map. Both signs
  are positive at the marker of size zero, so this correction
  preserves the actual extraction matrices and pivots.
* The two cone comparisons commute with gluing by graded permutations.
  After reduction in the corner labels, the two-edge composite on
  homology is the desired product comparison up to sign. The diagonal
  differential does not alter either individual edge on the
  subquotient. The 18-generator state has its sole full-label cell
  in size three with nonzero boundary. Its absence of a label
  decrease raising size by one verifies the exceptional off-diagonal
  zero in the triangular splitting at width twelve.
* Each exact pure stop exists at the claimed horizontal length.
  In particular the two- and four-column stops at $J$ are simultaneous,
  even though some other stops with the effective length convention
  can require one more column. The cube fiber has a checked
  square-zero differential, and its contribution uses its original
  shift in the exact-sequence upper bound.
* The comparison at distances zero and two from the $J$ block
  respectively covers the counts $(13,8)$ and $(21,13)$ of exact and
  crossing endings. The intervals at distance three from a $D$ block
  and two from an $E$ block each consume twelve columns with shift
  eighteen. The following ten-column buffer allows the last root
  expansion in every case. In a pure run the relevant positions
  modulo 61 recur within 120, 240 and 120 columns for $J,D,E$,
  respectively, even allowing both step sizes at $J$. This is also
  a direct check that trimming forty at each end of a run of
  length 400 leaves a required position.
* If $p$ edges have positive loss, the total consumed length is at
  most $1643(p+1)+10p$. This yields the stated uniform coefficient
  $61/1653$ up to the bounded terminal piece. The finite edge
  reduction at fixed deficit needs no field-independent choice of
  reachable subgraph. A common vertex bound and common minimum
  weight suffice.
* Formula (13) is multiplicative by the integral Künneth formula.
  Two same-prime elementary factors contribute in consecutive sizes
  by tensor and Tor, giving the factor $(1+x)^2$ in the product of
  the corresponding tests. The minimum exponent enforces the same
  threshold on both inputs. Taking successive differences and
  raising the target size by one at a time isolates one elementary
  divisor count using only finitely many possibly smaller deficits.

## Checks of the denominator argument

The $C$ row and column are obtained by two-column differences,
including the initial constant terms of the $J,C$ block. The
three designated positions in a period are $0,22,41$. A chosen
subset of complete removed blocks has a unique increasing order
and unique intervening nonnegative ordinary gaps, even if an interval
starts or ends inside another designated block. Their shifts cancel
the changes of endpoint weight exactly. Thus the lifted matrix
geometric series counts inclusion-exclusion once per subset. The
phase lift preserves negative Laurent powers as well, with each
product determining a unique intermediate position. The inverse
at exponent zero has only the exhibited Laurent terms. Higher
inverse coefficients are finite sums of products in the same ring.

After restriction to the row symmetry subspace, the only possible
singular blocks are the displayed three. The parity constraint
forces cost at least two between returns to the same block, and
unit cost forces alternation between the odd and even index sets.
These give all three pole bounds. The rank-one matrix at either
root of $Q$ and the scalar blocks at the unit roots yield the
claimed ratios, including the factor $-4\mathrm i$ before division
by $x^\epsilon$ at $z=-1$. As a separate exact check, the first
three full numerators have remainders modulo $Q$ given by
$(35,5)$, $(-600,1525)$, $(-56125,98875)$ in the basis $1,z$.
They satisfy the leading-limit relation (3). The difference of
threshold counts at deficit $b$ counts multiplicities at $b$ and
$b+2$, so isolating the latter indeed starts with $b=d-2$.

## Reproduction

On macOS with Python 3.12.14 and the standard library, using the
project's certificate files and verification dependencies,
**/usr/bin/time -l** measured the following complete runs.

| Script | Seconds | Peak resident bytes |
|---|---:|---:|
| check_four_row_uniform.py | 4.60 | 196132864 |
| check_four_row_denominator.py | 7.66 | 56246272 |
| four_uniform_extra.py | 0.11 | 24035328 |

The first script confirmed 298 states, 1,161 cells at the largest
state and a 43-column acyclic span. All four comparison ranks
agreed, including the peak comparison of 177,935 generators.
The second verified 192 initial pairs, the zero costs and all
three numerator comparisons. The optional third script accepts
the project root as its only argument. It checks the phase bound,
seven short return multiplicities, eight initial lengths and the
stronger congruences at the roots of $Q$.
