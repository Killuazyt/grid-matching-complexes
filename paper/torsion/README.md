# Torsion bounds for bounded degree complexes

[35-page manuscript](../../output/pdf/torsion-bounds.pdf) · [Main source](main.tex) · [Sources and search](../../docs/universality.md)

The paper studies the least integer killing integral torsion across
all graphs and the opposite problem of finding the smallest degree
in which a graph can have any torsion. It includes our answers to
[Ai, Ramos and Shi, Question 8.1](https://arxiv.org/pdf/2611.27657v2#page=25).
There has been no external review.

| Pages | Result | Source |
|---|---|---|
| 1–2 | Scope of the capacity and graph conventions | [Introduction](introduction.tex) |
| 3–5 | Effective common integers and the algorithm for the least one | [Ordered maps](upper.tex) |
| 6–7 | Sharp planar orders using a single element | [Realization](lower.tex) |
| 8–14 | First possible torsion, all groups at minimum order with all vertices constrained, classification at the threshold | [Covering resolution](transition.tex) |
| 15–34 | Least integers in degrees one and two, fundamental groups, obstructions and splittings | [Low degrees](low.tex) |
| 34–35 | Verification, limitations and related results | [Checks](discussion.tex), [references](references.tex) |

Use `make paper-torsion` from the root with Tectonic 0.17.0.
Parts I and II are [PROVED, internal review] with supplementary
tests in `make check-capacity`. The realization uses only Sections
1–4 of the [simultaneous construction](../../research/proofs/simultaneous.md).
Part III is [PROVED, computer-assisted]. See the
[reproduction notes](../../experiments/README.md) for `make check-second`,
`make check-cores` and `make check-second-full`. The last target
includes a separate computation and takes considerably longer.
