# Response to the three reports on ade4516

**31 December 2026 UTC.** The [initial reports](README.md) refer to the
[original paper](https://github.com/Killuazyt/grid-matching-complexes/tree/ade4516f1cee6a24dbf0e8c1431e78666d61885f/paper).
The entries below describe the first 22-page revision. Its PDF has SHA-256
`573927838ec446b4d296da6250b072a7dd6ed44e0939d41e6f4197e394d3c698`.
The formulas and ranges of Theorems 1.1, 5.1 and 7.1 are unchanged.

## Attribution

We missed an explicit solution to Conjecture 4.1 in the original literature
search. [SCOPE's October computation](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13)
gave the nonzero group over $\mathbb F_2$ in degree ten at the first
length beyond the table of Chauhan, Sharma and Shukla. That is sufficient
for the disproof and, with the earlier cases, the least failure.
The [new abstract and introduction](https://github.com/Killuazyt/grid-matching-complexes/blob/736c636acb95ba02da07dac4b663957585100502/paper/introduction.tex)
credit it directly. The sign obstruction at seventeen also follows from
earlier work. Section 2.1 compares the signed series with Read, Kong
and SCOPE. See the [primary sources and replay](../../../docs/three-row-literature.md)
and the [three search reports](../../../docs/three-row-audit).

The first ten columns can also be analysed by inserting signs in the
earlier reduction. We give this [integral calculation](integer-replay.md)
and claim no priority for the disproof or the threshold. The classification
at all lengths, its integral multiplicities and its unstable realization
need separate evaluation. The searches did not locate an earlier valid
proof of that full result. A negative search is inconclusive on priority.

## Mathematical changes

| Reports | Revised paper | Disposition |
|---|---|---|
| A, B, C | [§1.1, p. 2](https://github.com/Killuazyt/grid-matching-complexes/blob/736c636acb95ba02da07dac4b663957585100502/paper/introduction.tex) | Restricted the quoted top homology vanishing to $n\ge2$ and simple connectivity to $n\ge3$. At $n=1$ the space is $S^0$. The table uses reduced integral homology. |
| C | [§2.2, pp. 3–5](https://github.com/Killuazyt/grid-matching-complexes/blob/736c636acb95ba02da07dac4b663957585100502/paper/witness.tex) | Included the two ten-spheres, their detecting facets, an explicit diagram and an ordered deletion proof of simultaneous lower bounds for all lengths from three. The [expanded proof](../../proofs/ten-column-witness.md) also checks the reverse exclusion. |
| B, C | [§3.2, p. 6](https://github.com/Killuazyt/grid-matching-complexes/blob/736c636acb95ba02da07dac4b663957585100502/paper/chains.tex) | Repeated the old degree restriction and the freeness and support at every mask in Lemma 3.2. |
| A, B | [§4.2, pp. 9–11](https://github.com/Killuazyt/grid-matching-complexes/blob/736c636acb95ba02da07dac4b663957585100502/paper/states.tex) | Specified the projection at horizontal mask 2 and displayed both triangular changes of basis for the extra pairs. The lower cells have smaller labels. |
| B | [§6.1, pp. 14–15](https://github.com/Killuazyt/grid-matching-complexes/blob/736c636acb95ba02da07dac4b663957585100502/paper/geometry.tex) | Explained how injection of homology of the top skeleton into its group of chains gives the required boundary equality, and how a based collar realizes it. |
| A, B, C | [§§6.2–6.4, pp. 15–17](https://github.com/Killuazyt/grid-matching-complexes/blob/736c636acb95ba02da07dac4b663957585100502/paper/geometry.tex) | Drew the map for one edge, allowed the empty face and arbitrary edge orders, and specified the direction of the realization map. The reduced source for each transition has the bounded width. Added the basepoint convention for disconnected inputs. |
| A, B, C | [§7, pp. 18–19](https://github.com/Killuazyt/grid-matching-complexes/blob/736c636acb95ba02da07dac4b663957585100502/paper/continuations.tex) | Specified a finite simple disjoint tail, the choices of inverses, mapping-cylinder pair, both projections and the scope of the desuspensions. At ten, a direct proof identifies the link of each marker with the tail. |
| A, B, C | [§8, pp. 19–21](https://github.com/Killuazyt/grid-matching-complexes/blob/736c636acb95ba02da07dac4b663957585100502/paper/verification.tex) | Specified the zero residual after 21 unit pivots and the dependence of the $K_7$ generator's coordinates on elimination order. Added the signed replay and the separate CW count at ten. |

## Reproduction of the revised text

The programs referred to in §8 are pinned to
[revision bcd78cd](https://github.com/Killuazyt/grid-matching-complexes/tree/bcd78cd3314b20c2d5c906f45a4a42acce7e3f52).
We extracted the seven Python commands and three Make commands from the
PDF and ran them on an export of this revision. All ten succeeded. The
two CSV streams matched the archived files byte for byte, with 45 and
1,216 lines including the headers. The command-line double hyphens were
preserved in the final text extraction. All 22 pages were inspected.
See also the [Lean coverage](../../../formalization/lean) and the
[review of the geometric proof](../witness-dcec81f).

[Two new independent readings](../three-row-736c636) cover the revised arguments.
The referees and the additional checks were internal to this AI-assisted
project. The general topological proof remains a written argument. Its
conclusion cannot be inferred from matching tables or software tests.
