# Independent calculation on the face poset

**[COMPUTATIONAL]** The [second verifier](../../experiments/verification/check_morse.py)
does not build the labelled strip complex. It works directly with the edges
of the grid (with or without the three leaves). Its output is
[recorded here](../../experiments/results/morse.txt). The argument below
explains why this is an independent integral check of the
[finite lemma](strip-chains.md) through length 10, including the pair.

## Matching

Order grid vertices by column, then row. Leaves follow in row order.
Sort edge endpoint pairs lexicographically and make a conflict graph whose
vertices are the edges, with adjacency for nonempty intersection.
Matchings are independent sets of this graph.

In a recursive branch certain vertices are already fixed. Among the remaining
allowed vertices choose $v$ of minimum induced degree, breaking ties by
index. List its neighbors $w_1,\ldots,w_k$ in decreasing induced degree
and then increasing index. Pair faces meeting none of these neighbors by
toggling $v$. Partition the rest by their first included neighbor $w_i$.
Fix that vertex, remove its closed neighborhood and the earlier $w_j$, and
recurse. With no available vertex the remaining face is critical.

In the relative calculation discard ordinary faces. Before the recursion,
partition by the first pendant edge present in the order middle, top,
bottom. Fix it and exclude conflicting and earlier edges. Use the full
ordering of edges for **all** orientation signs, including the forced ones.

Direct unmatched incidences down and paired incidences up. Within the
partition, deleting a vertex can move a face only to a later branch
(put the no-neighbor part last). Paired steps stay in a branch. In the
no-neighbor part a paired step adds $v$ and no step removes it. A directed
cycle is impossible there and the recursive parts are acyclic by induction.
The initial relative partition satisfies the same argument.

## Signed boundary on the critical faces

Pass to the quotient by all paired upper faces and their boundaries.
This is a chain homotopy equivalence. Indeed the matrix of boundaries of
upper faces on their paired lower faces is triangular up to ordering with
unit diagonal entries up to sign, by acyclicity. The removed subcomplex
is a direct sum of elementary two-term complexes in the basis of all upper
faces and their boundaries, and the remaining graded quotient is free on
the critical faces. Alternatively, projecting to the quotient immediately
gives the homology isomorphism by exactness.

A paired upper face projects to zero and a critical face to itself. For a
lower face $f$ paired with $g=f\cup\{v\}$ replace $f$ by

$$
-[g:f]\sum_{u\in g,\ u\ne v}
[g:g\setminus\{u\}]\,\operatorname{proj}(g\setminus\{u\}),
$$

where brackets denote signed incidence. This recurrence terminates by the
same acyclic orientation. Projecting the ordinary boundary of each critical
face gives the quotient differential. All the examples below have critical
faces only in one size or two consecutive sizes. Column operations at unit
entries suffice to certify a diagonal block of ones and a zero remainder.
The program halts with an error if these tests fail.

| Case | Lower size | Lower count | Higher count | Nonzeros | Unit pivots |
|---|---:|---:|---:|---:|---:|
| $M_8$ | 8 | 95 | 1 | 6 | 1 |
| $M_9$ | 9 | 169 | 6 | 39 | 6 |
| $M_{10}$ | 10 | 294 | 23 | 142 | 21 |
| $E_{10}$ | 11 | 321 | 1 | 6 | 1 |
| $(E_{10},M_{10})$ | 11 | 612 | 21 | 243 | 21 |

In particular the first new group has rank $23-21=2$. The relative group
in dimension 11 vanishes since its size-12 boundary has 21 independent
columns. This is the key extra check needed for injection into $E_{10}$.

Run `python3 experiments/verification/check_morse.py` from the repository
root. No package installation is needed. The projection cache is bounded.
