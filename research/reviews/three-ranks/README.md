# Review of the two multiplicity formulas

An independent AI reader received seven files from the first
[revised manuscript](https://github.com/Killuazyt/grid-matching-complexes/tree/736c636acb95ba02da07dac4b663957585100502/paper)
and the [original ThreeRanks.lean](https://github.com/Killuazyt/grid-matching-complexes/blob/fb654aefa91355cb8bb64068694255518decbc05/formalization/lean/ThreeRanks.lean).
It first derived the coefficients by decomposing paths, then compared
the source and Lean statements. The [report](report.md) takes the
transitions in Proposition 4.1 as starting data. It does not review
the separate [all-length signed identity](../../proofs/normalized-ranks.md#comparison-with-the-actual-signed-count)
in `ThreeEulerCheck.lean`.

Run the [independent calculations](check_series.py) and the current
Lean checks from the project root.

~~~sh
make check-three-ranks-review
make check-three-ranks-lean
~~~

The Python program retains both orientations and checks both terminal
rules through length 100. It includes exact polynomial identities,
an independent signed transfer, small matching boundaries, the
three-column link lists and attachment cases. The results agree
on Python 3.9.6 and 3.12.14 with assertions enabled.

Comments in the Lean file now use the precise fourth-order recurrence
and first-delay comparison. Two additional kernel checks after the
review establish the length-eleven example and the exact slack in
the last strict inequality. The proof methods and earlier statements
are unchanged. This is internal AI review.
