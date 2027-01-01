# Maximal matchings and cohomology on a three-row grid

[15-page draft](../../output/pdf/marked-spheres.pdf) ·
[Source](main.tex) · [Proof package](../../research/reviews/three-markers) ·
[Prior results](../../docs/three-row-audit/markers.md)

Read a cycle at a maximal matching. Its coefficient cannot change under
addition of any boundary. How much of the homology can we recover by
collecting all these coefficients? A matching of $n+j$ edges has
dimension $n+j-1$. In the ordinary three-row grid, here are some ranks
for $j=1$ over the integers or any field.

| Columns | Betti number | Rank detected | Rank missed |
|---:|---:|---:|---:|
| 10 | 2 | 2 | 0 |
| 11 | 12 | 12 | 0 |
| 12 | 44 | 44 | 0 |
| 13 | 144 | 140 | 4 |
| 14 | 426 | 374 | 52 |

**[PROVED, internal review]** Theorems 1.1–1.3 compute the first four
rows with $10$ replaced by $10j$, the bottom at all lengths and the
leading term for every fixed excess $j$. At $n=10j+3$ every undetected
integral class is a linear combination of the $(j+1)2^j$ joins in §6.1.
The ratio of rank to the number of tests tends to $(4/9)^j$ as the
number of columns tends to infinity with $j$ fixed.

| Pages | Argument |
|---|---|
| 1–4 | [Statements](results.tex), [local spheres and the obstruction at twelve](factors.tex) |
| 4–7 | [Tables](letters.tex), [separation of markers](terminal.tex) |
| 8–9 | [Relations at the bottom and the sharp constant](states.tex) |
| 9–11 | [The kernel and triangular order](diagonal.tex) |
| 12–13 | [The theta graph and exact thirteen-column input](thirteen.tex) |
| 13–15 | [Signed computations, limits](checks.tex), [sources](references.tex) |

**[COMPUTATIONAL]** The last row and the supplementary calculations in
§8 are finite. The 52 extra coordinates are sums of pairs of cochains.
The seam filtration assumes a triple of horizontal edges at the chosen
cut. No general formula on the next diagonal is inferred.

From the project root use Python 3.9+ with assertions enabled, and
Tectonic for the final command. The first command includes all checks
of the second reader through width thirteen. The second includes all
the rank calculations in `make check-markers-fourteen` and also checks
the whole restricted family at each distance. Allow about 1 GB for
the width-fourteen run. No stored reductions are used.

~~~sh
make check-markers-all
make check-markers-levels
make paper-markers
~~~

The ordinary ranks are an input from the
[first paper](https://github.com/Killuazyt/grid-matching-complexes/blob/3b40443e5e81594a7e1abd802d9abd016298e7d0/output/pdf/three-row-matching-complexes.pdf).
See [the earlier eight-cycle construction](../../docs/three-row-audit/wrs).
The detection theorem is not part of the Lean development.
AI-assisted draft of 1 January 2027, without external human review.
