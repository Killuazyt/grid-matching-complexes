# An integral bottom rank on four rows

**[PROVED, computer-assisted]** For $X_n=M(P_4\square P_n)$
and $q\ge0$, the [support theorem](four-row-support.md) puts the lowest
nonzero reduced homology of $X_{3q+1}$ in dimension $4q$. We have

$$
\widetilde H_{4q}(X_{3q+1};\mathbb Z)
\cong \mathbb Z^{b_{3q+1}},\qquad
b_{3q+1}=
\begin{cases}
1&q=0,\\
6&q=1,\\
2q^2+2q+3&q\ge2.
\end{cases}
$$

The proof keeps only the information needed on one line of the two
variables length and degree. A change of the labelled chain complex at
the cut preserves integral homology on that line for **every** number
of future columns. The resulting finite calculation has 54 states.

## 1. Labelled complexes

A generator has an integer size and a label $S$ contained in the set of
four rows. Differentials decrease size by one and send each generator
to a combination of generators with labels contained in its own.
Use free integral chain groups of finite total rank. Maps and homotopies
obey the same label restriction. Write $C[r]$ for moving all sizes up
by $r$ with the same differential. This is isomorphic to the convention
with differential $(-1)^r d$ by multiplying the generator of original
size $j$ by $(-1)^{rj}$. In expressions for cones, $s$ denotes suspension
with differential $-d$.

A new edge $e$ adds a generator $s_e x$ for each old generator $x$ whose
label avoids the endpoints. Its label is enlarged by the endpoints, and

$$
d(s_e x)=x-s_e(dx).
$$

Forget an endpoint by erasing its label bit. These operations preserve
labelled chain homotopy equivalences. Indeed the old generators avoiding
the endpoints span a subcomplex preserved by maps and homotopies. Lift
a map by applying it on both copies, and a homotopy by applying its
negative on the suspended copy. Forgetting bits only relaxes the label
condition. The operations also preserve direct sums, commute with size
translations up to isomorphism, and preserve short exact sequences split
as labelled graded groups. For the last fact, any graded splitting
restricts to the generators avoiding a given set of endpoints. At any
stage we may cancel a unit incidence between equal labels by quotienting
out the contractible pair $x,dx$ as in the
[edge calculation](../lemmas/edge-verification.md).

The horizontal operation $H$ adds all four edges to a fresh column,
forgets the old endpoints and retains the new four bits. The operation
$T$ does this and then adds the three new vertical edges. Let $J_S$ have
one generator of size zero and label $S$. Then $T^n J_{\rm all}$ computes
the augmented chains of $X_n$ since the fictitious first four entering
edges are blocked. Its degree $k$ homology, forgetting labels, is
$\widetilde H_{k-1}(X_n;\mathbb Z)$. We denote degree $k$ homology of
any size-graded complex by $H_k$, distinct from the operator $H$.

The dual $D$ transposes the differential, negates sizes and complements
all labels. This preserves labelled chain homotopy equivalences, reverses
graded-split exact sequences and satisfies $D^2=1$.

## 2. Two horizontal identities

For a row set $S$ let $K_S$ be the cube with one generator for each
$U\subseteq S^c$, of size $|U|$ and label $S\cup U$. Its differential is
the alternating deletion of an element of $U$, ordered top to bottom.
There are labelled chain homotopy equivalences

$$
H^3 C\simeq C[4],\qquad H(D K_S)\simeq K_{S^c}.
\tag{1}
$$

To prove the first, treat one row at a time. The horizontal steps on
distinct rows commute up to isomorphism by permuting the new edges,
with the orientation sign on generators containing both. On one bit,
write $L\subseteq C$ for the subcomplex with the bit absent. One step
replaces $L\subseteq C$ by $C\subseteq A=C\oplus s_1L$. Three successive
steps give

$$
A=C\oplus s_1L,\qquad B=A\oplus s_2C,\qquad E=B\oplus s_3A.
$$

Each added summand has differential $d(s_i u)=u-s_i du$. In $E$ the
new bit is present just on $s_3 A$. The projection $E\to sC$ sends
$s_1 l\mapsto sl$ for $l\in L$, $s_3 x\mapsto sx$ for $x\in C$, and
all other generators to zero. This is a labelled chain map with the
original bit on $sC$. Its kernel is freely spanned by the pairs

$$
s_2 x,\ d(s_2 x)=x-s_2 dx,\qquad
s_3s_1 l,\ d(s_3s_1 l)=s_1 l-s_3l+s_3s_1 dl
$$

for basis elements $x$ of $C$ and $l$ of $L$. Together with $s_1 l$ for
$l\in L$ and $s_3x$ for $x$ outside $L$ these give a labelled integral
basis. In fact one recovers $x$ from $d(s_2x)$ and the $s_2$ generators,
and $s_3l$ from $d(s_3s_1l)$ and the $s_1,s_3s_1$ generators, always
using only contained labels. The two members of each kernel pair have
equal labels, so cancelling them proves the one-bit equivalence.
The four rows give (1).

For the second identity take the tensor product over rows. Its usual
graded differential gives the indicated alternating signs. With degrees
negated, the transpose differential on the tensor product has the same
Koszul signs as the tensor product of the transposes. A horizontal step
on a factor agrees with the corresponding step on the tensor product by
moving its new edge past preceding factors with the graded sign. On a
row in $S$, duality turns the fixed occupied generator into one free
endpoint, so $H$ produces an optional cube bit. On a row outside $S$ the
dual is a generator of size zero and label one mapping to one of size
$-1$ and label zero. After $H$, the old pair now has both labels zero
and cancels. The new generator has size zero and label one. This gives
the claimed complementary cube.

## 3. A bound for future columns

Define $W(S)$ to have D on $S$ and R elsewhere. For every $m\ge0$,

$$
H_k(T^m K_{S^c}[r])\ne0
\quad\Longrightarrow\quad
4m-3k\le V(W(S))-3(|S|+r).
\tag{2}
$$

Here $V$ is the table of the support theorem. For $m\ge1$ realize
$K_{S^c}$ by a leaf edge on each of the available old endpoints in $S$.
The other old endpoints are blocked. Each old leaf competes at its old
endpoint with just the crossing edge into column one. The leaf rule
from the support proof forces that crossing edge, shifts size by one
and deletes its new endpoint. The other rows retain their own leaf
pairs throughout. After all these operations one has the graph with
first word $W(S)$ and size shift $|S|$. Apply the link bound with empty
face, which implies integral homology vanishing below the stated size.
For $m=0$ the cube is acyclic unless $S$ is empty, and in that case
$V(\mathrm{RRRR})=1$ suffices.

## 4. Truncation at a specified weight

For a state $(C,t)$ we seek $H_k(T^m C)$ at all $m\ge0$ with
$4m-3k=t$. Start a truncation by setting $Z=D(H^2 C)[4]$. By (1),

$$
H(DZ)\simeq C.
$$

Consider a labelled chain map $f:Z\to K$ where $K$ is a direct sum of
terms $K_S[d]$ satisfying

$$
V(W(S))-3(|S|-d)<t.
\tag{3}
$$

Replace $Z$ by the mapping fiber $Z'=Z\oplus K[-1]$ with

$$
d(z,u)=(d_Z z,fz-d_K u).
$$

The underlying graded sequence splits with labels. Dualizing and
applying $H$ gives an exact sequence

$$
0\longrightarrow H(DZ)\longrightarrow H(DZ')
\longrightarrow H(DK)[1]\longrightarrow0
$$

up to the harmless sign isomorphism for a shift. By (1) and (2),
$T^m H(DK)$ has zero homology in sizes $k,k-1$ on the target line,
since their weights are $t,t+3$. Applying $T^m$ to the exact sequence
and using the long exact sequence proves

$$
H_k(T^m H(DZ))\cong H_k(T^m H(DZ')).
\tag{4}
$$

Thus we can iterate this replacement and return $H(DZ')$ at the end.
At each step equal-label unit cancellations are allowed.

The checker uses masks in order $0,\ldots,15$, encoding rows by
$1,2,4,8$. At mask $S$, take a term $K_S[d]$ for each generator of
size $d$ with that label satisfying (3). Send each such generator to
the bottom of its own cube. Send every other generator at label $S$
and every generator at a label not containing $S$ to zero. At a strictly
larger label $L$ and in increasing size, form $f(dx)$ and insert the
least bit of $L\setminus S$ as a first exterior factor, with zero for
a repeated bit. On each cube this insertion contracts its restriction
to labels contained in $L$. In the finite calculation the checker
verifies the map condition directly, including at label $S$, by testing
the square of the raw fiber differential over $\mathbb Z$. Thus no
general assumption of minimality or existence of the maps is needed.

## 5. Finite closure and evaluation

Start at $(J_{\rm all},1)$. From $(C,t)$ pass to $(TC,t-4)$, truncate
at weight $t-4$, and split the resulting differential into connected
components ignoring arrow direction. A component whose minimum size is
$r$ is translated down by $r$ and receives target $t-4+3r$. This follows
by substituting $k-r$ for $k$ after removing the shift. A state is
reused only when its target and its entire signed, numbered labelled
matrix agree. At zero remaining columns its output is the rank in size
$-t/3$, or zero for a noninteger size. After forgetting labels the
checker cancels unit pairs and requires the **whole** remaining
differential to vanish, so every such output is free over $\mathbb Z$.
Equation (4) and induction on the remaining length prove the same
freeness throughout.

Run the following from the repository root.

~~~sh
python3 experiments/verification/check_four_row_support.py
python3 experiments/verification/check_four_row_bottom.py
~~~

The [checker](../../experiments/verification/check_four_row_bottom.py)
closes with $N=54$ states, the largest with 80 generators. Write $A$
for the transition matrix counting components with multiplicity, $e$
for the starting row and $c$ for the output column. Put $b_n=eA^n c$.
This is the desired rank at $4n-3k=1$, with zero when no such integer
$k$ exists. The checker obtains

$$
(b_1,b_4,b_7,b_{10},b_{13})=(1,6,15,27,43)
$$

and computes the columns $A^j(A^3-I)^3c$ for $0\le j\le5$. Their
numbers of nonzero entries are $2,2,1,1,1,0$. In particular

$$
A^5(A^3-I)^3c=0 .
$$

Multiplication on the left by $eA^{n-5}$ gives
$b_{n+9}-3b_{n+6}+3b_{n+3}-b_n=0$ for every $n\ge5$.
The values $b_7,b_{10},b_{13}$ determine the stated quadratic on
$n=3q+1$ for $q\ge2$. $\square$
