# Fourteen vertices at five, by tableau residues

**[PROVED, internal review]** Let $H=\widetilde H_4(M_{14};\mathbb F_5)$.
We recover $\dim H=233$ and

$$
 H\cong D^{(6,4,4)}\cong\operatorname{sgn}\otimes D^{(7,7)} .
$$

Here $D^\lambda$ is the simple quotient of the Specht module spanned
by column polytabloids in the row tabloid module. The proof also
explains the Fibonacci multiplicities for the seven commuting swaps.

The rank is known from
[Jonsson, Theorem 1(i)](https://arxiv.org/pdf/1203.5658v2#page=3).
[Karasuma, Corollary 3.3(2)](https://doi.org/10.5281/zenodo.25632758)
gives the elementary $5$-primary group and identifies its module
using the known rank together with a projective-cover calculation.
We use the Laplacian and self-duality as in that work. The computation
here instead uses ordinary tableaux and two very small summands of
the chain complex. No boundary rank or modular decomposition matrix
is required as input.

## 1. Restrictions on the words

Use labels $1,\ldots,14$ and grade augmented chains $C_t$ by matching
size. By the [cut calculation](complete-cuts.md), the cuts on $H$
all vanish. Indeed their target is zero since the bottom group at
twelve is killed by three and integral homology vanishes below it.
Consequently

$$
 J_iH=0,\qquad J_i=\sum_{j\ne i}(i\,j).
$$

The same cut calculation gives exponent dividing 15 on
$T=\widetilde H_4(M_{14};\mathbb Z)$. Thus $T[5]\to T/5T\cong H$
is an isomorphism. There is a natural surjection from
$\widetilde H_5(M_{14};\mathbb F_5)$ to $T[5]$ by the coefficient
sequence. Hence $H$ is a subquotient of both $C_5$ and $C_6$ over
$\mathbb F_5$.

Put $R=\mathbb Z_{(5)}$. Let

$$
 X_j=\sum_{i<j}(i\,j),\qquad \Omega=\sum_j X_j .
$$

These Jucys–Murphy elements commute. In an ordinary irreducible of
shape $\alpha$ each standard tableau contributes the simultaneous
eigenvalues given by the contents of its boxes in increasing entry
order. Content means column minus row. See
[Vershik–Okounkov, §§5–6](https://arxiv.org/pdf/math/0503040v3).
Reducing the ordered contents modulo five gives a **word** in
$0,1,2,3,4$.

For each $X_j$ take the product of the distinct linear factors for
its ordinary eigenvalues across the complex. It annihilates $X_j$
over the rationals, hence over $R$. Group these factors by residue.
Products for different residues are relatively prime over $R$ since
the differences between their roots are units. The Chinese remainder
projections are polynomials in $X_j$. They commute with one another
and with the boundary, and are self-adjoint for the standard form on
chains. Their products give orthogonal summands $C_\bullet(x)$
indexed by words $x$. These are free over $R$, with rank in each
size equal to the number of corresponding ordinary tableaux counted
with multiplicities. Their restricted pairings are perfect because
the full pairing is unimodular and the splitting is orthogonal.
After reduction they give the simultaneous generalized eigenspaces.
Write $H(x)$ for the resulting summand of homology.

Since $2\Omega=\sum J_i$ and

$$
 3\sum X_j^2-\binom{14}2\,1=\sum J_i^2,
$$

a word of $H$ must satisfy

$$
 \sum x_j=0,\qquad \sum x_j^2=2\qquad\text{in }\mathbb F_5 .
\tag{1}
$$

Each oriented three-cycle occurs once in $\sum X_j^2$, with its
largest point the common point, and three times on the right.
The scalar part of an annihilating polynomial must vanish on any
nonzero generalized eigenspace.

There are two symmetries of the multiplicities.

* Write $x^\vee=(-x_{14},\ldots,-x_1)$ modulo five. Reversing the
  labels conjugates $X_j$ to $J_{15-j}-X_{15-j}$, which acts as
  $-X_{15-j}$ on $H$. Thus $H(x)$ and $H(x^\vee)$ have equal
  dimensions.
* Interchanging adjacent letters of difference $\pm2$ modulo five
  preserves the dimension. For $s_i=(i\,\,i+1)$ put
  $D_i=X_{i+1}-X_i$, $U_i=s_iD_i-1$. From
  $s_i X_i=X_{i+1}s_i-1$, $s_i X_{i+1}=X_i s_i+1$ one sees that
  $U_i$ intertwines the two operators and commutes with the others.
  Also $U_i^2=1-D_i^2$, invertible on the specified generalized
  eigenspace. For any adjacent swap, if the swapped word is absent
  then $s_iD_i=1$ on the given space. On a line $s_i$ then acts by
  $(x_{i+1}-x_i)^{-1}$.

## 2. The ordinary shapes

The multiplicity of shape $\alpha$ on $C_t(\mathbb Q)$ is the
number of partitions $\beta\vdash 2t$ with

$$
 \beta_j=\beta'_j+1\quad(j\le\beta_j),\qquad
 \alpha_j\ge\beta_j\ge\alpha_{j+1}\quad(j\ge1).
$$

Use zeros for missing parts. This is Littlewood's rule followed by
Pieri's rule, as in [Dong–Wachs, Propositions 3.1–3.3](https://doi.org/10.37236/1634).
For $t=6$ the possible $\beta$ are
$(7,1^5),(6,3,1^3),(5,4,2,1),(4,4,4)$.

Call words equivalent under swaps of adjacent residues differing by
$\pm2$. A class is specified by the subwords on each of the five
neighbouring pairs of residues modulo five. Indeed fix the order of
each pair of occurrences with equal or neighbouring residues. The
resulting partial order has its linear extensions connected by swaps
of incomparable elements. The number of ordinary tableaux of each
shape is constant on such a class. Consecutive entries with residues
differing by $\pm2$ lie in incomparable boxes, since comparable
consecutive boxes must be neighbours in a row or column.

Use these four representatives.

| Name | Word | Subword on 2,3 |
|---|---|---|
| $u$ | 01240132401340 | 2323 |
| $v$ | 01403214032140 | 3232 |
| $w$ | 01430212401340 | 3223 |
| $w^\vee$ | 01240134302140 | 2332 |

On the pairs 0,1 and 1,2 and 3,4 and 4,0 the subwords are common,
respectively 0101010, 12121, 43434, 0404040. Thus these four classes
are disjoint. Reverse negation fixes the first two classes and
exchanges the last two.

For $3\le t\le7$ the shapes passing (1) are the following, with
multiplicity one in each indicated size. The last four columns count
ordinary tableaux with the given representative word. To check an
entry, remove a corner of the last required residue recursively,
summing over choices, with count one for the empty shape and word.

| $\alpha$ | Sizes | Sum of contents | $u$ | $v$ | $w$ | $w^\vee$ |
|---|---|---:|---:|---:|---:|---:|
| $(11,3)$ | 3 | 55 | 0 | 0 | 0 | 0 |
| $(8,3,3)$ | 3, 4 | 25 | 0 | 0 | 0 | 0 |
| $(7,4,3)$ | 4, 5 | 20 | 1 | 0 | 0 | 1 |
| $(7,3,3,1)$ | 4, 5 | 15 | 0 | 0 | 0 | 1 |
| $(7,2,1^5)$ | 6 | 0 | 0 | 0 | 0 | 0 |
| $(6,4,4)$ | 5, 6 | 15 | 0 | 1 | 0 | 1 |
| $(6,3,3,1,1)$ | 5, 6 | 5 | 1 | 1 | 1 | 2 |
| $(6,3,2,1^3)$ | 6 | 0 | 0 | 0 | 1 | 1 |

## 3. Counting all candidates

The class sizes are the numbers of linear extensions above. For
each order ideal $I$ use $N(\varnothing)=1$ and
$N(I)=\sum_{a\in\max I}N(I-\{a\})$. Equivalently, at each step
choose a letter that heads both its two subwords and remove that
occurrence from both. Equal letters have fixed order. Here are the
individual extension counts, sorted at each ideal size.

| Sizes | $u,v$ | $w,w^\vee$ |
|---|---|---|
| 0, 1 | 1 / 1 | 1 / 1 |
| 2, 3 | 1,1 / 1,2 | 1,1 / 1,2 |
| 4, 5 | 2,3 / 3,5 | 2,3 / 3,5 |
| 6, 7 | 5,8 / 8,13 | 5,8 / 8,13 |
| 8, 9 | 13,21 / 21,34 | 8,21 / 21,29 |
| 10, 11 | 34,55 / 55,89 | 29,50 / 50,79 |
| 12, 13 | 89,144 / 233 | 79,129 / 208 |
| 14 | 233 | 208 |

Let $m(x)$ count tableaux of word $x$ in the four size-six shapes
$\mathcal T$ in the preceding section. Its values on the listed
classes are $1,2,2,4$. Any word in $H$ requires both $m(x)>0$ and
$m(x^\vee)>0$ by Section 1.

Count ordered pairs of tableaux with such opposite words.
Start once at each $(\varnothing,\beta)$ with $\beta\in\mathcal T$.
At each step add a box to the first shape and remove a box from
the second, requiring opposite residues modulo five. Keep the
first partition inside at least one shape of $\mathcal T$ and
sum counts for equal pairs. At steps zero through seven the numbers
of occupied pairs are $4,5,12,11,11,11,11,14$, with counts summing
to $4,6,15,24,44,66,126,252$. The step-seven matrix in the order
$22111,2221,322,331,43,52$ of row lengths is

$$
 (N_{ab})=
 \begin{pmatrix}
 0&0&0&16&16&0\\
 0&0&26&0&0&26\\
 0&8&34&0&0&26\\
 13&0&0&29&16&0\\
 13&0&0&13&0&0\\
 0&8&8&0&0&0
 \end{pmatrix}.
$$

All unlisted pairs have count zero. Reverse a path and exchange
the two partitions to obtain the count of completions from each
midpoint. Thus

$$
 \sum_x m(x)m(x^\vee)=\sum_{a,b}N_{ab}N_{ba}=4493.
$$

The displayed classes contribute exactly
$233\cdot1^2+233\cdot2^2+2\cdot208\cdot2\cdot4=4493$.
Nonnegativity proves exhaustion.

## 4. Only one class survives

The integral Laplacian identity of
[Dong–Wachs, Lemma 3.5](https://doi.org/10.37236/1634) is

$$
               d_{t+1}d_{t+1}^*+d_t^*d_t=\Omega|_{C_t}.
$$

Here $d_t$ deletes one edge. The scalar of $\Omega$ on each
ordinary shape is its sum of contents. By Section 1 the adjoints
can be restricted to each word over $R$.

* At $w$ the size-five rank is one. If $H(w)$ were a line, in the
  substring 212 each adjacent swap would give an absent word with
  equal consecutive letters, excluded by the alternating subword
  on 1,2. Thus the two adjacent transpositions would act on this
  line by $-1,+1$, contradicting the braid relation. This eliminates
  the classes of $w$ and $w^\vee$.
* At $u$ the ranks in sizes three through seven are $0,1,2,1,0$.
  The Laplacians in sizes four and six are $20$ and $5$.
  Both $d_5$ and $d_6$ remain nonzero modulo five. Otherwise
  the corresponding adjoint is also divisible by five by perfectness
  of the pairing, making the corresponding end Laplacian divisible
  by $25$. Both reduced ranks are therefore one, leaving no homology
  in size five.
* At $v$ the ranks in sizes four through seven are $0,2,2,0$.
  In size five the ordinary Laplacian eigenvalues are $15,5$.
  With $A$ the matrix of $d_6$ in arbitrary $R$-bases, its adjoint
  has determinant differing from $\det A$ by a unit. Consequently
  $2\operatorname{ord}_5(\det A)=\operatorname{ord}_5(15\cdot5)=2$.
  The reduction has rank one, giving $\dim H(v)=1$.

The adjacent swaps propagate the dimensions across each class.
Thus $H$ has dimension 233. Every nonzero submodule contains a
word line, since the projections are polynomials in permutations.
The invertible intertwiners give all $233$ lines. This works over
every extension field.

## 5. Specht labels

For shape $(6,4,4)$ fill the tableau down its columns in succession.
The word 04310421032140 belongs to the class of $v$ by the five
subwords. A generator $x$ of its line alternates under each of the
first four columns because the adjacent residues differ by $-1$
and their interchange changes a fixed subword. The final entries
in the singleton columns differ by $+1$, so their transposition
fixes $x$.

An alternating vector for the first four entries would have initial
$X_j$ eigenvalues $-(j-1)$, giving prefix 0432. This is impossible
since the subword on 1,2 begins with 1. Thus all four-point
alternators act as zero, by conjugation. These conditions give a
map from the Specht module sending the indicated polytabloid to $x$.
Indeed they are the column signs and Garnir relations for adjacent
columns. For two columns of left height $h$, one alternates on
$h+1$ entries of the two columns. Here $h=3$ or $h=1$.

For clarity these relations suffice directly. Sort each column. At
a row inversion take the entries weakly below the left entry and
weakly above the right entry in the respective columns. Alternating
on this set of $h+1$ entries kills the polytabloid because in each
tabloid two such entries share a row. Group permutations by the
internal permutations of the two subsets. Their factorials are units
modulo five. The identity coset gives the original symbol and each
other coset gives strictly smaller sorted column reading, since
all chosen entries from the right are smaller than all from the
left. Thus standard polytabloids span the presented module.
Independence follows by leading sorted row reading since any
nonidentity column permutation of a standard tableau makes the first
changed row lexicographically larger.

The Specht module has a unique simple quotient here. The column
alternator at a tableau $t$ sends a tabloid to zero or to $\pm e_t$,
where $e_t$ is the polytabloid. If two entries of a column share
a row, the sum cancels. Otherwise each successive row uses each
column still available exactly once, giving a unique column translate.
The operator on $y$ is therefore $\langle y,e_t\rangle e_t$.
Every proper submodule of the Specht module lies in the radical,
which is proper since the norm of $e_t$ is the column group order,
a unit. Simplicity of $H$ proves $H\cong D^{(6,4,4)}$.

Twisting by sign negates all residues, giving the class of $u$.
The column reading of $(7,7)$ gives 04102132430410 there. Each
column pair acts by sign. The subword 2323 on 2,3 excludes the
prefix 043, so every three-point alternator acts by zero. The same
argument identifies the twist with $D^{(7,7)}$.

## 6. The seven commuting swaps

The 233 words for the sign twist are two-row tableau walks of length
14 starting and ending at height zero and staying in $0,1,2,3$.
An up step adds a box to the first row, a down step to the second.
For current row lengths $a,b$ the possible residues are $a,b-1$.
They are distinct modulo five, so the word determines the walk.
Exchanging a legal peak and valley at height 1 or 2 swaps residues
differing by $\pm2$. Lowering all peaks of height at least two
connects every walk to the alternating walk, the column reading
above. The two-step count matrix on even heights $0,2$ is
$\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)$,
whose seventh power has upper left entry 233. Thus the walks
exhaust the class.

With pairs consecutive, fix all even heights. A pair from zero to
zero has residue difference $-1$, acting by $-1$ in the sign twist.
A passage between zero and two uses the same step twice, giving
$+1$. From two to two there are two choices interchanged by the
invertible intertwiner. The transposition has a nonzero off-diagonal
coefficient and is an involution, giving one line of each sign.
The intertwiners for different pairs commute. Applying their subsets
to one line gives a basis in which each transposition acts on just
its own two choices, so multiplicities multiply.

Undoing the sign twist the transfer matrices are

$$
 M_+=I,\qquad M_-=\begin{pmatrix}0&1\\1&1\end{pmatrix}.
$$

Thus a character with $j$ negative signs has multiplicity equal to
the first diagonal entry of $M_-^j$, giving $1,0,1,1,2,3,5,8$.
This explains [Jonsson, §9.1 and Table 14](https://arxiv.org/pdf/1203.5658v2#page=25).

**Reproduction.** The companion script
[check_complete_residues.py](../../experiments/verification/check_complete_residues.py)
uses the Python standard library. It verifies the hand tables and
independently counts the 882 candidate residue words by expanding
all ordinary standard tableaux of the four size-six shapes.
