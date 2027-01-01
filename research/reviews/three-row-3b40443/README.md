# A fresh reading of the 54-page manuscript

[Referee report](report.md) · [Exact reviewed source](https://github.com/Killuazyt/grid-matching-complexes/tree/3b40443e5e81594a7e1abd802d9abd016298e7d0/paper) · [Reviewed PDF](https://github.com/Killuazyt/grid-matching-complexes/blob/3b40443e5e81594a7e1abd802d9abd016298e7d0/output/pdf/three-row-matching-complexes.pdf) · [Revised PDF](../../../output/pdf/three-row-matching-complexes.pdf)

1 January 2027 UTC. This is an additional internal AI review, performed
without consulting earlier reports. The reader evaluated the proof
from the paper and did independent computations. No independent human
review has been obtained. Priority was checked separately in the
[source audit](../../../docs/three-row-audit).

## What was checked

The report tracks the two counterexamples, every transition family,
the rank series, the unstable geometric argument and the attachment
claims, including the new cutoff. It distinguishes the finite checks
from the proof for general lengths. In particular the Hurewicz step is
applied on the skeleton of the target at the label of each source cell.
The width hypothesis is a restriction on each individual reduced
source. Agreement of the eight absolute and nineteen strict relative
ranks would not justify that step.

## Response to the two clarifications

1. At the end of [§4](../../../paper/states.tex), we now start explicitly
   with $J_7$. The formula for $T^n J_7$ follows by induction on $n$
   from Proposition 4.1, commutation with shifts and reflection, and
   preservation of labelled equivalences. The conclusion about free
   integral homology is restricted to that input. If one reads the
   former sentence as a claim about every complex admitted in §3,
   the two-term differential $2$ in label 7 disproves it.
2. In the proof following the [pencil lemma](../../../paper/uniform.tex)
   we now name the entire coordinate images $X_1,X_2$. It suffices that
   $I\subseteq X_1\cap X_2$, since the number of generators of a
   finite abelian $p$-group cannot increase in a subgroup. The
   projected crossing columns generate the latter intersection.
   In the example in the report it has order four and $I$ has order
   two. No equality of these two groups is used in a count.

Neither change alters a theorem or its proof dependencies. We also
added a citation to the [separate mixed-dimension question](https://mathdb.com/p/je01aed97bfe/wedge-of-spheres-conjecture-for-matching-complexes-of-3-n-gr)
on page 1. It does not serve as a proof input. See the
[three formulations](../../../docs/three-row-audit/questions.md).

## Reproduction of the manuscript

Use `make paper` with Tectonic 0.17.0. On the project toolchain
the revised 54-page file has SHA-256
`3b4c04516d270c544251b49a98bb3d193b31571468c4409a713ac3be8d5b0a6c`.
Its 67 distinct external links include all 44 specified in the
bibliography. The new link is the MathDB entry. There were no unresolved
labels. Sections 12.1–12.5 retain the tested commands and pinned
inputs listed in the [paper guide](../../../paper/README.md).
The [Lean proof](../../../research/proofs/grid-homology.md) ends with
the integral homology theorem. The geometric step is in the manuscript.

## New computations

Run `make check-three-54` in the repository root, or follow the
[per-module instructions](reproduce.md). The [recorded output](checks.log)
was reproduced byte for byte with CPython 3.9.6 and 3.12.14.
The eight groups include independent unit eliminations in two edge
orders, the all-mask comparisons through fifteen, the $K_7$ torsion
test and the mixed-length calculation. These are checks of the
mathematics at the pinned input.
