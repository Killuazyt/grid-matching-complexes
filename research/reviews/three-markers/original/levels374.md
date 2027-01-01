# Optional filtration at width fourteen

The 52 basis vectors in fourteen.md can be classified intrinsically
within a restricted family of two-term cochains. Require that $F$
contain **all three** horizontals through a given seam $i$. Delete
one horizontal or its adjacent neighbor to get the two terms. Each
term must have $F$ as its unique extension. Set
$s=\min(i,14-i)$. For each $s$ take the span in the quotient by
maximal cochains of all such cocycles at distance at most $s$.

| Distance | New cocycles | Cumulative quotient rank |
|---|---:|---:|
| 1 | 11,260 | 38 |
| 2 | 7,656 | 46 |
| 3 | 5,336 | 46 |
| 4 | 3,672 | 52 |

The counts enumerate choices of the seam and the pair of deleted
edges with the ambient matching. The ranks are integral with free
quotients. In particular the third distance adds no new direction,
and the fourth completes the quotient.

For completeness, the three horizontals consume two full columns.
The remaining left and right rectangles have widths $i-1$ and
$13-i$. The remaining parts of $F$ are maximal internally,
since any internal extension would also extend each term. Their
cardinalities sum to 13, and each is at least its width by the
zero-or-one transition costs and the zero initial and terminal
potentials in maximal_count.py. Thus exactly one side has one more
edge than its width. Enumerate these two choices, combine the
matchings, and check both uniqueness conditions. This exhausts the
stated family.

Run `python3 levels374.py` for the optional computation. Each
stage inserts the selected seeds at this distance, and then verifies
that every member of the complete stage reduces to zero. The script
imports the two other width-fourteen scripts. The simpler rank and
basis conclusions do not depend on this filtration.
