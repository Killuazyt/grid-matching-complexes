# Symmetries of three-row grid matching complexes

[Read the 15-page draft](../../output/pdf/three-row-symmetries.pdf) ·
[Source](main.tex) · [Exact calculator](calculate.py) ·
[Internal reviews](../../research/reviews/three-symmetry) ·
[Earlier work](../../docs/three-row-audit/symmetry.md)

**[PROVED, internal review]** Each individual involution on
$X_n=|\mathcal M(P_3\square P_n)|$ has a decomposition up to
equivariant homotopy. The involutions are row reversal ($R=\rho$),
column reversal ($C=\kappa$) and the half-turn ($H=\eta$).
For $n\ge2$ the pieces are pairs of interchanged spheres and
$S^{f+(d-f)\sigma}$, where $\sigma$ is the real sign representation.
The latter are ordinary $d$-spheres with fixed $f$-spheres.
Theorem 1.1 lists multiplicities. At $n=1$ column reversal fixes both
points and the other two actions exchange them.

The ordinary rank, the homotopy type of the fixed set and the alternating
trace together can leave ambiguity in the individual traces. At ten
columns, the example on p. 2 exhibits two such possibilities. The
assembly in §5 selects the grid answer. The $C$-quotient there has
reduced integral homology

$$
 \widetilde H_7=(\mathbb Z/2)^{11},\qquad
 \widetilde H_9=\mathbb Z^{141}\oplus(\mathbb Z/2)^2
$$

and no other groups. All ordinary three-row grids have torsion-free
homology. The quotients do acquire torsion.

| Pages | Result | Source |
|---|---|---|
| 1–3 | Action, sphere multiplicities and the example at ten | [Statements](results.tex) |
| 3–4 | Realizing a fixed basis and correcting integral degrees | [Space-level argument](realize.tex) |
| 5–7 | Eight state types and concentration for every pair | [Input](states.tex), [two halves](centres.tex) |
| 8–11 | Equivariant splitting and the short lengths | [Interchange](geometry.tex), [row reversal](rows.tex) |
| 11–12 | Characters, mixed signs, exact denominators and a four-group obstruction | [Counts](counts.tex) |
| 13–14 | Fixed and quotient homotopy types, torsion thresholds | [Orbit spaces](orbits.tex) |
| 14–15 | Checks, limits and references | [Reproduction](checks.tex), [sources](references.tex) |

## Reproduce

From the repository root use Python 3.9+ with assertions enabled and
the standard library. The command line uses dimensions, including
$-1$ for the augmented homology of an empty fixed space. Internally
the dictionary keys in `calculate` are matching sizes, one greater
than these dimensions. The file works without network access.

~~~sh
python3 -B paper/symmetry/calculate.py 10 24
python3 -B paper/symmetry/calculate.py --action H 5 13 16
make check-three-symmetry
make check-three-actions
make check-three-symmetry-long
make check-three-orbits
make paper-symmetry
~~~

The last target uses Tectonic 0.17.0. See the
[review index](../../research/reviews/three-symmetry) for the scope
of each finite test. The fixed input is the
[first paper at f2c3644](https://github.com/Killuazyt/grid-matching-complexes/blob/f2c3644d5b09a23bc815b37199492f1272580816/output/pdf/three-row-matching-complexes.pdf),
especially Propositions 4.1 and 6.2. The ordinary rank formula has
[a separate proof in Lean](../../research/proofs/grid-homology.md).
No equivariant homotopy equivalence has been checked in Lean.

The three decompositions are separate. At four columns there is
no integral basis permuted up to signs by both mirrors. The joint
rational representation is computed in §7.2. The general joint
integral representation and the all-length space of orbits under
both mirrors are open here. AI-assisted draft of 1 January 2027.
No external human review or submission.
