# From labelled chains to spaces

**Search and access date** 31 December 2026 (UTC).

## What the cited theorems supply

In a finite poset of labels, let $X(s)$ contain the basepoint and the
cells with labels at most $s$. The relevant issue is to choose a single
map on each cell that works in every sublevel containing that cell.
A collection of homotopy equivalences chosen separately at every
sublevel need not give such a map.

[Filakovský and Vokřínek, §§3.5 and 3.9, Propositions 3.6 and 3.10](https://arxiv.org/pdf/2104.10152v2#page=9)
describe cellular diagrams of simplicial sets and of chain complexes.
A generator at $s$ contributes a copy at each $u\ge s$ with identity
structure maps on these copies. For the covariant convention here take
their indexing category to be the opposite poset. Their
[pointwise dimension discussion](https://arxiv.org/pdf/2104.10152v2#page=4)
is useful background. Their main algorithm is a different theorem.

The [realization lemma](../research/proofs/homotopy-type.md) is a direct
application of classical results to a labelled CW complex. I found no source stating exactly this combination of
hypotheses.

* Suppose a source model has non-basepoint cells in degrees $d,d+1,d+2$
  with $d\ge2$. Suppose all target sublevels are simply connected, have
  zero reduced homology below $d$, and have $H_d=0$ at every label of
  a source $(d+2)$-cell. A cellular chain map respecting the labels can
  be realized one cell at a time.
* In degree $d$, use Hurewicz on the target $d$-skeleton at the cell's
  own label. In degree $i=d+1,d+2$, the target $(i-1)$-skeleton at that
  label is $(i-2)$-connected. This is where the additional vanishing
  at labels of the highest cells enters. By
  [cellular approximation](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=358),
  the pair of successive target skeleta is $(i-1)$-connected.
  [Hatcher, Theorem 4.32](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=375)
  and [Theorem 4.37](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=380)
  identify the relevant boundary maps in homotopy and homology.
  The prescribed cellular chain of the new cell gives a relative class.
  Its boundary agrees in homotopy with the map on the attaching sphere.
  A collar realizes this agreement exactly. Doing this once at the
  cell's own label makes the extension compatible with all larger labels.
* A sublevel homology isomorphism then gives a sublevel homotopy
  equivalence by the
  [homological Whitehead theorem, Corollary 4.33](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=376).
  In particular the target need not have the same upper bound on its cell
  dimensions as the source.

The [compression lemma, Hatcher 4.6](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=355)
is a related cellwise principle. An alternative formulation for simplicial
diagrams uses the [Dold–Kan correspondence](https://stacks.math.columbia.edu/tag/019G)
and the identification of the reduced free simplicial abelian group unit
with the [Hurewicz map, Wu, (2.3)–(2.5)](https://www.people.brandeis.edu/~syzygy/JieWuSimplicial.pdf#page=113).
For a connected CW complex compare also
[Hatcher, Theorem 4K.6, pp. 483–484](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=492).
The direct relative argument above specifies the cellular chains themselves.

## Why a range condition matters

The spaces $\mathbb{CP}^2$ and $S^2\vee S^4$ have identical
reduced cellular chain complexes. The operation $\mathrm{Sq}^2$ on the
degree-two generator is nonzero only for the former and persists through
suspension. See [Hatcher, §4.L, p. 489](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=498).
Thus an unrestricted chain splitting need not lift even stably.

For a single $(d-1)$-connected CW complex of dimension at most $d+2$,
$d\ge3$, [Méndez, (2.1) and Theorem 2.2](https://arxiv.org/pdf/2006.13724v4#page=3)
states the classification due to Baues in terms of the Whitehead sequence

$$
H_{d+2}\longrightarrow H_d\otimes\mathbb Z/2
\longrightarrow\pi_{d+1}\longrightarrow H_{d+1}\longrightarrow0.
$$

The $H_d\otimes\mathbb Z/2$ term disappears under the additional
vanishing at a highest-cell label. The classification concerns individual
spaces. The relative Hurewicz argument supplies the compatibility across
labels and covers $d=2$. For a related three-degree calculation with
extra cohomology operations see
[Lipshitz and Sarkar, Proposition 4.2](https://arxiv.org/pdf/1204.5776v3#page=34).
[Miller, §§2–3](https://arxiv.org/abs/2505.02772v1) treats filtered spaces
and stable homotopy for persistence. I did not find a matching-complex
splitting theorem in those sources.

## Supplementary search

Searches combined “filtered CW”, “realization”, “chain maps”, “cellular
diagrams”, “stable splitting”, “homotopy type”, “Hurewicz”, “Whitehead”,
“Steenrod” and “matching complexes”. I separately checked the strip
formula against search terms for rational Betti series, Poincaré
polynomials, Cartesian path products, and portions of the two sequences
$163,273,444,717$ and $2,12,44,144,426,1134$.
The [OpenAlex search for matching complexes and grid graphs](https://api.openalex.org/works?search=%22matching%20complex%22%20AND%20%22grid%20graphs%22&per_page=75)
and the [search for line graph, independence complex and grid](https://api.openalex.org/works?search=%22independence%20complex%22%20AND%20%22line%20graph%22%20AND%20%22grid%22&per_page=75)
returned 36 and 37 records respectively at access time.
A recent [December preprint by Bhattacharjee](https://www.alphaxiv.org/abs/2612.algebraic-extremal-combinatorics-conjectures)
also mentions Chauhan and computes invariants for grids. Its grid results
concern cut complexes. I found no independent source giving the same Betti
series or a full ordinary three-row homotopy type. Indexing delays and
unindexed papers remain possible.
