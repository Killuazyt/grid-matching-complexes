# Research strategy

## Model and prerequisites

Use [these conventions](definitions.md). The first test needs only
Euler characteristic, invariance under homotopy and enumeration of matchings.
The next stage uses augmented simplicial chains over the integers, elementary
chain contractions, and possibly discrete Morse theory. Keep topology,
integral homology, field computations and scalar counts as distinct levels
of information.

## Routes and acceptance tests

1. **Sign.** Transfer the subset of occupied rows across a cut. Verify the
   first obstruction without code by giving the entire sequence of small
   vectors. Cross-check via the deletion recurrence for matchings on an
   arbitrary graph. Test $n=0,1,2$ and the previously tabulated $n\leq9$.
2. **Long strips.** Compute the scalar recurrence. Seek a multiple of its
   characteristic polynomial with positive coefficients. Such an identity
   could rule out long intervals of one sign. Independently inspect the
   complex roots for an asymptotic result. Replace floating-point root
   guesses by exact certificates before making claims.
3. **First failure.** Carry a chain complex whose basis is labelled by
   occupied boundary rows. Cancel unit pairs only when their labels match.
   Verify that the reduction can be extended over any future columns.
   Compare with direct small boundary matrices, with counts and with the
   source table. An explicit integral contraction, or a cycle and a pairing
   with a cocycle, would certify a first exceptional degree.
4. **Persistence.** Try to multiply an exceptional cycle by cycles in
   additional strips. An inclusion on vertex-disjoint strips need not inject
   on homology once joining edges are allowed. Construct a left inverse, a
   cohomological detector or a relative calculation to control this.
5. **Classification.** Look for a finite family of chain states or a wedge
   decomposition under deletion of the last column. Track induced maps,
   including their signs. If only homology is controlled, keep the
   homotopy-type question separate.

The most promising counterexamples to concentration have a higher homology
group whose parity offsets the bottom group. Torsion could also invalidate
a wedge prediction without changing an Euler characteristic. The project
therefore keeps all arithmetic integral whenever possible.
