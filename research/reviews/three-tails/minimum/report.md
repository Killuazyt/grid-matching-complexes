# Referee report on the minimum size of a fixed tail

**Verdict.** All three claims of [the path argument](../original/path.md) hold. The minimum formula extends unchanged to every nonzero abelian coefficient group. The proof can be shortened by treating the triangle first.

Fix $n\ge1$ and a nonzero abelian group $D$. For a fixed finite simple tail $H$, allow all boards $F$ joining the three last-column vertices to $V(H)$, ordered by inclusion. Put $X_F=\mathcal M(G_n\sqcup H+F)$. The subfunctor under consideration is the actual graded image of $\widetilde H_*(X_\varnothing;D)\to\widetilde H_*(X_F;D)$. Count isolated vertices in $H$. The minimum number of vertices for which this subfunctor admits no degree-preserving natural retraction is
$$
 m_D(n)=
 \begin{cases}
 2& n=1\text{ or }n\ge11,\\
 4&2\le n\le7,\\
 3&8\le n\le10 .
 \end{cases}
$$
For the zero group no obstruction exists. Different lengths may use different homological degrees.

## The two three-vertex tails

The labelled chain decomposition transports the whole inclusion arrow naturally in the board, also for $n=1,2,3$, by **exterior.tex**. Thus the image is a sum of state images. A putative retraction restricts to one state by including the state and projecting to its image. Positive constructions combine by direct sum.

For $K_3$ the answer is positive at every length. In **triangle.md**, the pair and triple calculations give a natural chain model. A pair lies in exactly one possible triple. Consequently the old terms can be removed from each triple column with an unfilled face by changing one pair generator at its own board. Only $B_k$ with $k\ge1$ has columns whose three faces are all filled. Those columns give relations entirely within the old group. Projection onto the resulting old image in the relevant degree, and zero on the new top homology, gives a natural retraction for every $D$. The source itself need not inject.

The first possible $J_3$ or $J_6$ occurs at length three. Reaching $B_1$ requires five further steps through $D,E,G,B_0$. Thus through length seven the triangle's old source injects with a left inverse even at the full board. Complete $P_3$ to $K_3$ and map each path board into that full triangle board. On old sources this adds a third point to a discrete two-point complex, with a left inverse sending that point to either original point. Composing the two left inverses gives compatible left inverses at every path board. This replaces the separate positive-case cochain construction.

For every $n\ge8$, exit $A_{n-7}$ to $J_3$ and then proceed to $B_1$ as above. The multiplicity is positive and the translation is $n-1$. In this summand, write $v=v_1,\ t_1=\alpha_1,\ t_2=\beta_1,\ t_4=\gamma_2$. Their boundaries are $v$ and the classes of $t_2-t_1,t_4-t_1$ are $w_0,w_1$. Put $a=zx,\ b=zy$ in the path, with centre $z$. Start at $g=(2,z)$ with $\eta=(g-b)(t_4-t_1)$. Add $f=(1,x),h=(4,y)$ in the first branch, interchanging $x,y$ in the second. Direct deletion gives
$$
 \partial(fghv-fg t_4+fh t_2-gh t_1)
 =h(t_2-t_1)+f(t_4-t_2)-g(t_4-t_1).
$$
A leaf join can be replaced on its cycle by its disjoint tail edge. The respective images of $[\eta]$ are $(a-b)w_0$ and $(a-b)(w_1-w_0)$.

In either branch complete the tail to $K_3$ without adding joins. There is only one triple and its sole $B_1$ relation is
$$
 (q_h-q_f)w_0+(q_f-q_g)w_1 ,
$$
with $q_g=xy$ and $q_f,q_h$ the two original tail edges. The coefficient on the new coordinate $(xy-b)w_1$ is $-1$. The original path source therefore injects as a direct summand in this quotient over every $D$, and hence injects at the original branch. This replaces the branch detectors. For any $0\ne z'\in D$, the old $w_1$ coordinate of a natural retraction on $z'[\eta]$ would have to be both zero and $z'$. This contradiction is in simplicial degree $n$.

The proposed path cochains also check directly. The pair equation is $\Theta(ee'\partial t)=\Theta(et)-\Theta(e't)$, and each free pair has a unique completion. In $B_1$ the exceptional $\gamma_1$ has label 5, so it supplies no extra singleton filling. In the proposed triangle section the sign of the relative generator is negative. Expanding the displayed completed-triple primitive gives precisely the stated cycle. No inversion of 2 or 3 is needed in these arguments.

## Minimum over all fixed tails

With no exterior vertex there is only the identity board. With one vertex there is no disjoint joining pair. In $J_a,E$ every degree-zero class comes from the old state. In $G,B_k$ the same holds in degree one because the two-bit restrictions have zero degree-zero homology. In $A_k$ the single-join quotient has no degree-two homology and has free degree-one homology. The integral left inverse at the largest board can be realized by dual cocycles and restricted to every smaller board with any coefficients. Other states have zero old image.

For edgeless tails at $2\le n\le10$, **split.tex** supplies the compatible based retractions onto the surviving spheres. The old source is a wedge of spheres. Its discarded integral generators map to zero and therefore also map to zero with coefficients in $D$, by naturality of the coefficient change taking $1$ to each element of $D$. The retained spheres have the compatible left inverses given there. This proves the lower bound for all $D$ without assuming that tensoring commutes with arbitrary homological images.

At $n=1$ or $n\ge11$ a terminal $A_0$ occurs, initially or immediately after a return at $n-1$. With two isolated vertices, begin at a centre-row join $g$ to one vertex. The old difference $\nu-\mu=(\nu-gv)+(gv-\mu)$ survives with a primitive detector when adding either outer-row join to the other vertex. Each summand on the right dies in one of these two enlargements. Thus no retraction exists with any nonzero coefficient. A tail with exactly one edge has contractible old source, irrespective of its isolated vertices.

On three vertices the only remaining simple tails are $P_3,K_3$. The preceding results establish the lower bounds and give the three-vertex upper bound. For $2\le n\le7$ use the fixed four-cycle of **obstructions.tex**, in $A_{n-1}$. In its notation the forced equation is $E=2U$ on two independent old coordinates $w_0,w_1$, precluded by any nonzero coefficient on $w_0$. The exceptional four-cycle discussion at $n=1$ is unnecessary here. This proves the formula.

## Reproduction and limits of the checks

From this directory run the following commands with Python 3.9 or newer and assertions enabled. The first runs everything. The others select subsets.

~~~sh
python3 -B verify.py
python3 -B verify.py --part raw --raw 10
python3 -B verify.py --part triangle
python3 -B verify.py --part minimum
~~~

The full run on system Python 3.9.6 took 14.81 seconds of wall time. See **verification.log** and **runtime.log**. The script uses only the standard library, no project implementation or precomputed matrices.

* Direct grid checks build each column by enumerating its horizontal and vertical matchings and cancelling only unit pairs with equal row masks. No terminal identities are used in that construction. It checks the two full boards through length ten, the two path branches and their union, and eight additional partial boards per tail at lengths seven through ten. At seven the path source rank is 55 with no loss. At eight its rank is 94, each branch is split injective, the union of their subcomplexes loses rank 2, and the full board loses rank 4. The test uses the union of the two subcomplexes. It equals the complex of the union board in this instance because each new outer edge conflicts with both new outer edges from the other branch.
* The direct full triangle computation gives order-three multiplicities $2,8,18$ at lengths $8,9,10$ respectively. Literal path counts with size shifts agree with the torsion series through length 60.
* Independent terminal matrices check both tails on all 512 boards for 31 states. For the triangle, the script also checks the signed lift identities and all 2,304 one-edge inclusions for each state. It tests the original path cochains, 14,024 edgeless cases with 60,204 inclusions, the two-vertex obstruction and the square identities through $A_9$.
* Elementary unit elimination is followed by integer Smith reduction using a nonzero maximal minor as modulus. Each nonzero invariant divides that minor. The code checks both routines against determinantal divisors on 200 small matrices. These finite tests support the proofs and do not replace the argument for unbounded lengths.
