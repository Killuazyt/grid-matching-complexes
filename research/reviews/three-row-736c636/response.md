# The 23-page revision

**1 January 2027 UTC.** The [two reports](README.md) concern the
22-page candidate. The following changes preserve the conclusions
of Theorems 1.1, 5.1 and 7.1. The revised PDF has SHA-256
`83810644e43d4f20f8d3b5462f5e5a64d57a9df079e5ab94ae375d10927060f9`.

## Algebra

* In §§4.1 and 4.2 we give the actual horizontal cycles when
  $k\equiv0\bmod3$. The second lift needs the term $-(r_L,0)$
  to cancel the difference of the two fillings. Projecting too
  soon could hide this term. The two lifts also work at $k=0$.
* Theorem 5.1 uses $n\ge1$. The term of degree zero in $x$ still
  describes the formal empty grid.
* Section 7 gives the first-return factors separately. The
  adjustment $a(Y)-a(X)$ makes every step weight have exponent zero
  in $t$ except when arriving at $J_7$. It telescopes to zero
  between two visits to $J_7$. This removes the intermediate Laurent
  monomials visible in the [review calculation](README.md#clarifications).
  The two extra classes in $b_{11,1}-d_{11,1}$ finish at $A_0$.
  See also [the checks of both counts](../three-ranks).
* Section 8 records the two sublevels at length 22 where plain unit
  pivots stop before the matrix is reduced. A failure to find a
  visible unit gives no evidence for torsion.

## Geometry

* Section 6.2 orients the new coordinate from apex to base, before
  the old coordinates. This fixes the sign of the face at the base.
* Section 7 records the exact case of slack one in the dimension
  bound used to compress a map into a wedge. It specifies that the
  two marker constructions realize the asserted types without
  identifying the maps with particular choices of desuspensions.
* In §8.3 the arc collapse is allowed in any component of the
  deletion. This matters already for small branches of the
  deletion tree.

## Scope and sources

In §§1 and 2 we distinguish the dates printed on SCOPE records
from the dates by which the GitHub main branch demonstrably had
the corresponding content. See [the historical snapshots](../../../docs/three-row-audit/public-events.md).
The disproof and least failure were already known.

Section 8 uses the programs at
[6a23b28](https://github.com/Killuazyt/grid-matching-complexes/tree/6a23b28da8c96416367d07d9f34164cbbf156956).
It sketches the [finite bound](../../proofs/finite-columns.md)
and the [two-stage proof of the chain retractions](../../proofs/column-certificate.md).
The [rank calculation](../../proofs/normalized-ranks.md) starts from
the transition rules and terminal ranks. At this pinned revision the
identification with the paper, the calculation of ordinary homology
of the states, and the passage from chains to spaces use written
mathematical arguments. The classification in §§3–6 stands
independently of the additional checks in §8.
