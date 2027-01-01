# Independent comparison of the table proof with Proposition 4.1

A separate AI reviewer inspected [the exact seventeen source files](SHA256SUMS)
at [e81b142](https://github.com/Killuazyt/grid-matching-complexes/tree/e81b142637977453a22a7dd371bb87eaf3a50f98).
The review was offline with no access to prior reports, generator,
paper supplements or project code beyond those files. It is an
internal audit. There has been no independent human review.

**Finding.** The [report](report.md) found no mathematical defect in
the eight transition rules. It identified two places where a reader
of that revision still needed written arguments. A wire can omit
the degree and mask only when its endpoint is uniquely identified.
Also the retraction of the horizontal part must extend over the
two cones, with a **minus** sign for the homotopy. The formal
[extension](../../proofs/column-certificate.md#chain-maps-on-the-entire-column)
addresses both issues. The extension was written separately and
was outside this review.

**[COMPUTATIONAL]** Run `make check-three-cones-review` from the root
of the repository. The [program](semantic_check.py) uses only the
standard library and unmodified arrays. Only its two input paths
have been adapted. The independent reconstruction of the full maps
through both verticals recovered 46 transitions and checked all
368 restrictions, including sizes above the matrix cutoffs. An
intentional change to the vertical sign gave a diagonal defect of
$-2$ at $A_0$. The 594 layers encountered cover the actual states.
The other 42 of the 636 checked in the [table audit](../three-tables)
arise from extending the two parameter families to both parities.
All results agreed on Python 3.9.6 and 3.12.14.

To recover the frozen version for checking the digests or line
numbers, export the listed files with `git archive` at the commit
above. The manifest is relative to its root. Later corrections to
the wording of the paper and later versions of the runner can
change their digests.
