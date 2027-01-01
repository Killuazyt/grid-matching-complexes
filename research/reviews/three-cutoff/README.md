# Audit of the finite matrix argument

**[PROVED, computer-assisted, internal review]** An AI referee had a
fresh context, the three files below and the revised manuscript.
It received no proof note or weighted-automaton code. The
[report](report.md) gives the mathematical checks needed to use
the finite computation, including why one must keep padded rows
and enlarge the first two index ranges. It also gives obstructions
to lowering two of the abstract bounds. Its scope is Proposition 4.1.

The files are pinned at
[be24814](https://github.com/Killuazyt/grid-matching-complexes/tree/be2481450c7f230caa8b311d0dbaee34c7f77de7).
Manuscript line numbers refer to [736c636](https://github.com/Killuazyt/grid-matching-complexes/tree/736c636acb95ba02da07dac4b663957585100502/paper).

~~~text
825b2e73da7eccc9bd059c45d6d268768325d7f17081ac02da7e91663a6c5126  formalization/lean/MarkedGap.lean
e88ffdd3be9609b5c19ce0655f2316711992b0812fa4ced584cb7adcf56005f2  experiments/verification/three_cutoff/check.py
6a99f328508e5160e75e378d2dc2066dccb08672e869fb39930ae492f24b95a4  experiments/verification/three_cutoff/maps.txt
~~~

Run from the root with Python 3.9 or later.

~~~sh
make check-three-cutoff-review
~~~

The [independent program](audit.py) reads just the table and builds
its own models, interpreting a pattern by enumerating gap lengths.
It checks the original vertical cones in addition to the two stages
of the [finite proof](../../proofs/finite-columns.md). It supplies
explicit retractions for the six exceptional inputs too. Finally it
changes every sign separately in memory and requires rejection.
The replay gave identical results on Python 3.9.6 and 3.12.14.
The original export adapted the default relative path to the
repository layout. A later refactoring for the [Lean table
generator](../../../experiments/verification/three_cutoff/lean_data.py)
exposed the six computed maps through `constant_maps(tag)`. The
standalone command and its results are unchanged. The original script
is preserved in [the audit commit](https://github.com/Killuazyt/grid-matching-complexes/blob/8a0032f8e831601a868c00d06a83b9015d923ece/research/reviews/three-cutoff/audit.py).

The mathematical passage to arbitrary sizes uses the local structure
and second-difference proof. The extra finite checks, including the
sign tests, are intended to expose errors in implementation. They
do not extend the scope of the Lean theorems.
