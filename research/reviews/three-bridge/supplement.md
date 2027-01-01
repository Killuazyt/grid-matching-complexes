# From column words to the actual matching boundary

The new grid modules establish an all-length identification of the integer chain coordinates and differential with the augmented oriented matching chains of the open three-row rectangle. They apply to every nonnegative length n, every integer size q and all eight sublevels. The statements use the standard library and require neither a table verification premise nor a homology assumption. This extends the review in `report.md`.

## Geometry and basis

* `ColumnGrid.lean` defines `ColumnSpace.Words`, `blank` and `grid`. The empty strip starts with a single coordinate at size zero and label 7. The recursion is exactly `grid (n+1) = T (grid n)`. The theorem `grid_good` supplies the additive, support, monotonicity and differential laws including the square-zero identity on valid chains.
* Inside `ColumnSpace.Grid`, `ColumnEdges.lean` takes vertices in `Fin 3 × Nat`, with columns from 1 through n. The edge predicate uses Manhattan distance one and increasing coordinate order. `orientation` proves exactly one order for any adjacent pair in the strip. The matching predicate requires all listed edges to be in this graph and every pair to have disjoint endpoints. The theorem `nodup` excludes repeated edges.
* `matching_step` characterizes precisely when the edges obtained by appending a column form a matching. `occupied_step` identifies each occupied row of the new last column. `grid_ok` is a biconditional for arbitrary integer arrays. Every nonzero coordinate must represent a matching, its occupied last rows must lie in the sublevel, and its number of edges must equal q. Conversely, those conditions suffice. At full mask `face_full` removes the label test.
* `ColumnRepresent.lean` proves `unique_matching` for **any** list of pairwise endpoint-disjoint grid edges. There is a unique word whose decoded edge list is a permutation of it. This proves surjectivity for unordered matchings and excludes duplicate coordinates. The auxiliary theorem `unique_word` even gives injectivity up to permutation on the entire ambient word set. `empty_unique` identifies the unique size-zero basis coordinate at full mask.

## Signs and arbitrary chains

Each word fixes the ordering consisting of the new vertical, if any, followed by the ordered old edges and then the new horizontals in increasing row order. The zero-based deletion index gives the sign. Ordering the two endpoints of a graph edge is a separate convention used to store each undirected edge only once.

1. In `ColumnDeletion.lean`, `simplicial_terms` gives equality of the complete ordered lists of signed faces. Each term decodes to the actual edge list with index i erased and coefficient `(-1 : Int)^i`. `face_at` gives the individual target word. Equality here is exact and includes the inherited order, so there is no unspecified change of orientation on a shared subface.
2. In `ColumnBoundary.lean`, `matrix` identifies the action of the recursively defined differential on each unit coordinate with the finite signed sum of these literal deletions, at every target word. The input degree in this statement is the length of the decoded source.
3. In `ColumnFaces.lean`, `atom_ok` characterizes valid basis vectors. `oriented_face` gives the unique word of the deleted matching in the same sublevel, at degree q−1, with matrix coefficient exactly the indicated sign. Distinct indices have distinct faces by `erase_unique` and the absence of repetitions. `zero_off_faces` excludes any further entries. `empty_boundary` and `augmentation` verify that the empty matching has zero boundary and that every single-edge matching maps to it with coefficient +1.
4. In `ColumnGridChains.lean`, `all_words`, `words_once` and `words_count` give a finite enumeration without repetitions. `supported` and `support_once` identify its nonzero part for any array. `expand` and `basis_expansion` justify expansion of the array and of its differential using integer coefficients. Finally `integral_boundary` is the actual deletion formula on arbitrary valid homogeneous chains. `entire_boundary` gives the equivalent sum over the fixed complete word list.

In particular, writing E(w) for the ordered edge list, the y-coordinate of the boundary is

$$
  \sum_{w\, :\, z(w)\ne 0} z(w)
    \sum_{0\le i<|E(w)|}
      \mathbf 1_{E(w)\,\mathrm{eraseIdx}\,i=E(y)}\,(-1)^i .
$$

The second sum uses literal equality of edge lists because the ordering is inherited. The first sum uses all nonzero coefficients regardless of their sign. No basis-extension argument on an infinite product is involved.

## Limits and conventions

The number $24^n$ counts **ambient words**, including invalid choices. Only coordinates satisfying the support criterion occur in a valid chain. The artificial label at n equal to zero blocks horizontals at the first step. At every positive length the empty matching has ordinary empty occupied mask. Size q corresponds to reduced simplicial dimension q−1. The earlier `GridEuler.lean` uses a different ownership convention for horizontal edges and allows an extra illegal vertical choice in its ambient alphabet. The proofs here use endpoint adjacency and the matching predicate directly. They do not depend on an identification with that earlier enumeration.

The grid modules stop at the chain identification. A separate construction is needed for the homology quotient and its comparison to the reduced states. None of the statements above asserts a CW realization, a homotopy equivalence of spaces, or a wedge decomposition.

## Verification

I rebuilt `ColumnT`, `ColumnTHorizontal`, `ColumnTGood`, `ColumnTRetr`, `ColumnGrid`, `ColumnEdges`, `ColumnRepresent`, `ColumnDeletion`, `ColumnBoundary`, `ColumnFaces` and `ColumnGridChains` in order with Lean 4.37.1, one thread, using the existing compiled prerequisites. The run emitted no warnings or errors. [Probes.lean](Probes.lean) prints the public statements and axiom audits. All reported axioms lie in the standard set of propositional extensionality, classical choice and quotient soundness. The finite parity and mask checks use kernel reduction.
