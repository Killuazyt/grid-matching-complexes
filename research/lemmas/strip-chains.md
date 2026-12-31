# Finite lemma for the three-row strip

**[PROVED, computer-assisted]** Write $E_n$ for the matching complex of
$G_n$ with one pendant edge attached to each vertex of the last column,
using three distinct new leaves. Use reduced integral homology for absolute
groups. The nonzero groups in the following range are free, with ranks

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $\widetilde H_{n-1}(M_n)$ | 1 | 2 | 5 | 9 | 16 | 31 | 55 | 94 | 163 | 273 | 444 | 717 |
| $\widetilde H_n(M_n)$ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 12 | 44 |

All other groups in these twelve complexes vanish. In addition,

$$
\widetilde H_i(E_{10}) =
\begin{cases}\mathbb Z^{320}&i=10,\\0&i\ne10,\end{cases}
\qquad
H_i(E_{10},M_{10}) =
\begin{cases}\mathbb Z^{591}&i=10,\\0&i\ne10.\end{cases}
$$

This page gives the algorithm, its correctness proof and the finite checks.
The computation concerns the actual pair, including the embedding.
Knowing only two absolute Betti tables would not determine the map.

## 1. Labelled chains

Grade the augmented simplicial chains by **size**, so the empty matching
has degree 0. The ordinary reduced dimension of a generator is its degree
minus one. Label a matching in $E_n$ by the set $S\subseteq\{1,2,3\}$ of
pendant edges it uses. Every boundary term has a subset of the input label.
The empty-label subcomplex is the chain complex of $M_n$. Its quotient
in the whole complex computes relative homology after the same shift.

More generally take finite free based chain complexes with these labels
and differentials nonincreasing under inclusion. We use chain maps and
homotopies with the same label condition.

## 2. A safe reduction

Suppose $d_{t,s}=\epsilon\in\{1,-1\}$ and $s,t$ have the same label.
Delete $s,t$ and on surviving rows $v$ and columns $u$ use

$$
d'_{v,u}=d_{v,u}-d_{v,s}\epsilon d_{t,u}.
$$

Here $d_{v,u}$ denotes the coefficient of $v$ in $d u$. To verify the rule,
replace $t$ by $\epsilon d s$ and each other generator $u$ of degree
$\deg(s)$ by $u-\epsilon d_{t,u}s$. These are invertible integral basis
changes. No generator of the next higher degree maps to the new $s$
coordinate because $d^2=0$. The pair now splits off as a contractible
two-term complex. Projection, inclusion, their homotopy and the inverse
basis changes respect labels. For example any $u$ that needs a correction
has label containing that of $t$, which equals that of $s$.
This argument also applies on every downward-closed set of labels and on
the corresponding quotients.

## 3. Appending one column

Start with a single empty generator in degree zero and label $\varnothing$.
Given an old generator $x$ with label $S$, make a generator $(x,V,T)$ for
every pair of masks

$$
V\in\{\varnothing,\{1,2\},\{2,3\}\},\qquad
T\subseteq\{1,2,3\},
$$

where $S,V,T$ are pairwise disjoint. Its label is $T$ and its degree is
$\deg(x)+[V\ne\varnothing]+|T|$. The former pendant edges are now the
horizontal edges entering the new column. The optional vertical edge
occupies $V$ and the new pendants occupy $T$. Each matching is obtained
uniquely before reduction.

The boundary is the old boundary with $V,T$ fixed, plus $(-1)^{\deg x}$
times the alternating deletion boundary of the new edges, ordered vertical
first, then new pendants from top to bottom. Every lifted term exists by
the label condition.

**Why iteration is valid.** Lift any old label-respecting degree-$j$ map
by keeping the two new choices fixed and acting on the old generator.
Composition and identities lift literally. In $dF-(-1)^j Fd$ the two
new-edge contributions cancel because their signs differ by $(-1)^j$
before subtraction. Consequently chain maps, chain homotopies and their
identities lift. The reduction of §2 may therefore be done after every
step, without changing the labelled chain homotopy type at any later
step. This also proves correctness for a zero-degree generator and for
deletion of a previously pendant edge.

## 4. The finite arithmetic

The [implementation](../../experiments/scripts/strip_chains.py) and
[driver](../../experiments/verification/check_strip.py) require only Python 3.9+.
Run from the project root

~~~sh
python3 experiments/verification/check_strip.py
~~~

The numbering is by surviving generator index, then $V=0,3,6$, then
$T=0,\ldots,7$. Scan surviving columns in increasing index, pivoting
on an equal-label unit in a row of minimum current support. Break ties
by first occurrence in the sparse column and repeat passes until stable.
The result needs no assumption that this strategy always diagonalizes a
matrix. The driver stops if the required residual differential is nonzero.

| Step | Basis before reduction | Unit pairs removed | Basis after |
|---:|---:|---:|---:|
| 1 | 12 | 3 | 6 |
| 2 | 23 | 8 | 7 |
| 3 | 33 | 9 | 15 |
| 4 | 84 | 25 | 34 |
| 5 | 173 | 56 | 61 |
| 6 | 313 | 99 | 115 |
| 7 | 620 | 201 | 218 |
| 8 | 1161 | 384 | 393 |
| 9 | 2079 | 687 | 705 |
| 10 | 3756 | 1249 | 1258 |
| 11 | 6651 | 2214 | 2223 |
| 12 | 11595 | 3835 | 3925 |

The empty-label differentials vanish at every step. Their generators have
degrees $n,n+1$ in exactly the counts above. On a **copy** at step 10,
coarsen the labels to zero for the ordinary subcomplex and one for the
remaining generators. Remove 196 further equal-label pairs. There are
now $273+2$ ordinary generators and 591 quotient generators, the latter
all in degree 11. Forgetting both labels on this copy allows 273 more
unit cancellations. Precisely 320 generators in degree 11 remain, with
zero differential. The code checks incidence, grading, integrality,
$d^2=0$ and the ranks, and compares with the
[recorded output](../../experiments/results/chain-ranks.csv).

This is an exact finite calculation over $\mathbb Z$. It makes no extrapolation
from its last column. The propagation argument uses only the data at length
10. The first nine rows also reproduce the table of Chauhan, Sharma and Shukla.
