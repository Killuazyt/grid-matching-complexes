# Referee report on *Matching complexes of three-row grids*

**Verdict.** I found no mathematical defect requiring correction in the written algebra of the 1 January 2027 draft. The ten-column obstruction and the all-length integral homology calculation stand independently of the realization argument. With the geometric steps in Sections 6–7, the stated wedge decomposition and the attachment theorem follow. I checked the frozen TeX and wrote fresh integer calculations. I did not consult the cited software, formal proofs, earlier reviews or external sources. This review makes no finding about publication history or priority.

## Two independent obstructions

In `signed.tex:5–65` the empty matching contributes the required minus sign to reduced Euler characteristic. The compressed transfer sums over the **incoming** orbit for one fixed outgoing mask. My vertex-deletion and column counts agree coefficientwise through length 40, including the totals 47,177,097 and 16,841,658,983,944 at 10 and 17. I recovered the displayed vector at 16, the first negative value $-320$ at 17, and the stated cofactor and determinant.

In `witness.tex:22–30,67–116` the antiprism sides and two triangulated caps are valid matching faces. The three marked triangles leave respectively $b_1,c_3$, $c_5,b_7$ and $a_9,c_8$. The paths add $a_3,a_6$. These eight uncovered vertices are independent. The joining sphere has dimension $3(2+1)+2(0+1)-1=10$ and $12^3 2^2=6912$ top faces. The private edges give a diagonal integral pairing. At a word mismatch with a single column, the marked horizontal crosses a cut unused by the later sphere. Thus deleting the earlier facets preserves the later punctured spheres, including across different dimensions. The count $2^j\binom{n-9j}{j}$ follows.

**A short independent check of the exact threshold.** The accompanying `deletion.py` reconstructs the CW counts of `verification.tex:126–150` without a supplied deletion table. Number vertices by columns. Pick the lexicographically first or last edge $e$ of $S$ and permute its intersecting neighbors $f_1,\ldots,f_m$. Each ordered choice yields the valid candidate

$$
z\sum_{i=1}^m U\bigl(S\setminus(\{f_1,\ldots,f_{i-1}\}\cup N[f_i])\bigr).
$$

This iterates the manuscript's deletion rule until $e$ is isolated, leaving a cone. Select one **whole** candidate of least total cell count. With the empty-set and cone conventions, 11,288 distinct sets suffice. At lengths 1 through 9 the outputs are $a_nz^n$ with $a_n=1,2,5,9,16,31,55,94,163$. At ten the output is $273z^{10}+2z^{11}$. The two detected classes force the only possible boundary matrix to vanish. Hurewicz in degree nine then kills both attaching maps. This verifies the first ten homotopy types without the infinite transition argument.

## Integral transitions

- **Conventions and cancellation** (`chains.tex:3–30,54–91,107–171`). The size grading, forbidden first horizontals and vertical-first orientation reproduce the augmented complex. The factor $(-1)^a$ on the cone of a degree-$a$ map is essential. The translation factor $(-1)^{r|H|}$ and the reversal sign $(-1)^{\binom{|H|}{2}}$ on horizontal edges preserve the stated conventions. Replacing $d_X\ell$ by $d\ell$ is unimodular in increasing horizontal size. In the quotient a degree-zero boundary becomes $+\partial\ell$, while old degree two has no surviving representatives. This gives exactly $(-1)^q\pi\partial i+\pi\partial h\partial i$. The chain section $(-h_K f,1)$ has the correct sign. In the pair lemma $z+a$ is a cycle, and the two stated hypotheses suffice integrally.

- **Bases** (`states.tex:33–93,159–210`). In residues $0,1,2$ of $k=3m+\lambda$, the triples $(p,l,s_k)$ are $(2m,0,2m)$, $(2m+1,1,2m+1)$ and $(2m+1,0,2m+2)$. The relations eliminate distinct unit coordinates. The fillings $a_i$ then map to the vertex basis. In $A$ the vertex $v_0$ survives with label 2 at residue one. In $B$ it is absent there, and $g_0=\gamma_1$ is a closed generator of label 5. This distinction gives the claimed $w$ bases and $[\beta_i-a_i]=w_{i-1}$. At mask 6 in $B$, consecutive differences together with $-w_l$ span integrally even for $l=1$. Mask 5 misses just $w_{-1}$ when that class exists.

- **Horizontal signs** (`states.tex:95–157,212–283`). For the negative two-bit representatives of $A$, the ordered fillings are $g_i,\beta_i,a_i$ at bits $1,2,4$. Subtracting the later filling from the earlier one gives the three displayed boundaries. At residue zero the missing middle filling and first deletion together give $w_0-z,w_0,z$ at index zero. At residue one only the middle pair $b'_0$ occurs. In $B$, the first deletion of $u_i$ has signs $+,-,+$ and the second gives $(\beta_i-g_i,g_i-a_i,a_i-\beta_i)$ before reversing the singleton representatives. For $u_0$ at residue zero the unprojected triple is $(-g_0,g_0-a_0,a_0)$. The specified $L_6$ filling yields $(-w_0,w_0,0)$, hence $e_1(w_0)-e_2(w_0)-z$. Both written lifts of the residual $z$ have exactly zero boundary. The index changes $i+1,i,i+1$ match the next residues, including $p=0$.

- **Vertical and exceptional terms** (`states.tex:147–157,285–315,317–425`). The retained ends in $A$ give basis isomorphisms in masks 3 and 6. The two displayed surplus-pair identities in $B$ give integral triangular changes, skipping the exceptional $\gamma_1$ when necessary. Both families leave $s_k$ copies of each indicated type. For $C_0$ only horizontal mask 4 survives. For $k>0$ each run has length at most two and consecutive old vertices share exactly one run. The new path has $k+1$ vertices with $\lceil k/3\rceil$ of color 2. After retaining one cone the surplus is $c_k$. For $J_3$ subtracting $e_4$ is allowed at mask 6. For $D,E,G$ the surviving horizontal masks are respectively $\{5,6,7\},\{0,1,2\},\{0,1,3,4,7\}$. In $G$ I obtain $\delta y=0$, $\delta u=y+a-c$, so adding $\mathsf{v}_3c$ to $u$ leaves $y+a-\mathsf{v}_3w$ as required. These checks cover the fixed inputs and all residues. Reflection and the labelled homotopies allow iteration on every reached summand.

## Generating functions and returns

There is a direct check of `introduction.tex:33–89` and `series.tex:20–84` using the potential in `continuations.tex:26–54`. For every nonacyclic endpoint its homology is in degree $a(X)$. On each arrow the shift minus one plus the potential change is exactly the indicator of a return to $J_7$. Thus the excess is the number of returns even for paths ending elsewhere. Set $D_*=1-x-x^3$. The terminal segment with no further return contributes

$$
H=1+xb+2x^2s\,(1+x^2+x^3+x^4b)/D_*.
$$

After reaching $J_3$ up to reflection, the loops have lengths one and three. The four numerator terms terminate at $J_3,E,G,B$ respectively. A first return contributes $tW$ with $W=2x^7sc(1+2xs)/D_*$. Unique concatenation gives $F=H/(1-tW)$. Using $Ls=x+x^2$, $Lb=1+x+x^2-x^3$, $c=xs$ yields $H=P/Q$ and $W=R/Q$. Here $H$ has strictly positive coefficients and $W$ has nonnegative coefficients starting at $2x^{10}$. This proves the exact cutoff, the leading multiplicities $2^q$ and $b_{m+10,j+1}\ge 2b_{m,j}$. It distinguishes the ten returns at length eleven from the twelve excess-one classes. I verified all displayed table entries, $P\det(I-xB)=L(Q+R)$ and both cleared numerators.

## Geometric implications

On each width-two transition line the small **source** has all degree-$(d+2)$ labels equal to 7 and $H_d$ zero there (`geometry.tex:23–94,178–227`). The comparison's initial two-sphere accounts for three suspensions relative to simplicial dimension. For $n\ge3$, simple connectivity and the vanishing already proved give $(n-2)$-connectivity. The Freudenthal range includes the endpoint at $n=3$ (`geometry.tex:129–176,229–307`). For the attachment argument (`continuations.tex:56–128`) I checked both suspension bounds and the strict compression inequality. The bound $(a+c+2)-(h+r-1)$ equals one exactly for $\ell=11$ and even $r$, including $r=0$.

A further direct consequence of `witness.tex:90–116` and `continuations.tex:130–144` holds for every $\ell\ge10$. Restrict to words ending in a signed ten-column block. Every marker covers the last column, so its link after arbitrary attachment is precisely $T=\mathcal M(H)$. Distinct markers are grid facets and have disjoint sets of cofaces. The same ordering preserves each later punctured sphere joined with $T$, a contractible subcomplex containing the attaching locus. Restoring the cofaces in reverse order therefore splits off simultaneously

$$
2^j\binom{\ell-9j-1}{j-1}
\quad\text{copies of}\quad \Sigma^{\ell+j}T,
\qquad 1\le j\le\lfloor\ell/10\rfloor .
$$

Use the manuscript's edgeless convention. This lower bound attains the full highest return count $2^q$ at $\ell=10q$, without identifying the chosen maps.

## Scope of verification

The companion `audit.py` checks signed counts, polynomial identities, ranks and the alternating cell counts at all eight exact labels. The latter are affine in the quotient of $k$ by three for each fixed residue, treating $C_0$ separately. Two values per residue suffice for this necessary consistency test. The raw totals $99861+128337+60441+82=288721$ and the 19,248 position pairs agree with `verification.tex:51–104`. The gap-shortening argument works under the stated entry law and parity extension. Inserting $d$ blanks between two pairs of blanks leaves at least two blanks on the opposite side of any old intermediate position. Repeating at the same cut adds the same terms, proving zero second difference. Verifying that the external arrays satisfy that law lies outside this review.

For `verification.tex:61–72`, projection to the 85 chords of a lexicographic spanning tree identifies the integral cycle lattice of $\mathcal M(K_7)$ with $\mathbb Z^{85}$. My 84 unit substitutions leave only coordinate $(27,35)$, with relation gcd three and marked cycle coordinate $+1$. This independently confirms the torsion example. The reported historical matrix replays and Lean runs remain external checks. No step of my verdict assumes them.
