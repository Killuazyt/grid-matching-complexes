# Cross-check of the search, 1 January 2027 UTC

The [23-page paper](https://github.com/Killuazyt/grid-matching-complexes/tree/d8f3c691700a150c89e9e93c5b793abe48cbf57b/paper)
concerns the matching complex of the open Cartesian grid. The
[previous comparison](README.md) stands. The
[proposed single dimension](https://arxiv.org/pdf/2609.27366v1#page=22)
had already been [disproved at ten](https://github.com/SCOPE-Science/SCOPE2026/blob/f1e9bc437de5ae0bdb446ffca08fdf91d76280d7/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13).
The relevant priority question for Theorem 1.1 is whether someone
previously gave a **valid integral homotopy classification for all
lengths**. The following two checks found no such proof. Neither
establishes priority.

## Would an unfamiliar title or a different construction be missed?

We requested all arXiv export records in any of `math.CO`, `math.AT`,
`math.AC` and `math.GT` submitted from 19 September through 31 December
2026 UTC, with no keywords required by the service. This window
starts four days before [the conjecture](https://arxiv.org/abs/2609.27366v1).
The [15 requests](category-queries.tsv) in seven date intervals
returned all 7,871 entries reported by the service at that time, with
no duplicate arXiv identifiers. We verified offsets, page counts and
category membership. The last returned submission time was 30 December,
18:58:18 UTC. Unannounced work, earlier submissions, later revisions
and papers confined to other categories can be missed.

The [selector](category_audit.py) uses titles, abstracts, comments
and author names. It accepts, for instance, a board term and a matching
term even if the item does not mention topology. It found 178
[distinct items](category-selected.tsv) for title screening, including
the original paper and the perfect-matching paper. The flags overlap.
We inspected plausible results in more detail. Here are the distinctions
that mattered.

| Primary source | Object compared with the ordinary grid matching complex |
|---|---|
| [Integral homology lattices](https://arxiv.org/pdf/2610.22082v1#page=6) | Matching complexes of odd complete graphs and independence complexes on other families, including grid quotients. Induced matching cycles are relevant to the method. The [paper](../../paper/witness.tex) explains the dimension limit for this construction on the line graph of the open grid. |
| [Generalized chessboards](https://arxiv.org/abs/2610.37827) | Three rows of a multiple chessboard complex impose capacities on a board. In the ordinary bipartite representation of the grid, the board has one row per vertex in one colour class and forbidden squares for nonedges. At ten columns both colour classes have size 15. |
| [Perfect matchings](https://arxiv.org/pdf/2611.18058v1#page=1) | Only faces extendible to a perfect matching. For example, our eleven-edge marked facet at ten is maximal with eight uncovered vertices and cannot occur in that complex. |
| [Products of paths and cycles](https://arxiv.org/abs/2611.18495) | Vertex independence on path-cycle products. Ordinary grid matchings require independence in the **line graph**. |
| [Graph minors and matching complexes](https://arxiv.org/abs/2611.27657) | A categorical problem involving graph minors and matching complexes. We found no specialization yielding the graded strip multiplicities. |
| [Fixed-size matchings](https://arxiv.org/abs/2611.39910) | Face enumeration on a square torus. Even the complete list of face numbers would leave the attaching maps to determine. |
| [Simplicial chromatic polynomial](https://arxiv.org/abs/2612.04527) | Chromatic invariants and their categorifications. We found no classification of the open three-row matching spaces. |
| [Total cut complexes](https://arxiv.org/abs/2612.18071) | Complements of fixed-size independent sets on circular and Möbius ladders. |

The [earlier search](queries.tsv) included older submissions, citations
and other indices. This pass also used targeted full-text searches.
We did not read 7,871 full papers.

## Are records missing because an archive entry was moved?

We compared commit subjects with paths at the same [SCOPE
snapshot](https://github.com/SCOPE-Science/SCOPE2026/tree/213b68b61c092f4355816dd0f2f5120641e70332)
used for [the content scan](README.md#archive-check). Among 74,998
reachable commits we extracted 42,683 distinct tokens of the form
`--` followed by twelve lowercase hexadecimal characters with no
further hexadecimal character. All 42,683 appeared in paths of a
`RESULT.md` or `FAILED_ATTEMPT.md` at that snapshot. Looking only
for tokens immediately followed by a slash would miss 40 of them.
They occur inside longer names under `failed-attempts` with withdrawal
markers. We also screened 51 distinct commit subjects selected for
their graph, topology and grid terminology.

The identifier check concerns the coverage of paths. It says nothing
about earlier contents at surviving paths, commits with no such
identifier or unrecovered branches. The [evidence of prior public
access](public-events.md) uses specific historical commits and public
events. In particular, the negative answer does not depend on this
count of identifiers.

## Reproduction

Use Python 3.9 or newer with assertions enabled in the directory of
this file. Set `out` to a new directory outside the project. The
[arXiv API](https://info.arxiv.org/help/api/tou.html) requests use one
connection at a time with a delay of over four seconds. Avoid running
other API clients concurrently.

~~~sh
python3 category_audit.py "$out" --download --titles
python3 category_audit.py "$out" --compare
python3 subject_audit.py "$scope" --subjects
~~~

The second command compares SHA-256 digests of ordered version
identifiers on each page, using one LF after every identifier. arXiv
can replace a version or add entries. Such changes can cause the
comparison to fail even when the original query is repeated. We
publish the selectors, request ledger and selected identifiers. We
omit third-party abstracts and downloaded PDFs.

Use a full-history clone for `scope`. If the working copy used for
[the content scan](README.md#archive-check) has shallow history, pass
`--history` with a separate full-history clone containing the same
revision. Only commit objects are needed there. The two scans on
the captured data gave identical results on Python 3.9.6 and 3.12.14.

## 中文摘要

补查覆盖四个 arXiv 分类在指定时段返回的 7,871 条元数据，筛出 178 条候选并核对相近工作。另核对了 SCOPE 的提交标题和归档路径。两项补查均未找到更早的全长度同伦分类证明。SCOPE 对原猜想已有明确反例，这与全长度分类的原创性是两个问题。
