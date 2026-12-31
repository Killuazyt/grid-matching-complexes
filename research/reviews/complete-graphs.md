# Internal checks on the complete-graph arguments

31 December 2026 UTC. This is an AI-assisted internal review. One
reviewer also contributed to the grid flow argument, the skew-cycle
presentation and the equivariant splitting. The direct chain calculation
uses separate code, with no signed-group reduction. There has been no
independent human review.

## Mathematical checks

* The [proof on fourteen points](../proofs/complete-fourteen.md) uses
  integral generation both for the three-vertex factors and for the
  five-vertex factor. The latter argument eliminates inner edges one
  at a time. No single spanning tree needs to produce all six five-cycles.
  Restriction to a symmetry type was a search device. The equality is
  checked in the full chain complex on the labelled vertices.
* The [single and double projections](../proofs/complete-bottom.md)
  require ordered matching edges, with the graph edges unordered.
  In the determinant one orders the endpoints too. These two signs
  account for antisymmetry on swapping the marked edges and for the
  distinct normalizations of joining with a common product.
* Restricting coordinates alone would be insufficient. At each lifting
  step the local homology comparison is followed by joining a **fixed**
  cycle on the whole complement. For two ordered triangles and two
  spare points the support has size eight. A transposition of entries
  of the remaining list adds at most six vertices. Replacing one spare
  point uses one whole extra triple. The [relations](../lemmas/skew-cycles.md)
  involve at most seven vertices, leaving room for auxiliary points
  and an internal completion in each term.
* At $n=14$, surjectivity to all skew arrays is proved before using
  the dimension. That base isomorphism then identifies the kernel
  of the graph flow with the rotation span **locally**. This local
  statement suffices for the quotient argument at every larger $n$.
  No step assumes global injectivity before proving it.
* In the [module calculation](../proofs/complete-modules.md), row
  divergence of the section uses $n-2=0$ in the field, whereas the
  simplicity proof uses $n-4\ne0$ and $n-1\ne0$. Pair unordered pairs
  of edges only once. The alternation extracting a column pattern
  contributes a factor two, the order of its stabilizer. No factorial
  divisible by three is inverted. The zero-annihilator argument
  injects the cycle space into the dual of the span of the patterns,
  so no nondegeneracy of the restricted pairing is presumed.

## All-matchings computation

The [standalone C++ program](../../experiments/verification/check_complete_direct.cpp)
enumerates the empty face and every nonempty matching by the recursion
$T_m=T_{m-1}+(m-1)T_{m-2}$. It checks the mate involution and the inverse
index for every face. Process edges in order of larger and then smaller
endpoint, pairing as many unpaired faces as possible by toggling each edge.

In each degree take as new basis the upper partners, the boundaries
of upper partners one degree higher and the critical faces. The
lower-partner block is triangular up to permutation with unit diagonal.
The program checks acyclicity of the dependency graph before using
this fact. The upper faces and their boundaries span a contractible
subcomplex. In its quotient a lower partner $l$ paired with $u$
can be replaced by

$$
 -\sum_{t\ne l}[\partial u:l]\,[\partial u:t]\,t .
$$

The replacements are evaluated in decreasing order of dependency
height. The program checks a $2^{48}$ bound after each integer addition.
Both operands were bounded beforehand, so their sum fits in a signed
64-bit integer. Only after projecting a column is it reduced modulo
the selected prime.

| $n$ | All matchings | Pairs | Longest path | Critical counts by size |
|---:|---:|---:|---:|---|
| 12 | 140,152 | 63,480 | 15 | $4\mapsto376,\ 5\mapsto12816$ |
| 13 | 568,504 | 267,360 | 19 | $4\mapsto16,\ 5\mapsto28728,\ 6\mapsto5040$ |
| 14 | 2,390,480 | 1,113,928 | 21 | $5\mapsto12288,\ 6\mapsto150336$ |

| $n$ | Boundary | Rows | Columns | Rank mod 3 | Rank mod 2 |
|---:|---|---:|---:|---:|---:|
| 12 | $d_5$ | 376 | 12,816 | 320 | 376 |
| 13 | $d_5$ | 16 | 28,728 | 15 | 16 |
| 13 | $d_6$ | 28,728 | 5,040 | 3,896 | 4,116 |
| 14 | $d_6$ | 12,288 | 150,336 | 10,131 | 12,288 |

This recovers $376-320=56$ and $12288-10131=2157$ without any
character arguments. At 13 the three mod-three dimensions are 1,
24,817 and 1,144. Mod-two dimensions there are 0, 24,596 and 924.
The mod-two checks are redundant for the bottom theorem.
The 5-rank 233 at 14 uses [the character check](../lemmas/complete-ranks.md)
and the published computation, not this C++ program.

## Small flow tests

The [Python script](../../experiments/verification/check_flow_spaces.py)
checks the dimensions of the kernels of row divergence from five to
ten points. They are $0,9,35,90,189,350$. It checks that the proposed
relations vanish over the integers and that their ranks modulo three
give exactly the kernels of the maps from triangle-pair symbols.
It also tests the section in the applicable residue class and both
spanning families and their pairing on eight points.

The tests impose constant row divergence only in the sense of the
definition of $W_2$. Its possible nonzero value is automatically ruled
out when $3\nmid n-2$, by summing the divergence of one row. An early
test applied the dimension correction in every residue and failed
at six points. The correction is now conditional, as in the theorem.

## Bibliographic cross-check

See the [comparison](../../docs/complete-graphs.md), especially the
December preprints. A second way to see the extent of the overlap
uses the notation of [Karasuma, Theorem 10.10](https://doi.org/10.5281/zenodo.25630166).
For $\kappa=1,2$ take $R\ge\kappa+1$ and $j=0$ there. The single layer
of $N(\kappa+1,R)$ is $T'_\kappa$ up to sign. The coefficient space
is the sign line before trivialization, by Proposition 12.2. Here
$T'_1=Z$ and $T'_2=D$ in our notation. The subspace $G$ at level
$(\kappa,R+1)$ is obtained by adding one spare point, summed over
the missing point. Proposition 10.6(g) gives extension by zero on
symbols. This spans the full $T'_\kappa$ since each disjoint triangle
product avoids some vertex. The iterated-cut injection makes it a
copy of $T'_\kappa$ up to sign. At the first level the remaining
quotient is the sign line by Lemma 6.7(c). Thus the layers in that
paper nearly give the rank formulas, once their dimensions are
evaluated. Our elementary proof also resolves the extension and
gives the actual submodule structure.
