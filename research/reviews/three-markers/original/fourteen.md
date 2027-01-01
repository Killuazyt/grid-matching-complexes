# Width fourteen and the 52 complementary cocycles

The graph is the ordinary three-row grid of width fourteen. The
critical-face elimination and its integral justification are given in
the last section of thirteen.md. They apply unchanged to this width.
Run `python3 rank374.py` for the rank calculation alone. Run
`python3 extension374.py` to include all 52 extra generators in the
same calculation. Both commands use only the Python standard library.

There are 2,613 critical matchings of cardinality 14 and 1,267 of
cardinality 15. There are no other critical cardinalities. The 2,613
projected coboundaries have 841 unit pivots. Consequently the integral
cohomology group in degree 14 is free of rank 426. The 16,238 distinct
maximal matchings of cardinality 15 supply exactly 374 further unit
pivots. Every row of each family reduces either to zero or to a vector
with an entry of absolute value one. Substituting at that entry leaves
a free complementary quotient. In particular the marker subgroup is a
direct summand, and its rank of 374 holds over every field.

There is a short description of a basis of the quotient of rank 52.
Let $F$ be a 16-edge matching containing horizontal edges $e,f$
in two adjacent rows at the same seam. Require that each of
$F-e,F-f$ have exactly one extension, namely $F$. Then

$$
  [F-e]^*+[F-f]^*
$$

is a cocycle. In the grid order the removed edges have consecutive
indices, which ensures opposite incidence signs. For each of the 52
cocycles below the script verifies disjointness, uniqueness of both
extensions, and consecutiveness of the indices. It then projects the
cocycle and obtains one further unit pivot. In the end all 1,267
critical coordinates have pivots. This supplies 374 individual
maximal cochains and 52 two-term cocycles forming an integral basis
of degree-14 cohomology.

The list `SEEDS` in extension374.py contains fourteen rows. Decode
each character of its first field separately as a base-32 integer
from 0 to 31, in left-to-right column order. Its five bits, from
least to most significant, specify the vertical edges $X,Y$ and
outgoing horizontal edges $A,B,C$, each in top-to-bottom order.
The second field is the one-based seam index and the third field
is the first of two adjacent rows. A final 4 directs one to take
all four images under the two reflections. A final 2 takes the
given row and its top-bottom reflection. Reflected matchings are
oriented anew in increasing edge order. This yields 38 cocycles
on seams 1 and 13, eight on seams 2 and 12, and six on seams 4
and 10. The numbers describe this chosen basis only.

The 52 complementary cochains detect the kernel of evaluation on
maximal matchings. Indeed, the finite free critical chain complex
and the unit pivots of the original coboundary give perfect integral
duality in this degree. The integrally dual basis therefore has
52 elements annihilated by every maximal cochain. This calculation
does not assert that those 52 homology classes are joins along grid
cuts, nor that the 374 detected directions all admit embedded sphere
representatives of any specified combinatorial type.
