# The full 7-primary group in degree eight on 23 vertices

**[PROVED, internal draft with finite tableau checks]** With the original
symmetric-group action,

$$
\widetilde H_8(M_{23};\mathbb Z)[7^\infty]
  \cong D^{(8,5,5,5)}\cong(\mathbb Z/7)^{3\,456\,026}
$$

where the last isomorphism is of abelian groups. We also obtain

$$
\widetilde H_6(M_{19};\mathbb F_7)
 =\widetilde H_7(M_{21};\mathbb F_7)=0.
$$

[Jonsson, Theorem 3(i)](https://arxiv.org/pdf/1203.5658v2#page=4)
proved existence of an element of order seven on 23 vertices.
[Karasuma, Theorem B and Remark 3.4](https://doi.org/10.5281/zenodo.25632758)
gives the multiplicity one of this simple factor and its dimension.
The assertion here excludes all additional factors, addressing the
$r=4$ matching-complex case of question (6) in §7 of that preprint.
The proof uses ordinary tableaux, self-dual chain lattices and a
finite count. No boundary ranks or modular decomposition matrices
are used as input.

## 1. The two tests for a possible word

Use the [common-cut-kernel lemma](complete-cuts.md) and the
[nonresidue criterion](complete-nonresidue.md). The cuts from
$\widetilde H_6(M_{19};\mathbb F_7)$ land in the zero bottom group
at 17 over this field. Since $19\equiv5$ is a nonsquare modulo seven,
the source vanishes. Thus all cuts vanish on
$\widetilde H_7(M_{21};\mathbb F_7)$. After proving that group zero,
the same conclusion about cuts applies to
$\widetilde H_8(M_{23};\mathbb F_7)$.

Write $R=\mathbb Z_{(7)}$, $k=\mathbb F_7$. In the two cases
$(n,t)=(21,8),(23,9)$ put

$$
 T=\widetilde H_{t-1}(M_n;R),\qquad
 H=\widetilde H_{t-1}(M_n;k).
$$

In both cases $\widetilde H_{t-2}(M_n;R)=0$ by the bottom group
theorem. The group $T$ is finite since the rational homology vanishes.
Indeed the rational summands would require a self-conjugate shape of
Durfee size $n-2t=5$, impossible for $n<25$ by
[Bouc's formula as in Dong–Wachs](https://doi.org/10.37236/1634).
The check below also verifies strict positivity of the rational
Laplacian in size $t$.

Use augmented chains $C_j$ graded by matching size. The
[tableau projections and intertwiners](complete-five.md) work over $R$,
with alphabet $\mathbb Z/7$. Let $C_j(x)$ denote the orthogonal
summand for the content word $x$, $d_j$ the boundary from size $j$
and $m_j(x)$ the $R$-rank of $C_j(x)$. These summands have perfect
pairings. Write $T(x),H(x)$ for the projected homology groups.
Universal coefficients give $H(x)=T(x)/7T(x)$ and a surjection from
$\widetilde H_t(M_n;k)(x)$ onto $T(x)[7]$. The two groups
$T(x)/7T(x)$ and $T(x)[7]$ have equal dimensions by finiteness.
An isomorphism of these groups as modules is unnecessary. Thus

$$
 \dim H(x)\le \dim\ker(d_{t+1}(x)\bmod 7)\le m_{t+1}(x).
\tag{1}
$$

Since every cut on $H$ vanishes at the relevant step, the operators
$J_i=\sum_{a\ne i}(i\,a)$ annihilate $H$. As at fourteen, the
Jucys–Murphy operators $X_i=\sum_{a<i}(i\,a)$ then give

$$
 H(x)\ne0\quad\Longrightarrow\quad
 \sum x_i=0,\qquad 3\sum x_i^2=\binom n2,\qquad
 m_{t+1}(x)m_{t+1}(x^\vee)>0 ,
\tag{2}
$$

with both equalities taken in $k$ and $x^\vee=(-x_n,\ldots,-x_1)$.
Here reversal of the labels gives $\dim H(x)=\dim H(x^\vee)$.

## 2. Adjacent letters

Call two words equivalent if they differ by a sequence of adjacent
swaps of letters whose difference is outside $0,\pm1$ modulo seven.
Each class is determined by its seven subwords on the pairs
$\{a,a+1\}$. Indeed, order the occurrences of equal or neighboring
letters as in the original word and take the transitive closure.
The subwords specify the resulting partial order. Its linear
extensions give exactly the class by swaps of adjacent incomparable
occurrences. Such swaps preserve tableau multiplicities shape by
shape, since consecutive entries in comparable boxes would occupy
neighboring boxes. They also preserve $\dim H(x)$.

We need one more divisibility constraint. Put

$$
 s_i=(i\,\,i+1),\qquad D_i=X_{i+1}-X_i,\qquad U_i=s_iD_i-1 .
$$

If $x_i=x_{i+1}$, the space $H(x)$ is stable under $s_i$. Indeed it
commutes with $X_i+X_{i+1},X_i X_{i+1}$ and the other $X_j$. The sum
and product specify the unordered residue pair, here a repeated
letter. The operator $U_i$ preserves this space and is invertible
since $U_i^2=1-D_i^2$ and $D_i$ is nilpotent. Also
$s_iU_i+U_is_i=0$ by $s_iD_i+D_is_i=2$. For disjoint adjacent
equal-letter pairs the involutions commute and each $U_i$ commutes
with the other involutions. It interchanges the two signs in its
coordinate, so all simultaneous sign spaces have equal dimension.
Consequently

$$
 \text{if }x\text{ has }q\text{ disjoint equal-letter pairs in adjacent
 positions,}\qquad 2^q\mid\dim H(x).
\tag{3}
$$

## 3. Finite check

The standard-library script `check_complete_seven.py` implements the
following recursions. For size $j$, enumerate shapes $\lambda\vdash n$,
with multiplicity the number of partitions $\mu\vdash2j$ satisfying

$$
 \mu_i=\mu'_i+1\quad (i\le\mu_i),\qquad
 \lambda_i\ge\mu_i\ge\lambda_{i+1}
$$

by [Dong–Wachs, §§3–4](https://doi.org/10.37236/1634). Keep only
shapes satisfying both moment equalities in (2) on their box contents.
In sizes $t-1,t,t+1,t+2$ this gives respectively $17,24,24,8$
entries for 21 and $4,4,5,0$ for 23, with multiplicities included.
Write $L$ for the multiset at $t+1$.

Start with $P_0(\varnothing,\beta)$ equal to the multiplicity of
$\beta$ in $L$. To pass from $P_j$ to $P_{j+1}$, from each pair
$(a,b)$ add one box to $a$ within some shape in $L$ and remove one
corner of $b$. Keep pairs of operations with opposite contents modulo
seven. Add $P_j(a,b)$ into the new entry for each such choice. For
any $j$ the total number of paired tableau paths equals

$$
 \sum_{a,b}P_j(a,b)P_{n-j}(b,a)
   =\sum_x m_{t+1}(x)m_{t+1}(x^\vee)
\tag{4}
$$

where the word sum is restricted by the two moments. Read the
remaining steps backwards with the two coordinates interchanged.
For a single word, one counts its tableaux in any allowed shape by
removing corners of the last residue recursively, ending with count
one at the empty shape and word.

At 21 there are $57\,344$ paths. Enumerate them recursively, skipping
a state $(a,b)$ at level $j$ when $P_{21-j}(b,a)=0$. Collect the
$16\,121$ distinct words by their seven subwords. The table gives
the counts, with $m=m_9(x)$.

| $m$ | classes | words | ranks in sizes 7 through 10 | disjoint pairs attained in each class, at least |
|---:|---:|---:|:---:|---:|
| 1 | 61 | 7,840 | $(5,4,1,0)$ | 0 |
| 2 | 62 | 6,916 | $(10,8,2,0)$ | 1 |
| 4 | 15 | 1,365 | $(20,16,4,0)$ | 2 |

Only $(8,7,2,1,1,1,1)$ contributes in size nine on these words,
with content sum 21. By the chain Laplacian formula

$$
 d_9^*d_9=21I\quad\text{on }C_9(x).
$$

If $d_9$ vanished modulo seven, its adjoint would also vanish there
and their product would be divisible by 49. Thus (1) gives
$\dim H(x)<m$. But (3) on the indicated representative gives
$m\mid\dim H(x)$ for the whole class. This proves vanishing at 21.

## 4. Four classes at 23

Now (4) gives $63\,993\,314$. Consider the following four classes,
whose pair subwords in order from $\{0,1\}$ through $\{6,0\}$ are

$$
 010101010,\ 1212121,\ 23232,\ \ast,\ 54545,\ 6565656,\ 060606060 .
$$

| Name | Representative | $\ast$ | Class size | Ranks in sizes 8 through 11 |
|:---:|:---|:---:|---:|:---:|
| $v$ | `01260154326015432601560` | 4343 | 3,456,026 | $(0,2,2,0)$ |
| $w$ | `01260154323601254601560` | 4334 | 2,919,574 | $(0,1,2,0)$ |
| $y$ | `01236012546015432601560` | 3443 | 2,919,574 | $(2,5,4,0)$ |
| $u$ | `01236012543601254601560` | 3434 | 3,456,026 | $(1,2,1,0)$ |

To count extensions, start with the empty ideal weighted one.
From each ideal, add any one minimal occurrence of its complement
and add the weight into the new ideal. The final weight is the
class size. The dual operation fixes the classes $u,v$ and exchanges
$w,y$. These classes contribute

$$
 3\,456\,026(2^2+1^2)+2\cdot2\,919\,574\cdot2\cdot4
 =63\,993\,314
$$

to (4), exhausting the candidates.

For $w$, the rank in size nine allows at most a line.
Swapping either adjacent pair in the consecutive substring $323$
would create equal adjacent letters, impossible by the alternating
subwords on $\{2,3\}$ and $\{1,2\}$. Since $U_i$ maps to the
swapped space, the two transpositions would act by $-1,+1$ on
a nonzero line. This contradicts the braid relation. Hence both
$w$ and $y$ are absent.

For $u$ the sole shape in size ten is $(8,4,4,4,1,1,1)$ with
content sum seven. Hence $d_{10}^* d_{10}=7I$ there, forcing
$d_{10}$ nonzero modulo seven. Its source has rank one so (1)
excludes $u$.

For each word in the class of $v$, both sizes nine and ten have
one tableau of each shape $(8,5,5,5)$ and $(8,4,4,4,1,1,1)$.
On size nine $d_{10}d_{10}^*$ has eigenvalues $28,7$. Its determinant
has valuation two, so the determinant of $d_{10}$ has valuation
one by unimodularity of the forms. With $C_8(x)=0$ this gives
$T(x)=R/7$. All other $T(x)$ vanish since $T(x)/7T(x)=0$.
Thus $T$ is elementary and the surviving word lines have total
dimension $3\,456\,026$. Every nonzero submodule contains a word
line by the polynomial projections, hence contains every such line
by the invertible intertwiners. This also proves simplicity after
any field extension.

## 5. The label

Use column reading for $(8,5,5,5)$, with word
`06541065210632104321560` in the class of $v$. On this word line the
adjacent transpositions within columns act by sign, and the last
three singleton columns act trivially under their permutations.
Indeed, the relevant swaps would change one of the prescribed
subwords, and each consecutive difference is $-1$ within columns
or $+1$ between the singleton columns.

Any vector alternating on the first five labels would have initial
$X_j$ eigenvalues $-(j-1)$, giving the prefix 06543. This conflicts
with 23232 on $\{2,3\}$. Thus all five-point alternators vanish
by conjugation. These and the singleton relations are the Garnir
relations needed for a map from the Specht module, as in
[the proof at fourteen](complete-five.md). All column factorials
are units in $k$. This gives a nonzero map from $S^{(8,5,5,5)}$
onto the simple module, identifying it with $D^{(8,5,5,5)}$.

The sign twist is $D^{(9,9,5)}$. Negating all residues gives the
class of $u$, which contains the column reading
`06510621032143254650610` of this shape. Within columns the signs again
hold. All four-point alternators vanish since 0654 conflicts with
3434. For any two consecutive height-two columns, the four letters
are $a,a-1,a+1,a$. In the span of the orbits of this line under
permutations of these four entries, only the two orders obtained
by interchanging the middle letters can occur, with the original
order included. Indeed the outside $X_j$ commute with this subgroup
and the neighboring subwords force both middle letters between
the two occurrences of $a$. Thus the first of the four $X_j$
acts as the scalar $a$ and the third has eigenvalues in
$\{a-1,a+1\}$. A nonzero vector alternating on the first three
would have successive eigenvalues $a,a-1,a-2$ by
$X_{j+1}=s_jX_js_j+s_j$. Hence the three-point alternators within
these columns vanish on the indicated span, by conjugation in
the four-point subgroup. This verifies the remaining Garnir
relations.
