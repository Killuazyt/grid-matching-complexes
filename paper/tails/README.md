# Three exterior vertices on a three-row grid

[Read the 18-page draft](../../output/pdf/three-row-tails.pdf) ·
[Source](main.tex) · [Proofs and reviews](../../research/reviews/three-tails) ·
[Calculator](../../research/reviews/three-tails/calculator/tails.py) ·
[Earlier work](../../docs/three-row-audit/tails.md)

Take a path or a triangle on three vertices and attach it to the final
column of the ordinary grid. A board specifies which of the nine
possible joining edges are present. Each board gives an inclusion
from the complex with no joins. Can we project back to its image
compatibly for **all** boards? Can compatible maps of spaces realize
this image in integral homology?

**[PROVED, internal review]** On the entire board lattice the answers
are as follows. The graded statement holds for any fixed nonzero
abelian coefficient group. Maps of spaces are in the based homotopy
category. Labels are fixed and the arrows are board inclusions.

| Length | Tail | Graded retraction | Spatial image | Spatial retraction |
|---|---|---|---|---|
| 1–7 | Either | Yes | Yes | Yes |
| 8 or more | Triangle | Yes | No | No |
| 8 or more | Path | No | No | No |

There are separate decisions on an arbitrary subset of these boards.
For example the three path boards 252, 253 and 254 at length eight
have a spatial inclusion. They have a graded retraction exactly when
three kills the coefficients. Their spatial retraction fails.

| Pages | Proof |
|---|---|
| 1–4 | [Questions and statements](results.tex), [input from the grid](states.tex) |
| 4–8 | [Compatible chain model](lifts.tex), [integral groups and torsion maps](matrices.tex) |
| 8–10 | [Individual homotopy types](spaces.tex), [spatial criterion](projection.tex) |
| 10–14 | [Path criterion](selection.tex), [minimal obstructions](forks.tex) |
| 14–16 | [Sharp labelled cell counts](labels.tex), [one new tail edge](category.tex) |
| 17–18 | [Verification and limits](checks.tex), [sources](references.tex) |

The [shorter proof of just the minimum](../../research/reviews/three-tails/selected/compact-minimum.tex)
is a TeX fragment using the notation of the first paper and referring
to its Theorems 11.1 and 11.2. The full argument here uses the
[fixed first-paper revision](https://github.com/Killuazyt/grid-matching-complexes/blob/3b40443e5e81594a7e1abd802d9abd016298e7d0/output/pdf/three-row-matching-complexes.pdf).

## Reproduce

Use the project root, Python 3.9+ with assertions enabled and Tectonic
for the final command. Each board uses bit $3i+j$ for row $i$
from the top and column $j$ in the order $x,y,z$, counted from zero.
The path centre is $z$. The calculator outputs simplicial dimensions.
See [the test guide](../../research/reviews/three-tails) for each program.

~~~sh
python3 -B research/reviews/three-tails/calculator/tails.py 8 252 253 254
python3 -B research/reviews/three-tails/calculator/tails.py 8 --all
make check-three-tails check-three-tails-long
make check-three-tails-selected check-three-tails-extended
make paper-tails
~~~

AI-assisted research draft of 1 January 2027. No external human
review or submission. The Lean result used for the ordinary grid
does not formalize the tail calculations or spatial statements.
