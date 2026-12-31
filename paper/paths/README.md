# Sphere retracts in planar matching complexes

This [manuscript](../../output/pdf/planar-path-spheres.pdf) is an AI-assisted research draft without external peer review. It treats prescribed inclusions into the ordinary matching complex of a finite simple graph. A path partition consists of disjoint three-vertex paths covering all but at most one vertex.

## Results

- Theorems 1.1 and 1.2 give a retraction for every path partition of a planar graph and one stable map taking all its path classes to Eisenstein units. The proof uses the same nullhomotopy for both routes in Lemma 5.2.
- Theorem 1.3 replaces some of the paths by one cycle of length divisible by three. The resulting wedge of two spheres is a stable retract. Its inclusion admits an actual retraction except for the pentagonal bipyramid. The torus obstruction there is due to [Zihuan Xu](https://doi.org/10.5281/zenodo.23437631).
- Theorem 10.1 allows additional cycles of length two modulo three, assuming planarity only after deleting the endpoints of one selected edge on each of these cycles.
- Theorem 11.1 gives a common pair of bottom sphere summands for a rectangle and either straight cylinder, except at orders four and eight where the open rank is one. For each closing separately the splitting respects the inclusion of the open complex. A side of length two is never made periodic.
- Theorem 12.1 gives a single diagram splitting over all subsets of the straight closing edges in one fixed direction. The open rectangle and the full cylinder are its two extreme objects.
- Corollary 11.2 identifies both bottom generators of the straight four-row cylinder of circumference one modulo three. The geometric construction is independent of the separate integral rank calculation.
- Theorem 13.1 closes exactly the even rows of a $(4k+1)\times4$ rectangle. It gives depth $5k$ and at least $2^k$ simultaneous sphere summands of that dimension, strictly below the common ones supplied by Theorem 12.1.

The statements concern the indicated subcomplexes. The remaining homology can contain torsion. No simultaneous claim for closing both directions is made.

## Build

Run the following in this source directory.

```sh
tectonic main.tex
```

The build was tested with Tectonic 0.17.0. The three figures are drawn in TikZ and the bibliography is included.

## Verification

The stable map and the cycle argument require no search. For the relative seven-vertex collapse calculation, the smallest products and the exceptional partial closings, run the following with Python 3.9 or later in this directory.

```sh
python3 check_seven.py
python3 check_small_grids.py
```

Both programs use only the standard library. The first verifies all 409 subgraph occurrences in the four hosts of Proposition 9.1. Its input classification is Xu's Lemma 4.1. The second counts faces in the rectangles and cylinders with four, six and eight vertices. It also verifies the ten connectivity bounds needed for the partial closings of sizes 2 by 4, 2 by 5 and 4 by 4.

The grid application uses the connectivity theorem in [The depth of grid matching complexes](https://github.com/Killuazyt/grid-matching-complexes/blob/main/output/pdf/depth-of-grid-matching-complexes.pdf). For the independent rank calculation used at the end of Corollary 11.2, run the following from the root of the [project repository](https://github.com/Killuazyt/grid-matching-complexes) with its certificate and verification modules.

```sh
python3 experiments/verification/check_four_row_cyclic_bottom.py
```

The rank calculation treats all 24 permutations, using only the identity permutation for the corollary. The [proof and certificate description](https://github.com/Killuazyt/grid-matching-complexes/blob/main/research/proofs/four-row-cyclic-bottom.md) specify the input. The PDF build is separate from all computations.

Run `make check-paths` for both checks and the ranks at the first two [alternating examples](../../research/proofs/alternating-rows.md). Use `make paper-paths` for the repository build.
