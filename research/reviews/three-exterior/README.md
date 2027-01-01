# Three tests of the fixed-attachment theorems

**[PROVED, internal review]** The following statements use the integral
labelled transitions for three rows. Three separate AI referees read
frozen sections and tested them with independent programs. They had
the definitions and relevant earlier sections, without the companion
proofs or each other's reports. These are internal checks. The
[main classification](../../../paper) does not rely on these extensions.

Fix the disjoint graph $H$ and the joining edges $F$ from the last
column of the open three-row strip. The same pattern is used at each
length. Also allow an inclusion $(H,F)\subseteq(H',F')$. We use
reduced homology in dimension $n+j-1$ and weights $x^nt^j$ for $n\ge1$.

| Result | Companion argument | Independent report |
|---|---|---|
| The field Betti numbers, relative ranks, and image, kernel and cokernel dimensions all have the same available denominator $Q-tR$. The same holds for lengths over $\mathbb Z/p^a$. | [Boundary kernels](../three-attachments/maps/universal.md) | [Signs, growth, exactness and torsion](field/referee.md) |
| One positive integer depending on the two attachments kills all integral torsion for these six groups across **all lengths and degrees**. Each elementary-divisor multiplicity also has denominator $Q-tR$. | [Two commuting maps and a finite presentation](../three-attachments/maps/modules.md) | [All residues and integral maps](integral/integral-referee.md) |
| For edgeless $H$ the entire target has free homology. It is a wedge of spheres except for $n=1$ with four nonisolated new vertices, each joined to all three rows. This exception gives a torus wedged with six circles. | [All ranks and the long strips](../three-attachments/maps/targets.md) and [lengths 1 to 3](../three-attachments/maps/short.md) | [Topology and a shorter count](targets/report.md) |

The classical full $3\times4$ chessboard torus is a known result.
See [Björner, Lovász, Vrećica and Živaljević, §2](https://lovasz.web.elte.hu/morepapers/chess.pdf#page=7).
This calculation allows arbitrary missing cells and adds the strip.
For arbitrary $H$, the uniform bound applies **after** fixing the
pair of attachments. It can depend on their size and topology.

## Response to the reports

1. **An incorrect sign in the frozen text.** The identity sends
   $E(C[r])$ to $E(C)[r]$ under the unsigned shift convention in the
   paper. The sign $(-1)^{p|\sigma|}$ belongs to a homogeneous map of
   degree $p$ on a copy with exterior matching $\sigma$. Using this sign
   for the shift comparison fails even on one exterior edge. The
   [frozen text](packet/exterior.tex#L51-L54) is retained to make the
   correction auditable. The [companion proof](../three-attachments/maps/universal.md)
   has the correct identity. This error did not occur in the paper at
   `d8f3c69`, which had no such section.
2. The kernel update proof gives the sharper numerator degree bound
   $3aM+16$ in place of $3aM+18$, where $M$ counts exterior matchings
   and $a=1$ for fields. The three-step increments are constant by
   index $3aM+1$, as the path then contains $aM$ complete periods.
   The [field report](field/referee.md) proposes additional bounds
   that the manuscript does not need.
3. The degree estimate just stated does **not** enter the theorem on
   the elementary divisors of the integral maps. First take integral
   homology, then form the three map groups. A finite presentation
   comes from the first two segment counts. The comparison of slopes
   uses common interiors with $2q$ ordinary segments or $3q-1$
   consecutive vertices at $k=3q,3q+1,3q+2$ for $q\ge1$.
4. A single enlarged terminal in the edgeless case cannot have
   $h_1h_3\ne0$. An augmented three-rook placement already forces two
   disjoint joining edges. In the $A$ family it uses all three rows
   of the original board. This corrects the suggestion of a gap
   in the [preliminary argument](packet/targets.tex#L226-L245) and
   removes the need for a geometric image splitting in that proof.
   The same report derives a formula for every top rank using counts
   of columns and their overlaps.

## Scope of the frozen copies

The [packet](packet) is historical material for the line references,
not a standalone paper. Start with `main.tex`, `introduction.tex`,
`chains.tex` and `states.tex` in [the 23-page version](https://github.com/Killuazyt/grid-matching-complexes/tree/d8f3c691700a150c89e9e93c5b793abe48cbf57b/paper).
Take `continuations.tex`, `geometry.tex` and `series.tex` from the
[direct review](../three-direct/packet). Add the TeX files here.
The [first manifest](packet/field-and-boards.sha256) identifies the
field and board inputs. In a scratch copy, `patch -p1 < integral.diff`
gives the adjustment for the [integral manifest](packet/integral.sha256).
The integral reader used the corrected translation convention.
Both manifests have been checked. The reports preserve their original
line numbers and estimates. Markdown math delimiters, trailing
whitespace and assertion guards have been standardized.

## Reproduction

~~~sh
make check-three-exterior
make check-three-exterior-review
~~~

These targets use Python 3.9 or later and its standard library.
The [first two programs](../three-attachments/maps/report.md#companion-proofs-and-reproducible-finite-checks)
include 69,120 extended state matrices and 247,652 generator checks.
The independent programs do the following.

* [Field and local coefficients](field/check_field.py) uses Smith
  reductions, five inclusions and several coefficients. In the first
  example at $n=1,j=2$ the rational image is zero. Its dimension
  modulo three is one, and the image has length one over both
  $\mathbb Z/9$ and $\mathbb Z/27$. The [report](field/referee.md)
  distinguishes direct graph computations from longer runs with
  the transition rules.
* [Integral families](integral/check_integral.py) checks 450 commuting
  diagrams, 130,400 individual chain-map columns, 144 common interiors
  and 3,600 restricted rank and split-injection tests through segment
  count 24, including both orientations and intermediate indices.
* [Board chains](targets/check.py) compares 6,096 raw grid extensions
  and 56,628 terminal extensions over the integers. The
  [column formula](targets/board.py) checks 11,440 boards through
  nine nonempty columns. The [presentation calculation](targets/pi.py)
  tests 9,492 fundamental group presentations, including the torus
  relation with and without the first column of the grid.

All finite results are [COMPUTATIONAL]. The proofs for unbounded
indices use the arguments in the table above.
