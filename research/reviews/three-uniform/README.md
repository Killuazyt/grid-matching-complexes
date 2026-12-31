# Second computation of the integral transition maps

Read the [proof and sign conventions](../../proofs/uniform-columns.md)
and the [independent AI report](report.md). The six [primary files](../../../experiments/verification/three_uniform)
are pinned in the published [manifest](SHA256SUMS). The reviewer worked
separately from the paper reviewers and saw the specified TeX sources
and the proposed verifier. The reviewer used no other project code.

Run both targets from the repository root, with Python 3.9 or newer.

~~~sh
make check-three-uniform
make check-three-uniform-review
~~~

Compare with [our combined output](verified.txt), identical on
Python 3.9.6 and 3.12.14. The first command includes six separate
exceptional states and a finite comparison with the column
construction. The second covers the unbounded indices via five
independent checks. Each file hashes the primary modules before
importing them. The published `vertical.py` drops a trailing blank
line. Appending one newline restores the reviewed file with digest
`820e2d7c5c3c2322e829281b1361407d71836934f654c0869dc7c512e41df972`.
The corresponding digest in the loader and manifest and the paths
in the instructions and loader were updated. Both test runs have also
been repeated with the published files.

| Question | Program |
|---|---|
| Does each arithmetic result represent the claimed series on **all** words? | [Suffix spaces](verify_words.py) |
| Do the generator types, masks and incident coefficients agree with the paper? | [Model comparison](verify_models.py) |
| Do the auxiliary maps implement the claimed fillings and basis choices? | [Witnesses](verify_witnesses.py) |
| Do the two retractions per residue and the vertical inverses hold? | [Retractions](verify_retractions.py) |
| Which deliberately injected errors are detected? | [Negative controls](verify_negative.py) |

Neither check covers the topological realization or desuspension
theorem. For those arguments see the [revision review](../three-row-736c636).
