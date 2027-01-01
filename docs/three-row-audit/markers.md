# Earlier uses of facets and the new rank question

Checked on 1 January 2027 UTC. These comparisons concern [the marker
results](../../research/reviews/three-markers), separate from the
[original conjecture](README.md). A lack of a retrieved match is
limited evidence about priority. The proof and review are internal.

## What was available

* [Chauhan, Sharma and Shukla, Conjecture 4.1](https://arxiv.org/pdf/2609.27366v1#page=22)
  asks about the ordinary complex. [SCOPE's earlier computation](https://github.com/SCOPE-Science/SCOPE2026/blob/f1e9bc437de5ae0bdb446ffca08fdf91d76280d7/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13)
  already gives a negative answer. Neither the disproof nor the
  threshold is a new claim here.
* [He, Theorem 1 and equation (1)](https://worldresearchstate.com/research/papers/WRS-P005521/v/1/paper.pdf#page=2)
  gives an infinite integral family for this very grid. The local
  eight-cycle chain agrees with the triangulated square antiprism
  used here. See [orientation check, date and limitations](wrs).
* [Adamaszek, Lemma 2.2](https://arxiv.org/pdf/1109.4914#page=3)
  pairs a dominating transversal with the sphere of an induced
  matching. The [lexicographic proof](https://arxiv.org/pdf/1109.4914#page=4)
  and [Proposition 4.3](https://arxiv.org/pdf/1109.4914#page=6)
  already use one-sided exclusion, unit matrices and simultaneous
  wedge summands. A path on three vertices gives precisely such a
  factor in the line graph. We use more general sphere pieces.
* [Csorba, 2009](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i2r11)
  establishes the suspension associated to inserting three vertices on
  an edge of the conflict graph. Our elementary construction follows
  the embedded sphere and specifies its marked simplex.
* [Gyárfás, Lehel and Tuza, 1988](https://www.renyi.hu/~gyarfas/Cikkek/34_GyarfasLehelTuza_ClumsyPackingOfDominoes.pdf)
  consider how few dominoes a maximal placement can have on a square
  board. [Huntemann, 2021, Theorem 8](https://cs.uwaterloo.ca/journals/JIS/VOL24/Huntemann/hunt2.pdf#page=17)
  counts maximal positions of each composition in an arbitrary rectangle.
  [The connection with facets and maximal matchings](https://arxiv.org/pdf/1909.12419v2#page=4)
  is explicit. For fixed width three the total counts are also in
  [OEIS A288028](https://oeis.org/A288028), including an empirical
  rational function in the length. The first terms at positive
  lengths are $2,5,22,75,264$. Our unrestricted transfer agrees.
  We do not claim a first enumeration.
* The earlier [three-row paper](https://github.com/Killuazyt/grid-matching-complexes/tree/3b40443e5e81594a7e1abd802d9abd016298e7d0/paper)
  supplies the full Betti numbers, the ten-column spheres, and the
  identification of all homology groups. Its Figure 2 is a choice of
  marks on He's layout. Its bounds from concatenation are weaker.

## Scope of the search

We used web and arXiv full-text searches in addition to the [project
bibliography](../three-row-literature.md), the [SCOPE record](README.md)
and the [world research index search](wrs). Search groups included

* `"maximal matchings" "grid graphs" enumeration`, `A288028`,
  `clumsy packings`, `maximal domino placements`, and
  `Counting Domineering Positions`,
* `"maximal matchings" "matching complex" cohomology`, `cross cycles`,
  `dominating transversals`, `maximal simplex cochains` and
  `facet cocycles` in independence complexes,
* `theta graphs matching complexes suspension`, subdivision of an
  edge in independence complexes, and grid strips under both the
  matching and line graph descriptions.

The first search group found prior counting work. The second located
the triangular construction above. The third had many results about
perfect matching complexes, a different family. We did not locate
a previous computation of the cohomology rank of all the facet
functionals in the stated degrees on the three-row strip, or of
their asymptotically sharp leading coefficient. We also found no
previous construction of the complete fourth-diagonal kernel by
placing the three-column cycle among the ten-column factors.
The search does not establish absolute priority or peer validation.
