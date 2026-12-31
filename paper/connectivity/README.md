# Equality in the connectivity bound for matching complexes

[24-page research manuscript](../../output/pdf/line-graph-connectivity.pdf).
Build with `make paper-connectivity` from the repository root.

* [PROVED, internal review] Sections 2–4 address the four questions
  in [Haxell, Narins and Szabó, Part I, §5](../../docs/line-graphs.md).
  Neither the exact equality criterion nor the rounded graph criterion
  uses an enumeration. The proof of the fundamental group implication
  uses just supports of edge loops. Section 5 gives the suspension
  model and the comparison of homotopy types.
* [PROVED, computer-assisted] The integral exponent in Section 4
  uses the enumerations at seven and ten vertices. Sections 6–8
  use the small homotopy types and obstructions. See also
  [the separate degree-two argument](../../research/proofs/second-torsion.md).
  Its only dependency here is the split injection of Proposition 4.3.
  The reduction is proved before any small graph enumeration.
* The test commands in Section 9 are described in
  [the experiment guide](../../experiments/README.md).
  Priority and external review remain open.
