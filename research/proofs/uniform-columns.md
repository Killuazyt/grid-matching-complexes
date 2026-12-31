# Integral column equivalences for arbitrary indices

**[PROVED, computer-assisted, internal review]** This is a second
verification of [Proposition 4.1](../../paper/states.tex), equation (7),
in the [three-row paper](../../paper). The paper gives a direct proof
of those identities. Here we check explicit maps in **both** directions
and an explicit homotopy by exact linear algebra on words. The word
length is unbounded. There is a [separate audit](../reviews/three-uniform)
including a second implementation of the equivalence test.

The ring of the chain groups is $\mathbb Z$. A basis cell has a degree
and a label among the subsets of three rows. A permitted matrix entry
can only go to a subset of the source label. We use matching size as
the degree. Thus an ordinary matching of size $q$ corresponds to a
simplex of dimension $q-1$. Use the
[column operation and sign conventions](../../paper/chains.tex)
of the paper throughout.

## Result and scope

Let $T$ append a column, crossing the cut by a horizontal mask $H$
and then using at most one new vertical edge. In the table $B$ is
the proposed smaller complex. Brackets translate degrees, with
matrices unchanged. A bar interchanges the top and bottom rows.

| Input $X$ | Smaller complex $B$ | Range |
|---|---|---|
| $A_k$ | $A_{k+1}[1]\oplus(J_3\oplus J_6)^{\oplus s_k}[2]$ | $k\ge0$ |
| $B_k$ | $B_{k+1}[1]\oplus(C_0\oplus\overline C_0)^{\oplus s_k}[2]$ | $k\ge0$ |
| $C_k$ | $C_{k+1}[1]\oplus J_7^{\oplus c_k}[2]$ | $k\ge1$ |

Here $s_k=\lfloor(2k+2)/3\rfloor$, $b_k=s_k+1$ and
$c_k=\lfloor2k/3\rfloor$. A single $J_m$ has one cell of degree zero
and label $m$. The two-term $C_0$ has a unit differential from label
seven to label three. Even though it is acyclic without labels, it
has to be retained.

For each row there are labelled chain maps $F:B\to T(X)$,
$G:T(X)\to B$ and a labelled map $L:T(X)\to T(X)$ raising degree by one.
Writing $d$ for the appropriate differential, the verified identities are

$$
 dF=Fd,\quad dG=Gd,\quad GF=1_B,\quad
 FG+dL+Ld=1_{T(X)},\qquad LF=GL=L^2=0.
$$

They restrict to every sublevel. The check includes the ordinary
homology of the input states and the hypotheses on the **small**
output used in realization. The six remaining individual inputs
$J_7,J_3,D,E,G,C_0$ are checked separately by integer basis change.
Reflection of the horizontal order only changes orientation.

This establishes the chain-level result for use in the classification.
The passage to labelled spaces and the removal of three suspensions
are separate [topological arguments](../../paper/geometry.tex).
The verification below is not a proof-assistant formalization.

## How an infinite family is checked

Set $r=k\bmod3$. All blocks are square arrays with a common ambient
index $0,\ldots,N-1$. Diagonal projections choose the live positions.
Each block type has a fixed degree and label projections. An identity
of a complex is its live projection in the ambient coordinates.
Unused rows and columns have zero entries.

- For $A,B$ put $p=\lfloor(2k+1)/3\rfloor$ and $N=p+2$. The old end
  is $p=N-2$. The new end is $p+1$ unless $r=1$, when it stays at
  $p$. The code checks **all** $N\ge2$ if $r=0$, all $N\ge3$ otherwise.
  Thus parity restrictions on $p$ need no inference. Store
  $\gamma_{j+1}$ at position $j$. Store each end cell at its end.
- For $C$ put $N=k+1\ge2$ and require $N\equiv r+1\bmod3$.
  The old path ends at $N-2$ and the new one at $N-1$.
  At position $j$ the old colour is $2^{(k+1+j)\bmod3}$. Store
  the edge from $j-1$ to $j$ at $j$. The full-label extra cell
  fills the first vertex whose colour is not two.

For a fixed pair $(i,j)$ encode an entry by the word of length $N$
whose letter in position $t$ is $2[i=t]+[j=t]$. Both marks are
required exactly once. A letter 3 puts them at the same position.
A series evaluates such a word by

$$
 uD_{w_0}D_{w_1}\cdots D_{w_{N-1}}v .
$$

The elementary matrices have simple finite representations. For
example the identity accepts $0^*3\,0^*$, the subdiagonal accepts
$0^*12\,0^*$ and the strict lower triangle accepts $0^*1\,0^*2\,0^*$.
Marking the first or last position or keeping a residue modulo three
also takes finitely many states. These initial matrices vanish on
invalid encodings.

Sums use block diagonal representations. Transposition interchanges
letters 1 and 2. For matrix multiplication use the tensor start and
end vectors and the transition

$$
 D^{AB}_{2a+c}=\sum_{b=0}^1 D^A_{2a+b}\otimes D^B_{2b+c}.
$$

The expansion sums over every binary middle word. A surviving word
has exactly one middle mark, hence one intermediate matrix index.
The two exterior marks are still required. This proves the product
rule with multiplicities. For the entrywise product use
$D^A_l\otimes D^B_l$ with the same letter on both sides. The latter
also restricts an identity to permitted lengths using a scalar
indicator for the congruence and lower bound.

To decide whether a residual vanishes, close the span of the initial
row under the four right actions. Every vector inserted arises from
reachable rows by rational linear combinations. At termination the
span contains every reachable row, by induction on word length.
Every insertion raises the rank, bounded by the representation
dimension. The series is zero precisely when each basis row
annihilates the end column. This is the standard forward-space test,
as in [Kiefer, Propositions 2.1–2.2](https://arxiv.org/pdf/2009.01217#page=4).
Recording the coordinates of successors gives an equivalent smaller
representation. The same argument works after reversing words by
transposing transitions and switching the vectors. Our checker uses
both reductions for efficiency.

The representation coordinates can be rational. The matrix entries
remain integers because the starting functions are integer-valued,
the output formulas use only integral matrix operations and reduction
preserves every evaluation. The equations $GF=1$ and $FG+dL+Ld=1$
therefore hold over the integers. There is no inference from ranks
over a field. The short loop looking for a failing word in
[blocks.py](../../experiments/verification/three_uniform/blocks.py)
runs only after detecting a nonzero residual. Its failure to locate
a short witness still rejects the identity.

## Construction of the maps

### Horizontal copies

Write $Y$ for the horizontal part of $T(X)$, $d_0$ for its old
differential and $D$ for signed horizontal deletion, so $d_Y=d_0+D$.
For each $H$ use the old restriction $X(7-H)$ with degree shift
equal to the number of chosen rows. Give that whole copy the
**new** label $H$. Let $Z$ be the next principal state, shifted
by one, with its vertical end cells omitted. Those omissions are
$\mu,\nu$ for $A$, $L_6,R_3,r_L,r_R$ for $B$, and the extra
full-label cell for $C$.

The functions [homotopy and representatives](../../experiments/verification/three_uniform/states.py)
give a map $h$ of old degree one, leading representatives $i$
from the exact-mask part of $Z$ and a left inverse $b$ on those
representatives. For example, at mask zero in the first two rows
take $w_t=g_t-a_t$, together with $\beta_0-a_0$ in residue two.
One reads their coefficients from the $g$-generators, the end
$\nu$ in $A$, and $\beta_0$ where applicable. At horizontal mask
one in the $B$ row the leading columns for the new $\alpha$-basis
are $L_6-g_0$ in the first slot of residue zero, $L_6-\beta_l$
in the first slot of the other residues, and $\beta_t-g_t$ in
later slots. The left inverse picks the coefficient of $L_6$
and the negatives of the corresponding $g_t$ coefficients.
Here $g_t=\gamma_{t+1}$ in $B$. Each formula is restricted to
the indicated live cells.

Put $e=1-d_0h-hd_0$ and $q=be$. The program checks $qi=1$,
$iq=e$, $d_0i=qd_0=0$, $hi=qh=h^2=0$. The whole old mask
corresponds to $H=0$. In this copy $Z$ has $b_k$ cells of degree
one for $A,B$ and no cells for $C$, verifying the stated full
homology. The signed horizontal terms are included by setting

$$
 P=1-hD+(hD)^2-(hD)^3,\qquad
 J=Pi,\quad K=Ph,\quad Q=q-qDK.
$$

Four horizontal deletions are impossible. The
[horizontal checker](../../experiments/verification/three_uniform/horizontal.py)
also constructs $J$ separately by solving from larger masks to
smaller ones. It checks the chain and homotopy equations for
$(J,Q,K)$ with the actual $d_Y$ and $d_Z$, so these formulas need
no unverified perturbation assumption.

### Vertical cones and the full contraction

For a complex $Z$ let $W$ be obtained by adding the two vertical
cones over the allowed restrictions, with $d(\mathrm v_m y)=
y-\mathrm v_m dy$. Let $M:B\to W$ insert all the retained and
surplus vertical cells. The [vertical checker](../../experiments/verification/three_uniform/vertical.py)
uses the triangular changes from the paper. For example, in its
$B_k$ row, with the indices now those of $B_{k+1}$, the mask-six
surplus pair at $j>l$ has images

$$
 \mathrm v_6 v_j-L_6+\sum_{i=l+1}^j(\gamma_i-\beta_i),
 \qquad \sum_{i=l+1}^j(r_i-\mathrm v_6\alpha_i).
$$

The boundary of the latter is the former. The cone on $\alpha_l$
has been retained at the left end. In particular the sum skips
$\gamma_1$ when $l=1$. A signed permutation aligns pivot positions.
The only nonidentity diagonal block after alignment is the upper
triangle of ones on the upper cells of these surplus pairs.
First differences invert that block. The remaining strictly upper
block matrix has cube zero. The checker constructs and verifies
the two-sided **labelled** inverse $M^{-1}$ and the chain
equation. It counts both sorts of extra cells by summing their
support projections. For $C$ it verifies
$3c_k=2(N-1)-(2r\bmod3)$.

Lift $J,Q$ unchanged to the cone coordinates and lift $K$ with
a minus sign on those coordinates, as required for a chain
homotopy. Denote these lifts by hats. The final matrices are

$$
 F=\widehat J M,\qquad G=M^{-1}\widehat Q,\qquad L=\widehat K.
$$

[check.py](../../experiments/verification/three_uniform/check.py)
rechecks the entire retraction for these matrices on the raw
column complex. It also verifies that all degree-three cells of
the small output have label seven and exhibits full-mask fillings
for its degree-one cells. The latter map only witnesses ordinary
homology vanishing. The maps of the retraction preserve labels
on every entry.

## Reproduction

Run in the repository root with Python 3.9 or later and no additional
packages.

~~~sh
make check-three-uniform
make check-three-uniform-review
~~~

The first command runs the unbounded calculation and checks all six
exceptional cases using the [integer checker](../../experiments/verification/check_transitions.py).
An additional [finite test](../../experiments/verification/three_uniform/examples.py)
materializes 38 of the symbolic cases on 5,124 raw cells, compares their
boundary matrices to the original column construction and checks the
maps with elementary sparse integer operations. This last comparison
is a diagnostic.

The second command runs the [independent review](../reviews/three-uniform/report.md).
It reconstructs the models separately, verifies arithmetic by
suffix spaces, and checks both retractions per parameter class and
each vertical isomorphism. It includes deliberate failures that
preserve the ordinary unlabelled equations or first occur beyond a
small sample. The exact computations and written identification of
the states are both part of the verification.
