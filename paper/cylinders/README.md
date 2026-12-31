# Matching complexes of three-row strips and cylinders

[Read the 77-page draft](../../output/pdf/three-row-strips-and-cylinders.pdf) · [Boundary review](../../research/reviews/endpoint-arrows.md) · [Product review](../../research/reviews/cylinder-product.md) · [Range review](../../research/reviews/cylinder-range.md)

An AI-assisted research manuscript of the Grid Matching Complexes Project, dated 31 December 2026. No external peer review has been obtained. The statements for the open boundary with no modifications are inputs from the [companion manuscript](https://github.com/Killuazyt/grid-matching-complexes/tree/main/paper). The present article specifies its inputs in Section 2.

## Building the paper

From the repository root use `make paper-cylinders`. To build in place use the directory containing `main.tex` as the working directory and run

```sh
tectonic main.tex
```

The bibliography is part of the manuscript. All four figures are drawn by TikZ. No external image files, shell escape or BibTeX run is needed. Tectonic 0.17.0 was used for the draft.

## Mathematical scope

* Sections 3–8 treat 41 possible conditions at either end of the strip. The diagram assertion fixes one end and allows the other to vary. The four-column case has six exceptional arrows, treated separately in Section 6.
* Sections 9–13 construct the open-strip multiplication, the cyclic chain models and the geometric mapping cone. For a cylinder of circumference at least ten, the support is exactly the same as for the open strip.
* Sections 14–17 prove uniform rank bounds over all fields, exact ranks near the top and local limit estimates. At circumference twenty, eight of the 48 top sphere summands require an additional pentagon construction.
* Sections 18–19 give the finite computations. They settle the homotopy types through circumference twenty. The full wedge and torsion-freeness questions for all circumferences remain open in this manuscript.

## Supplementary programs

From the root run `make check-cylinders`, `make check-cylinders-review` and optionally `make check-cylinders-long`. The individual commands below assume the working directory [experiments/verification](https://github.com/Killuazyt/grid-matching-complexes/tree/main/experiments/verification). The direct checks import [edge_cones.py](https://github.com/Killuazyt/grid-matching-complexes/blob/main/experiments/scripts/edge_cones.py) from the same checkout. The following commands run the short checks with Python 3.9 or later, using only the standard library.

```sh
python3 -B check_full_boundaries.py
python3 -B crosscheck_full.py
python3 -B check_boundary_support.py
python3 -B check_boundary_ranks.py
python3 -B check_cylinder.py
python3 -B check_cylinder_support.py
python3 -B check_cylinder_top.py
```

To obtain a particular integral rank table, give the length and two mask codes from Section 7. For example

```sh
python3 -B boundary_ranks.py 20 7/0123456 7/0123456
```

The longer checks use Python together with a C++17 compiler on a little-endian host. Clang and GCC with signed 128-bit integer support and a trailing-zero intrinsic are suitable. The driver imports `cylinder_low_matrix.py`, uses `check_cylinder_support.py`, compiles `find_cylinder_pivots.cpp` and `check_cylinder_pivots.cpp`, and uses `check_cylinder_residual.py` and the top test at twenty. It writes temporary files only. Section 18 gives the dimensions, exact arithmetic checks, storage requirements and sample timings.

```sh
python3 -B check_cylinder_low.py
python3 -B check_cylinder_low.py 20
```

The first command covers lengths thirteen through nineteen. The second requires about 1 GB of temporary disk space and used about 2.65 GB of peak resident memory in the reported run. These two commands check only the larger finite homotopy calculations. The all-length results use the local checks.
