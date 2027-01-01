# Reading the Lean tables independently

**[PROVED, computer-assisted, internal review]** A fresh AI reader
worked from the [eight files listed here](SHA256SUMS), offline. The
three sections of the paper are from [the 22-page revision](https://github.com/Killuazyt/grid-matching-complexes/tree/736c636acb95ba02da07dac4b663957585100502/paper).
There was no access to earlier reports or to the table generator.
This review concerns the transcription and interpretation of the
column data for Proposition 4.1. The later Lean files proving the
ordinary matrix equations and the correspondence with a second
specification were outside the review. No external human referee
has checked this material.

* The [report](report.md) identifies the signs, conditions on the
  two marks and interpretation of the sixteen equations. The
  final section proves how to lift the retraction and checks the
  ordinary homology of the states.
* The [reader's program](check_columns.py) checks the decision trees
  on all 375 inputs each, reconstructs the complexes, compares all
  cells and differentials and multiplies the matrices over the integers.
  At the finite bound it visits 126 sizes including the six singletons,
  19,248 ordered pairs, 42,184 cells and 61,253 differential entries.
  These include repetitions. It reaches all 636 distinct layers.
* The [additional negative tests](negative.py) made after the review
  reverse one sign for each of the ten matrix letters, change one
  mask, one degree, the type order, one decision and one pattern,
  and corrupt the separate witness file. Every edit was detected.

From the root of the repository run

~~~sh
make check-three-tables-review
python3 -B research/reviews/three-tables/negative.py
~~~

The programs use Python 3.9+ with the standard library and assertions
enabled. They passed on 3.9.6 and 3.12.14. The separate
[Lean proof](../../proofs/column-certificate.md) uses none of this
reader's code. For a comparison with the signed witness file it is
sufficient to run `make check-three-tables-data`. That regeneration
uses the six singletons from [another reader's construction](../three-cutoff/audit.py).
