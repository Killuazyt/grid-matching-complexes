# Homotopy summands in matching complexes of planar and regular graphs

[39-page manuscript](../../output/pdf/planar-and-regular-matching-complexes.pdf) · [Main source](main.tex) · [Literature](../../docs/universality.md) · [Internal review](../../research/reviews/pentagon-girth.md)

An eight-vertex graph converts independent sets to disjoint edges.
The decomposition gives a suspended copy of any finite complex
with a vertex as a homotopy wedge summand. The suspension count
and the complementary space depend on the input.

| Pages | Subject | Sources |
|---|---|---|
| 1–9 | Graph operations, the local diagram and its splitting | [Rules](rules.tex), [pentagon](pentagon.tex), [consequence](transfer.tex) |
| 10–17 | A given group, all small groups in one graph, links of grid faces | [Sizes](size.tex), [wall](wall.tex), [links](links.tex) |
| 18–30 | Prescribed order and suspension in two classes of Hamiltonian graphs | [Planar](cubic.tex), [logarithmic girth](girth.tex) |
| 31–38 | The smallest planar graph and regular examples | [Reduction](minimal.tex), [exhaustive lists](census.tex) |
| 38–39 | Checks, open directions and sources | [Checks](checks.tex), [references](references.tex) |

Parts I–III are [PROVED, internal review]. The checks in
`make check-pentagon check-hosts check-high-girth` are supplementary.
The quantitative upper bound on a common annihilator uses only
Theorem 2.1 of the [torsion manuscript](../torsion). That bound
is independent of all the constructions here.

Part IV is [PROVED, computer-assisted]. Run `make check-planar check-quartic`
on the individual examples. Reproduction of the minimality claim uses
plantri 5.8, the [manifest](../../experiments/results/planar-census.json)
and [the census commands](../../research/proofs/planar-census.md#4-reproduction).
The finite inputs are graph records, with possible repetitions.

Build with `make paper-universality` from the root using Tectonic
0.17.0. All four figures are drawn from the data in the manuscript.
The paper is an AI-assisted draft without external peer review.
