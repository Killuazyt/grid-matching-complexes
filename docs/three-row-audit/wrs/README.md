# A prior integral construction at twelve columns

**1 January 2027 UTC.** Further search found a direct overlap missed in
the earlier [source review](../README.md). The [version record](https://worldresearchstate.com/research/papers/WRS-P005521/v/1/)
for Zixuan He, *Higher homology in the ordinary matching complex of a
three-row grid*, WRS-P005521-v1, gives 10 December 2026. See the
[December listing](https://worldresearchstate.com/research/browse/2026-12/130/),
[machine-readable record](https://worldresearchstate.com/research/papers/WRS-P005521/v/1/record.json)
and [original PDF](https://worldresearchstate.com/research/papers/WRS-P005521/v/1/paper.pdf#page=2).
These are publisher-side dates. We have no independent timestamp for
10 December. The SHA-256 of the downloaded four-page PDF matches the record,

~~~text
750d80ee682c67496dd744eb859a4ee564072f9f5ba2b8c2e22d6a592e5e301a
~~~

## Overlap with the mathematical argument

**[PROVED, source checked]** Theorem 1 splits one copy of $\mathbb Z$
off $\widetilde H_{13k-1}(M_{12k};\mathbb Z)$ for every $k\ge1$.
The grid, all-matchings convention and shift by one agree. The proof
works integrally and uses a coefficient-one maximal term of a join.
It predates this project's manuscript according to the dated record.
We make no claim to a first infinite family, a first integral obstruction,
the cycle on the perimeter, or the method of detecting it by a facet.

* The support of (1) on page 2 consists of the eight side triangles and four
  cap triangles of exactly the square antiprism used in our
  [short proof](../../../research/proofs/ten-column-witness.md).
  Propagating the orientation from $024$ recovers **all** twelve signs.
  This is stronger overlap than merely using the same graph.
* The $12$-column layout uses three consecutive perimeters in the top
  two rows and four disjoint three-vertex paths along the bottom.
  Multiplying local coefficients at the chosen faces gives $+1$.
  The uncovered columns, numbered from one here, are
  $\{4,9,12\},\{2,5,8\},\{1,4,7,10\}$ in row order. They give
  no grid edge, even across repetitions. This proves maximality in the
  original graph, including every edge omitted in assembling the cycle.
* **Deduction here.** The joined support is a sphere. Removing its open
  maximal simplex leaves a contractible subcomplex containing the attaching
  boundary. That facet also splits off a sphere in the full complex.
  This topological observation follows from the data. The stated
  conclusion of He's theorem is about homology.
* The ten-column layout and its reflection, their simultaneous use with
  single columns, the full classification and the attachment calculations
  require additional arguments. The first failure already follows from
  CSS and [SCOPE](../public-events.md). Section 3 on page 3 of He's
  preprint explicitly leaves the threshold and full wedge question aside.
  The [perfect matching paper](https://worldresearchstate.com/research/papers/WRS-P005209/v/1/)
  with a similar title uses a different complex.

[Local program](witness.py), from the repository root, no downloads required,

~~~sh
python3 -B docs/three-row-audit/wrs/witness.py
~~~

We checked the orientation output against the PDF. The program also
tests the marked edges and uncovered sets, including a different choice
of faces designed for concatenation with pieces of other lengths.
The comparison of the printed signs is a human-readable step. The program
does not transcribe a PDF or assume its coefficients.

## Search and replay

The [catalogue](https://worldresearchstate.com/research/index.json)
viewed on 1 January ran through 30 December 2026. It held 14,045 works,
14,459 versions and 14,457 versions in the [page directory](https://worldresearchstate.com/research/text/docs.json)
covering 106,000 pages. The two missing versions, WRS-P002045-v1 and
WRS-P002664-v1, concerned prefix excursions and cube stability according
to metadata. We used the published [index specification](https://worldresearchstate.com/research/text/guide.json).

1. [Query script](query.py) screens the catalogue separately and intersects
   page postings for terms about matching, independence, grids, chessboards,
   authors, identifiers, homotopy, homology, torsion and symmetries. The
   expressions and the selection rule are in the script. At least one
   broad clause matched 636 distinct versions. The separate metadata
   pattern hit WRS-P005521 and WRS-P005209.
2. The [focused list](focused.tsv) has 150 versions. [Second pass](inspect_hits.py)
   read the complete searchable text of all 150, normalized whitespace
   and counted five families of expressions. [Results](selected.tsv)
   include the digests of the text files. We examined hits by title
   and context. Twenty-two versions had a nonzero count. Four had a
   phrase matching the complex names. In addition to the two grid papers,
   [WRS-P005535](https://worldresearchstate.com/research/papers/WRS-P005535/v/1/)
   and [WRS-P006250](https://worldresearchstate.com/research/papers/WRS-P006250/v/1/)
   concern multipath complexes. No additional correct all-length
   classification of the ordinary grid emerged from this search.
3. The inputs change with the service. [Digests](inputs.sha256) identify
   the 29 catalogue and index inputs by path relative to
   [the research site](https://worldresearchstate.com/research/).
   Replay with Python 3.9+ and curl, specifying a cache outside the
   repository. A fresh cache fetches the live public data sequentially.
   Reuse only a consistent cache. A changed index calls for a new one.

~~~sh
d=docs/three-row-audit/wrs
cache=$(mktemp -d)
python3 -B "$d/query.py" "$cache"
python3 -B "$d/inspect_hits.py" "$cache"
for f in inputs.sha256 focused.tsv selected.tsv
do
    diff -u "$d/$f" "$cache/$f"
done
~~~

The two local replays using Python 3.9.6 and 3.12.14 reproduced all three
files byte for byte on this snapshot. Text extraction, tokenization, the
second-stage filters and same-page intersection can all miss a related
statement. We did not read 14,459 papers in full. Search results and dates
are evidence of prior work, never a certificate of absolute priority.
