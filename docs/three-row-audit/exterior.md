# What the three-row results add

**1 January 2027 UTC.** We separate mathematical implication, direct
overlap and the outcome of the search. The two additional AI readings
concern [boards and attachment maps](boards/report.md) and
[integral homology](integral/report.md). These comparisons extend the
[original review](README.md) and the [study of the common summand](attachments.md).
They are evidence about the literature. They cannot certify priority.

## The question in three rows

* **Earlier disproof.** [Chauhan, Sharma and Shukla, Conjecture 4.1](https://arxiv.org/pdf/2609.27366v1#page=22)
  asks for only one sphere dimension. At $n=10$,
  [SCOPE](https://github.com/SCOPE-Science/SCOPE2026/blob/f1e9bc437de5ae0bdb446ffca08fdf91d76280d7/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13)
  already reports $\widetilde\beta_{10}=2$ over $\mathbb F_2$.
  The cases through nine were available. We reproduced the
  computation, checked its two signed integral lifts and supplied
  [geometric certificates](../../research/proofs/ten-column-witness.md).
  The refutation and the first failure belong to the earlier record.
* **Earlier integral family.** [He, Theorem 1](https://worldresearchstate.com/research/papers/WRS-P005521/v/1/paper.pdf#page=2)
  splits a copy of $\mathbb Z$ in degree $13k-1$ at $12k$ columns.
  His joining argument uses the same oriented local cycle.
  See the [coefficient comparison and search](wrs). In particular
  neither an explicit infinite family nor the local certificate in
  isolation is a basis for claiming priority.
* **Existing problem, proposed solution.** [Goyal, Shukla and Singh,
  Question 20](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25)
  asks for a closed formula for the spheres in the three-row case.
  The journal [records the retraction](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p16).
  The project proves the actual wedge in dimensions
  $n-1,\ldots,n-1+\lfloor n/10\rfloor$ and gives
  [two finite binomial sums](../../research/proofs/finite-multiplicities.md)
  for the individual multiplicities. This answers the counting question
  with the corrected range. It covers only three rows of Conjecture 21
  for arbitrary rectangles.
* **Scope of the originality claim.** We have located no earlier valid
  proof with this full range, these multiplicities and the homotopy
  conclusion. The evidence includes
  [public event dates](public-events.md), [SCOPE records](records.md),
  [catalogue checks](follow-up.md) and
  [comparisons of the earlier attempts](../three-row-literature.md).
  A new source may change that assessment. The proof has internal
  review and [formal verification of the integral homology](../../research/proofs/grid-homology.md).
  The passage to a wedge uses the separate argument in §6. There is no independent
  human review of the manuscript.

## Attachments at the last column

| Issue | What is already available | Remaining contribution of the argument |
|---|---|---|
| A single external vertex | Jonsson's partition theorem gives bottom nonvanishing with one new vertex. [CSS, §3.1.2](https://arxiv.org/pdf/2609.27366v1#page=6) already treat a private leaf on an outer corner. | Determine the map on old classes in a common basis for arbitrary incidence patterns. |
| Private leaves at all three rows | The star-cluster bound and the boundary quotient are general facts. SCOPE had [identified the folded space](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/reflection-folded-matching-complexes-of-graph-strips--7a0d34eef0d9/RESULT.md) and [computed the first five even widths](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/11/01/first-multiple-sphere-reflection-fixed-loci-in-3-times-n-grid-ma--114760a0c3d5/RESULT.md). | Identify the entire inclusion image and a natural splitting. In the unrestricted family two added vertices already attain the sharp image bound. |
| The rook complex of the joining board | The full $3\times4$ torus is classical. [Ziegler, Theorem 0.1](https://edocs.tib.eu/files/e001/246915846.pdf#page=4) treats shapes containing a diamond. [Limonchenko and Yu](https://arxiv.org/pdf/2610.37827v1#page=3) vary capacities on full boards. | Handle arbitrary missing cells in the rank calculation and use the result to classify the grid targets. The board lemma itself follows from the project's earlier [low-dimensional classification](../../paper/torsion/low.tex). |
| Short strips | The same project theorem already gives the exceptional torus with six circles at one column. At two columns the earlier obstruction list gives the wedge conclusion by the reduction in the [board review](boards/report.md). | Give short direct proofs and evaluate the ranks. These proofs avoid dependence on that list. |
| A disjoint exterior graph | Given the bare grid theorem, tensoring a chain splitting with the exterior inclusion suffices. | Handle actual joining edges, including disjoint pairs and triples, and the change of homology under an inclusion of attachments. |
| Integral torsion | [Ai, Ramos and Shi, Theorem 1.6](https://arxiv.org/pdf/2611.27657v2#page=4) provide an annihilator for each fixed homological degree. The [integral review](integral/report.md) gives a second fixed-degree argument using ordered injections. | Keep the attachment pair fixed and allow both the length and the homological degree to grow. Obtain one annihilator and a common explicit denominator for all six groups and their integral elementary divisor multiplicities. |

The image and inverse image operation for the growing kernels over
a field occurs in [Carlsson and de Silva, Definition 3.1](https://arxiv.org/pdf/0812.0197v1#page=10).
The strip-specific checks are the initial inclusions, the exceptional
ends and equality of slopes among residues. Finiteness over a
Noetherian ring and the resulting eventual affine laws are standard.
Here the required two polynomial variables come from explicit
commuting chain maps. Their action also respects the inclusion and
the quotient. This is essential when counting elementary divisors
of the integral map groups.

The comparison in the integral review used a preliminary numerator
bound with additive constant $18$. Expanding the multipliers keeps
the increase over $3aM+4$ at most twelve. The earlier proof gave
$3aM+16$ over $\mathbb Z/p^a$ and $3M+16$ over fields. The
[51-page revision](https://github.com/Killuazyt/grid-matching-complexes/blob/f2c3644d5b09a23bc815b37199492f1272580816/paper/uniform.tex) gives a new proof for
$3M+16$ simultaneously over all these coefficients and for the
integral elementary divisor multiplicities, including those of the
map groups. The [reports](../../research/reviews/three-row-cutoff)
specify which estimates were reviewed at each step. We count exterior matchings including the empty one.

The [54-page revision](../../paper/uniform.tex) lowers the bound to
$\max\{16,15+\lfloor(M-1)/2\rfloor\}$. Besides generic evaluation, it uses
the overlap of the two coefficient images, a quotient on the source
and the precise supports of the exterior deletion maps. See the
[independent check, caveats and tests](../../research/reviews/three-row-interaction).
This is a sufficient inspection length. Optimality for actual
attachments is open.

The same project's earlier [endpoint calculation](../../paper/cylinders/series.tex)
concerns a finite list of restrictions at the two ends. It uses the
same return factor. Its permissible boundary data, denominator
estimate and maps differ from those for an arbitrary fixed graph
attached at one end. We treat all related project manuscripts as
internal work.

## The uniform bound and earlier regularity estimates

[Chardin, Fall and Nagel, Theorem, p. 2](https://arxiv.org/pdf/math/0609018#page=2)
bound regularity in terms of a graded presentation. For example the
case of support dimension two and codimension zero in their part
(ii)' includes the degree of the ambient ring. Over
$(\mathbb Z/p^a)[u,v]$ this degree is $a$, using lengths of the
graded pieces. The estimate alone would retain a dependence on the
coefficient length. Lemma 9.7 directly bounds the beginning of affine
growth of log orders by the number of degree-zero generators, or by
an expression in the relation and generator degrees. The answer
does not involve $a$. The attachment application uses this for
mixed coefficient modules, with a different count on each family of
paths. Lemma 9.8 also selects a single integral minor that controls
torsion in every degree.

Additional searches covered regularity of linearly presented modules
over Artinian local rings, matrix pencils over the integers, integral
polynomial syzygies, torsion and maximal minors, and signed matrices
with large invariant factors. We found no earlier derivation of the
combined fixed-attachment conclusion. We have not established priority
for any of the algebraic lemmas in isolation.
