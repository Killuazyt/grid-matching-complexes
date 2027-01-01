# Realizing the eight levels without a suspension

**[PROVED, internal review]** Two independent AI readers checked a
new geometric proof and the strengthened attachment argument. Both
had the relevant frozen sections. Their reviews concern these arguments
only. The early marker construction, historical credits and subsequent
sections on fixed attachments have their own checks.

* The [topology report](topology/review.md) checks the realization
  lemma on relative chains, the four-column start, propagation through
  cones and the common summand. It includes an alternative proof of
  simple connectivity and an argument for inverting level equivalences.
* The [attachment report](relative/report.md) checks the diagram of
  spaces over exterior graphs, gluing along the faces of new simplices,
  the support of the detector maps, all row masks and the common
  sphere coordinates.

The original [23-page proof](https://github.com/Killuazyt/grid-matching-complexes/tree/d8f3c691700a150c89e9e93c5b793abe48cbf57b/paper)
works after three suspensions, then uses Freudenthal. The present
proof starts at four columns in the actual dimensions. The routes
share the state reductions and the narrow realization lemma.
The proof at four computes a diagram of eight spaces. Knowing their
homotopy types separately would lose the attaching maps.

## Frozen sections

The [manifest](packet/SHA256SUMS) identifies the pre-revision sources.
[The changed files](packet) are exact copies. Take `main.tex`,
`chains.tex` and `states.tex` from `d8f3c69`. The first reader used
the material before `patterns.tex` was added to the packet. The second
reader also used that section. The file `main.tex` supplied notation,
without being a build script for this partial packet. Reviewer line
numbers refer to these snapshots. The typeset text expands the
cofibration argument, basepoint convention and the minimum vertex
counts. We retain the reports as received apart from math delimiters
and whitespace. The Python checks explicitly reject disabled assertions.

## Reproduction

~~~sh
make check-three-four-start
make check-three-raw-inclusions
~~~

The [first program](topology/four_columns.py) constructs the labelled
relative chains directly. It verifies the projection, inclusion and
full labelled homotopy equation on 821 cells, reducing by 397 unit
pairs to 27 cells. It supplies inverse changes of basis identifying
them with the stated five bottom, eighteen middle and four top cells.
It also verifies the small connectivity lists and an independent
Smith calculation for the torsion example. The [output](topology/four_columns.txt)
records the coordinates and all eight homology groups.

The [second program](relative/check_raw.py) starts with all raw grid
matchings and tests the actual kernels in one fixed basis. The tests
use unit pivots over the integers and two separate field calculations.
The parameter triples are length, exterior vertex count and modulus,
where modulus zero means the integers. For a fast check run just

~~~sh
python3 -B research/reviews/three-direct/relative/check_raw.py
~~~

The full target covers all 512 labelled joining patterns at each
length from four to six, and 64 at length seven. After exterior-vertex
permutations these amount to 396 distinct computations per coefficient
ring. Allow several minutes for a full replay. Both checks passed
with Python 3.9.6 and 3.12.14. The first output agreed byte for byte.
The second agreed apart from running times.
