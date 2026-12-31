# The depth of grid matching complexes

[PDF](../../output/pdf/depth-of-grid-matching-complexes.pdf) ·
[LaTeX source](main.tex) · [Bibliography](references.bib) ·
[Review](../../research/reviews/depth.md)

Research draft of 31 December 2026. Sections 1–5 prove the sharp
depth for rectangles, cylinders and tori by hand. Section 6 uses a
finite calculation for some higher-dimensional boxes. The figures
are drawn in [TikZ](figures.tex). No external review or submission
has taken place.

| Pages | Contents |
|---|---|
| 1–2 | Definitions, previous work and the decision tree lemma |
| 3–5 | The monotone choice of directions and the four turns |
| 6–7 | Nonvanishing after completion, including products of paths |
| 8–9 | Link estimates for prescribed first layers and an arbitrary number of columns |
| 10 | Reproducibility, limitations and references |

From the root of the repository, `make paper-depth` builds the PDF
with Tectonic 0.17.0. The default timestamp is noon UTC on the
draft date. `make check-grids` tests the block constructions and
`make check-depth` checks the finite inequalities. For the independent
implementation and details see the [guide](../../experiments/README.md).
