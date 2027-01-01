# Terminal groups in Proposition 4.1

An independent AI reader compared the proof sources for
[the terminal groups](../../proofs/terminal-homology.md) with the
[23-page text](https://github.com/Killuazyt/grid-matching-complexes/tree/d8f3c691700a150c89e9e93c5b793abe48cbf57b/paper).
The [report](report.md) includes a separate integral basis argument
and states the limits of the review. It does not claim an independent
kernel replay or human peer review.

Run `make check-three-terminal-review` at the project root. We repeated
[the code](check_terminal_bases.py) with Python 3.9.6 and 3.12.14.
Both runs passed the 62 tests of $A_k,B_k$ and 466 tests of $C_k$,
including all permitted anchors through $k=30$. Use
`make check-three-tables-lean` for the full proof at every index.
