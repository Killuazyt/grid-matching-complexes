# The fourth integral homology on fourteen vertices

**[PROVED, computer-assisted]** With $M_n$ the matching complex of the
complete graph $K_n$, we have

$$
\widetilde H_4(M_{14};\mathbb Z)
\cong(\mathbb Z/3)^{2157}\oplus(\mathbb Z/5)^{233}.
$$

The essential additional assertion is that **15 annihilates the group**.
A second [proof by transposition sums](complete-cuts.md) now
gives this annihilation without a finite calculation.
An integral chain certificate verifies this by an exact equality on
labelled simplices. Its verification needs no matrix rank computation.

## Previous results

[Jonsson, *Five-Torsion*, Theorem 1.2](https://arxiv.org/pdf/1203.5650#page=3)
proves the presence of elements of order five. See also
[his 2008 Theorem 4.5](https://arxiv.org/pdf/1203.5641#page=15) for the
statement that the exponent is a multiple of 15.
In [*More Torsion*, Theorem 1(i)](https://arxiv.org/pdf/1203.5658v2#page=3)
and [Theorem 4(ii)](https://arxiv.org/pdf/1203.5658v2#page=6)
Jonsson determines the ranks 233 and 2,157. The caption of
[Table 1](https://arxiv.org/pdf/1203.5658v2#page=5) distinguishes the
proposed group structure from the ranks. See also the text just after
[Theorem 4](https://arxiv.org/pdf/1203.5658v2#page=6). The certificate
below addresses precisely this distinction. These comparisons refer to
the indicated versions. They make no assertion about priority.

A further [literature check](../../docs/complete-graphs.md) found
[Karasuma, Corollary 3.3(2), 25 December 2026](https://zenodo.org/records/25632758/files/odd_torsion_paper.pdf#page=10).
It already gives the elementary 5-primary group and identifies its
representation. The certificate below also rules out all higher
3-powers and all other primes by a single integer identity.

## One integral generating orbit

Graph edges are unordered. Orient matching simplices by ordering their
edges and write $*$ for concatenation of oriented chains on disjoint
vertex sets. On a triple put $\gamma(a,b,c)=ab-bc$. On vertices
$0,1,2,3,4$ write $e_i=\{i,i+1\}$ with subscripts taken modulo five, and
let

$$
 P=\sum_{i=0}^4 [e_i,e_{i+2}],\qquad
 \Gamma=P*\gamma(5,6,7)*\gamma(8,9,10)*\gamma(11,12,13).
$$

The first factor is an oriented pentagon in $M_5$. Each summand is a
matching, with boundary $e_{i+2}-e_i$. The other factors are reduced
zero-cycles. Thus $\Gamma$ is an integral cycle with 40 terms in
dimension four.

**Lemma.** The orbit of $[\Gamma]$ under $S_{14}$ generates
$\widetilde H_4(M_{14};\mathbb Z)$.

**Proof.** [Shareshian and Wachs, Lemma 4.1](https://arxiv.org/pdf/math/0409054#page=18)
give generation by joins of $\widetilde H_1(M_5)$ with
$\widetilde H_2(M_9)$ over all partitions into sets of sizes five and
nine. Their [Lemma 2.5](https://arxiv.org/pdf/math/0409054#page=16)
gives the stated products of triples on the nine vertices.
Both results are integral.

For clarity, $M_5$ is the Petersen graph. The five sides of a pentagon
give an outer cycle in this graph, and the five diagonals give an inner
cycle. The remaining edges are the five spokes matching each side with
the unique disjoint diagonal. Each inner edge lies in a pentagon made
from this edge, the two spokes and the two-edge path in the outer cycle.
Indeed the corresponding outer vertices have distance two, as is seen
by labelling the sides $e_i$. The partner of $e_i$ is the diagonal
$\{i+2,i+4\}$, and adjacent diagonals correspond to indices differing
by one. Use these five cycles to eliminate the coefficients of all
inner edges of an arbitrary integral cycle. The remaining graph consists
of the outer cycle with five leaves. Its cycles are multiples of the
outer cycle. This proves generation over $\mathbb Z$.

Finally every pentagon of $M_5$ comes from a pentagon in $K_5$.
Each graph vertex occurs in at most two of the five edges, since its
occurrences are nonconsecutive on a five-cycle. There are ten occurrences
in all, so every vertex occurs twice. A simple 2-regular graph on five
vertices is a pentagon. Its matching complex is a single five-cycle.
Consequently the required generators are relabellings of $P$ up to
orientation. This proves the lemma. $\square$

The same proof, with any number of triples, gives the corresponding
generating orbit for the bottom homology of $M_{3r+5}$.

## The certificate

**Lemma.** There is an integral size-six chain $X$ with
$\partial X=15\Gamma$.

**Proof by finite certificate.** The
[table](../../experiments/results/k14-filling.csv) specifies $X$.
A row consists of a signed integer, an orbit size for checking, and six
unordered edges whose endpoints are listed consecutively. Orient these
edges by their displayed order, which is lexicographic. Expand by the
following signed permutations on the fourteen vertices.

| Permutation | Multiplier |
|---|---:|
| $(0\,1\,2\,3\,4)$ | $+1$ |
| $(1\,4)(2\,3)$ | $-1$ |
| $(5\,7)$, $(8\,10)$, $(11\,13)$ individually | $-1$ |
| $(5\,8)(6\,9)(7\,10)$ | $-1$ |

For each permutation, multiply by its indicated sign and the sign of
sorting the six resulting edges back into lexicographic order. Sorting
the endpoints within an edge has no effect. Include each reached
matching once, checking that repeated visits prescribe the same
coefficient. Different rows have disjoint orbits.

For each expanded term $(x_0,\dots,x_5)$ of coefficient $a$, add
$(-1)^i a$ to the list with $x_i$ removed. The following finite check
computes all these sums with arbitrary-precision integers.

~~~sh
python3 experiments/verification/check_k14_filling.py
~~~

| Quantity | Count |
|---|---:|
| Nonzero orbit representatives | 1,967 |
| Size-six matchings in $X$ | 288,400 |
| Distinct size-five matchings encountered | 559,760 |
| Nonzero terms after adding incidences | 40 |

The [verifier](../../experiments/verification/check_k14_filling.py)
compares the final dictionary of matchings and signed coefficients
against the displayed definition of $15\Gamma$. They agree exactly.
This proves the integral chain identity. $\square$

## Conclusion

Every relabelling of $15\Gamma$ is also a boundary. By the first lemma,
multiplication by 15 vanishes on the whole group. Since the group is
finitely generated and 15 is square-free, it is a sum of copies of
$\mathbb Z/3$ and $\mathbb Z/5$. Its multiplicities are the dimensions
over the respective fields. Indeed $\widetilde H_3(M_{14};\mathbb Z)=0$
by the [connectivity theorem](https://arxiv.org/pdf/math/0409054#page=3),
so there is no lower-degree Tor term in universal coefficients.
The [finite rank calculation](../lemmas/complete-ranks.md) gives 2,157
and 233 respectively. This proves the theorem. In particular the
exponent is exactly 15. $\square$

## How the certificate was found

The six signed moves generate a group of order $10\cdot 2^3\cdot 2=160$.
They act on $\Gamma$ by the indicated signs. For the search restrict to
chains transforming by this character. Each orbit contributes either a
single signed orbit sum, with coefficients of absolute value one, or
nothing if signs conflict. From a source orbit of size $u$ to a target
orbit of size $v$, compute the signed incidence from one representative
to the target, then multiply by $u/v$. This is double counting the
incidences against the target signs. It gives the coefficient of each
term relative to its prescribed sign.

At sizes five and six there are 3,580 and 4,422 compatible orbits,
respectively. Sparse elimination over the rationals gives a solution
of $\partial Y=\Gamma$ with denominator 15. Pivoting on entries dividing
their entire row keeps the matrix updates integral. Choosing zero for
the free variables and clearing denominators gives the table. The
[regenerator](../../experiments/scripts/find_k14_filling.py) reproduces
it from scratch. Verification uses only the table and the separate
expansion algorithm above. In particular, restricting the search to a
character subspace does not require dividing by 160 in any homology group.
