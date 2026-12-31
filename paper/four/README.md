# Matching complexes of four-row strips with closing edges

The [manuscript](../../output/pdf/four-row-closures.pdf) treats the inclusion of the open strip into any partial permutation closure, the ranks after closure and order-three Moore space summands. It is an AI-assisted research draft with computer-assisted arguments and no external peer review.

## Reading guide

- Sections 1–6 prove the simultaneous top sphere splitting for every length at least three.
- Sections 7–10 develop the two-end trace formula and coefficient estimates.
- Sections 11–15 determine the first losses and lift the surviving even second group to actual sphere summands.
- Sections 16–18 give the closed ranks for all 208 nonempty seams, including the eventual top formula in even length.
- Sections 19–20 give the two-ended attachment theorem, Moore spaces for sixteen permutations, and the propagation and density of primary cyclic factors.
- Section 21 identifies the inputs and lists the finite verification commands.

## Build

From the repository root run

```sh
make paper-four
```

The build was tested with Tectonic 0.17.0. The four diagrams are drawn in TikZ. All citations and figure sources are included. The project proofs cited as independent inputs are linked in the bibliography.

## Scope

Several rank identities are eventual, with no claim about the least threshold. The conditional statement about the first ordinary occurrence of a primary cyclic factor does not assert that torsion exists on unmodified rectangles. The Moore space construction and the cubic asymptotic in Theorem 20.2 for deficits smaller than the two-thirds power of the half-length are unconditional.

To reproduce the computations, use a checkout of the [project repository](https://github.com/Killuazyt/grid-matching-complexes) with its verification modules and integral pair certificate. Run the commands in Section 21 from the repository root. Building the PDF does not run the verification programs.

Use `make check-four-seams check-four-seams-review` to reproduce
the additional seam calculations and independent tests.
See the [review](../../research/reviews/four-row-closures.md) and
[the sixteen words](../../research/proofs/four-row-moore-growth.md).
