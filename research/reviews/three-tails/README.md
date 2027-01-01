# Three exterior vertices and a varying image

Internal proofs and AI reviews of 1 January 2027 UTC. Fix the
ordinary matching complex of the open grid $P_3\square P_n$.
On three further vertices fix a path $zx,zy$ or a triangle
$zx,zy,xy$. A board is a subset of the nine possible joins
between column $n$ and these vertices. Its order is inclusion.
The old source is the matching complex with the chosen tail
and **no** joins. We study its actual image in each target.

**[PROVED, internal review]** Every individual target is homotopy
equivalent to a wedge of spheres and mod-three Moore spaces. The
image splits individually. On the entire Boolean lattice, natural
retractions in graded homology exist at every length for the triangle
and precisely through length seven for the path. For both tails a
natural spatial image in the based homotopy category exists precisely
through length seven. Even a natural inclusion alone fails after that.
All torsion is elementary of order three, belongs to the image and
first appears at eight columns. At eight the full boards give

| Tail | Free ranks in degrees 8,9 | Copies of $\mathbb Z/3$ in degree 8 | Old free rank in degree 8 |
|---|---|---:|---:|
| Triangle | 438, 16 | 2 | 180 |
| Path | 484, 10 | 2 | 90 |

For every nonzero abelian coefficient group the smallest number of
fixed tail vertices allowing a failure of graded retraction is two
at length one and from eleven on, four at lengths two through seven
and three at lengths eight through ten. Isolates count. Tail
automorphisms are excluded from this minimum.

## Which results to use

The grid input is [the first paper, revision 3b40443](https://github.com/Killuazyt/grid-matching-complexes/blob/3b40443e5e81594a7e1abd802d9abd016298e7d0/output/pdf/three-row-matching-complexes.pdf),
Propositions 4.1 and 6.2, Lemmas 6.1 and 7.2, §§9 and 11.

1. [Earlier constructions](original/report.md) and the
   [three-vertex argument](original/path.md) give the background.
   [Four-cycle review](square/report.md) also proves the required
   four-vertex obstruction directly in the grid.
2. [Minimum](minimum/report.md), [triangle](minimum/triangle.md) and
   [path](minimum/path-boards.md) contain proofs and tables of all
   ranks by terminal copy. Names of TeX files refer to the first paper.
3. [Second review](second/report.md) gives a verification of the
   comparison map and sharp labelled counts. The two clarifications
   on lines 27 and 62 of the reviewed notes have been applied. In
   particular a two-degree range is per terminal in the triangle
   model. The two particular path branches have no mixed matching
   outside their union of subcomplexes.
4. [Spatial review](spatial/report.md) gives a common complex,
   the intersection criterion for a spatial inclusion, simultaneous
   minimality and changes of category. See also the
   [single-arrow proof](spatial/single-arrow.tex) for varying tails.
5. [The final review](selected/report.md) and the
   [proof for selected path boards](selected/selected-path.tex) give the
   remaining two-colour criterion on arbitrary selected boards.
   It treats the partially filled column even if its centre is
   absent at the pair label. Read together with the spatial proof.
   The TeX fragments use the conventions in the accompanying reports.
6. See [the prior-work comparison](../../../docs/three-row-audit/tails.md).
   The arguments are separate from the Lean verification of the ordinary
   grid. There is no external human peer review or priority certification.

## Calculation

From the repository root use Python 3.9+ with the standard library
and assertions enabled. A board code uses bit $3i+j$ for the join
in row $i$ and tail column $j$, both counted from zero in the orders
top, middle, bottom and $x,y,z$. Internally the proofs use row bits
$1,2,4$. The [calculator](calculator/tails.py) reports simplicial
dimensions. Each triple of numbers is the free rank, count of
order-three factors and free rank of the old image. Its four
decisions concern the selected boards taken **together**.

~~~sh
python3 -B research/reviews/three-tails/calculator/tails.py 8 --all
python3 -B research/reviews/three-tails/calculator/tails.py 8 252 253 254
python3 -B research/reviews/three-tails/calculator/tails.py 24 161 33 35 34 98
make check-three-tails
make check-three-tails-long
make check-three-tails-selected
make check-three-tails-extended
~~~

The first test uses terminal models and raw grid chains, the
four-cycle identities and the signed presentations. The second
checks both tails on every board through length ten, the map on
torsion through eleven and the count of cells at each label. The
third compares the selected-board rule with field equations and
checks the evaluator on all principal ideals at lengths eight and
nine. The last reproduces the longer run in
[selected/direct_run.txt](selected/direct_run.txt), then tests
all boards and the change of tail through length twelve.
The independent grid programs construct cells and unit cancellations
from edges. The calculator reuses the **formula** from
[grid_check.py](second/grid_check.py), whose separate direct calculation
is the check. The test logs record representative runs. Timings depend
on the machine.

[The last raw map check](selected/arrows.py) works on labelled
chains of the grid, including the two sample diagrams at 8, the
connecting maps on two branches at 8 and 9, the torsion comparison
through 11 and the six degree-13 relative counts at 11.
It is included in `make check-three-tails-selected`.
