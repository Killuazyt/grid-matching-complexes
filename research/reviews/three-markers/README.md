# How many homology classes can maximal matchings detect?

**[PROVED, internal review and finite certificates]** We work with
the open $3\times n$ grid. At size $n+j$ a maximal matching evaluates
a cycle by reading one coefficient. If $n=10j+r$, their joint kernel
on reduced homology has rank zero for $r=0,1,2$ and rank
$(j+1)2^j$ for $r=3$. At width thirteen this leaves four directions
undetected in a group of rank 144.

For every fixed $j\ge0$, the dimension of the span of the cohomology
classes on all these maximal simplices has leading term

$$
\frac29 \left(\frac{16}{27}\right)^j\frac{n^{4j+2}}{(4j+2)!}.
$$

All statements hold over the integers (rank) and over every field.
At $j=0$ there is also an exact series in the length, including a
description of the relations. The geometry is additional to the
[full-grid classification](../../../paper). The latter supplies the
full Betti numbers in comparisons. No external review is claimed.

## Reading order

1. [Original proof](original/proof.md) gives the library, its order,
   asymptotics with a matching upper bound and the obstruction at
   twelve columns. It also checks the earlier construction in He and
   its use in the first paper. See [the priority record](../../../docs/three-row-audit/wrs).
2. [Larger family and exact rank at the bottom](upgrade.md) changes
   the allowed gap lengths. Keep the two definitions of $A,T$ in
   their respective arguments. The underlying library is the same.
3. [Thirteen columns](original/thirteen.md) includes explicit
   $\Theta(8,8,2)$ factors, an ordered minor with eight prescribed
   pairs and an independent integral Morse reduction.
4. [The fourth diagonal](diagonal.md) gives an argument using
   commuting projections and a stronger argument by a unit determinant.
   [Ordinary and alternative labels](letters.txt) allow one to check
   the end conditions on every piece directly. The rightmost field
   lists marker strings in the same order as the factors in the middle.
5. [Direct order](review/order.md) improves the unit pairing to an
   actual triangular family of marked spheres in every length on the
   fourth diagonal. There are 352 short comparisons after merging
   equal constraints. Run [the verifier](review/check_order.py) to
   reproduce all 140 ordering weights.
6. [Independent scripts](review) use a second edge encoding for
   the geometric tests, reconstruct walks from the raw masks, test
   the boundaries of unions of unit squares at twelve and use a
   separate signed computation at thirteen. These reports and
   scripts are AI-generated internal work, dated 1 January 2027.

## Reproduce

Use Python 3.9 or newer with assertions enabled. No package installation
is required. From the repository root run any of the following.

~~~sh
make check-markers
make check-markers-review
make check-markers-all
~~~

The first checks the finite inputs to the proof. The second repeats
the geometric tests independently, including the fourth-diagonal
families of 700, 2400, 6800 and 17600 pairs. The third runs both
sets and performs two signed reductions at thirteen. The full
reduction uses all 11626 markers. The second verifies an explicit
selection of 140 of them after eliminating all the critical
coboundaries. Both give 381 initial unit pivots followed by 140
more in a group with 525 coordinates.

A finite binary calculation in the search for spheres only selects
supports. The direct exclusions in the final certificate verify the
unit triangular property over the integers. The supplementary
Morse reduction is independent of that selection.

## One more length

The [new paper](../../../paper/markers) assembles the proofs.
The [second reading](review/report.md) covers the geometric arguments
through the fourth diagonal. At fourteen use the
[rank and complementary pivots](original/fourteen.md) and the
[restricted family at each distance](original/levels374.md). Run
`make check-markers-fourteen` or `make check-markers-levels`. Both start
from the actual graph and enumerate all 16238 relevant maximal
matchings. The latter also checks the restricted family. No saved
pivots are required.
