# Referee report on the labelled column certificates

I checked the 17 files against the supplied SHA-256 manifest for revision `e81b142637977453a22a7dd371bb87eaf3a50f98`. This was an offline source audit with an independent finite reconstruction. I did not repeat the full Lean build. Statements about what the kernel establishes presuppose a successful clean, unrestricted replay.

**Verdict.** I found no mathematical defect in the correspondence with the eight lines of `states.tex:11–29`. The certified matrix identities, model comparisons and counts suffice for every unshifted input, with a short written argument below. The main qualification concerns scope. For the three infinite families the full column equivalence requires lifting the horizontal contraction over both vertical cones. The Lean conclusions stop before this step. Calling the result a kernel proof of the entire proposition, of the grid homology calculation, or of the homotopy classification would overstate it.

## Scope of the formal results

- `ColumnConclusion.lean:42–60` supplies both sets of 15 hypotheses. The generators in `lean_proof.py:15–58` and `lean_models.py:7–29` emit 19,248 individual slot tests and 5,625 guarded pattern tests with `decide +kernel`. The latter include codes which fail the guards. The full invocation in `replay_lean.py:54–73` is needed to assemble the closed theorems. I found no proof placeholders, new axioms or native decision shortcuts.
- `all_equations` quantifies over every state, both positions in range, arbitrary row and column codes, and all 16 tests. The five differential matrices $X,Y,Z,W,B$ square to zero. I use these letters also for their underlying complexes, with the final object $B$ distinct from the family $B_k$. The maps $J:Z\to Y$, $Q:Y\to Z$, $M:B\to W$, $I:W\to B$ are chain maps. The remaining equations are
  $$
  QJ=1_Z,\quad JQ+YK+KY=1_Y,\quad KJ=QK=K^2=0,\quad IM=1_B,\quad MI=1_W .
  $$
  Here $K$ has degree $+1$. Multiplication uses integer sums over all intermediate positions and codes $0,\ldots,49999$. The identity tests project onto the live cells of the designated object. The unused coordinates contribute zero (`ColumnTables.lean:18–54,398–413`, `ColumnEquations.lean:15–43,192–266`, `ColumnStatement.lean:100–109`).
- `all_sublevels` gives these equations for each mask restriction. A nonzero arrow lands at a submask of its source, so retaining the source retains every intermediate term in a product. This includes the homotopy. The same maps work simultaneously at all eight levels (`ColumnRestriction.lean:11–92`).
- `all_models` compares the multisets of named cells and signed differential arrows at every ordered pair of positions. It does not prescribe how the witness maps were derived. Output decompositions, padding and tallies are separate theorems in `ColumnCounts.lean:44–86,170–194,242–296`.

## Vacuity and decoding

For $k=3t+r$, the array length for $A,B$ is $2t+2$ at $r=0$ and $2t+3$ at $r=1,2$. The guards admit all lengths from 2 or 3 respectively. For $C_k$ with $k>0$ the length is $k+1\ge2$ and has residue $r+1$ modulo 3. The six single inputs have length 1, including $C_0$ separately from positive multiples of 3. Thus every state has positions and satisfies the applicable guards (`ColumnStatement.lean:15–98`, `ColumnModels.lean:513–578`).

The cutoff concerns array length. An insertion of one period preserves individual layer data in a gap of length two. For products its first difference stabilizes in a gap of length four. Above $11+6d$, two positions leave a gap of length at least $4+2d$, so two shorter instances force the third. This yields bounds 17 and 29 (`MarkedGap.lean:91–148,175–226,268–303`, `ColumnTables.lean:300–380`). The distinct model check uses the shortest representative. It preserves the length truncated at 3 and its residue, hence all admission tests. The row offset and required endpoint data also survive (`ColumnModels.lean:367–492`).

One decoding detail matters. A wire omits the degree and mask, and an invalid dictionary index defaults to zero. At a diagonal site the encoded object/type pairs are strictly increasing. All required names are positive by construction. The cell permutation therefore rules out that default on live cells. Dictionary injectivity now makes each name unique within its site and object. Typing forces both endpoints to be live. Thus the wire permutation recovers the full signed differential, with multiplicities. The row determines whether a face lies at the source or its predecessor. All other rows have no faces. At site zero a separate test excludes a missing predecessor (`ColumnTables.lean:206–217,382–413`, `ColumnModels.lean:43–68,301–365`). This inference from the formal statements is a written argument.

## Comparison with the manuscript

- In $A,B$, site $j$ carries $v_j,\alpha_j,\beta_j$ when present, and `g` means $\gamma_{j+1}$. The relation therefore takes its positive gamma term from the previous site. For residue 1, $A$ has $v_0$ of mask 2, while $B$ omits $v_0$, retains $\gamma_1$ of mask 5 with zero boundary, and has $d\alpha_1=v_1$. Both ends of $B$ can occupy one site at $k=0,1$ with distinct symbols. Only residue 2 has $\beta_0$ (`ColumnModels.lean:87–107`, `states.tex:33–67,158–181`).
- The positive paths start with colours $4,1,2$ for residues $1,2,0$, with edges oriented current minus previous. The full-mask filling is at site 1 for residue 0 and site 0 otherwise. Both choices are valid and have colour different from 2. The special $C_0$ is the pair $7\to3$ with coefficient $+1$ (`ColumnModels.lean:109–136`, `states.tex:308–326`).
- In $D,E,G$ the respective top boundaries are $e_4-e_3$, $x_6-x_5$ and $e_1-e_6$, with the lower cells and masks of `states.tex:360–373` mapped literally in `ColumnModels.lean:117–136`.
- Horizontal deletion number $j$, starting at zero, has sign $(-1)^{q+j}$. The old boundary retains both sign and site offset. A vertical copy has mask $V\cup H$ and differential $y-s_Vdy$. The respective disjointness tests use the old mask against $H$, then $H$ against $V$. This agrees with `chains.tex:26–30,54–71` and `ColumnModels.lean:159–172`.
- For each parameter family the next principal state is shifted by one. Its array has at most one additional position, always empty if added. For $A,B$, put $a=[r=0]$, $g=[r=1]$, $n=p+2$. The two surplus intervals $[a,n-1-g)$ and $[a+1,n-g)$ each contain $s_k$ sites. The first supplies both isolated masks 3 and 6 in $A$. In $B$ the intervals separately supply pairs $7\to3$ and $7\to6$, including their degree-three cells. For positive $C_k$, omitting the one filling from the $c_k+1$ vertices of colour 1 or 4 leaves $c_k$ copies of $J_7[2]$. Distinct names and the listed boundaries exclude cross terms. All six exceptional outputs agree, including $G\mapsto B_0[1]\oplus C_0[2]$. For $TJ_7=A_0$ the raw basis already agrees up to renaming (`ColumnCounts.lean:73–114,162–194,216–296`, `ThreeColumnData.lean:8062–8086`).

## Completing the equivalence by hand

For the six single inputs $Y=T(X)$, $Z$ is the output, and $W,B$ are empty. The $J,Q,K$ equations suffice. For the other inputs $Y$ is horizontal, $Z$ is the principal output stripped of its ends, $W=V(Z)$ and $B$ is the whole output, where $V$ denotes adjoining the vertical copies (`ColumnModels.lean:174–200`).

On base cells leave each map unchanged. Extend $J,Q$ to the cones by $s_vx\mapsto s_v f(x)$ and set $\widehat K(s_vx)=-s_vKx$. Mask containment makes every term admissible. The two bare $Kx$ terms in $(d\widehat K+\widehat Kd)s_vx$ cancel, leaving $s_v(dK+Kd)x$. Hence
$$
 F=\widehat J M:B\longrightarrow V(Y)=T(X),\qquad
 G=I\widehat Q,\qquad GF=1_B,\qquad FG+d\widehat K+\widehat Kd=1_{T(X)}.
$$
This gives the direction required in `geometry.tex:213–220` on every sublevel. Translation and reflection still use `chains.tex:74–90`.

For ordinary homology, eliminate $\beta_i$ for $i\ge1$ and in $B$ also $L_6,R_3$ by unit pivots. The $a_i$ fillings cancel the vertices, leaving $p+1+[r=2]=b_k$ free degree-one generators in either family (`states.tex:80–88,183–189`). The path incidence differences and one filling form an integral basis of the vertices. The small complexes give the stated ranks directly. `ThreeRanks.lean:16–64` starts from the resulting ranks and recurrence. It supplies no derivation of these from the matrices. The grid interpretation and topological realization remain manuscript arguments.

## Independent falsification checks

`python3 -B semantic_check.py` reads the frozen table data and compares all 33 nonempty dictionary lists separately. It constructs the full column directly in edge order, composes the lifted witnesses, checks integer retraction identities on every sublevel and cancels unit pivots in the unlabelled inputs. All 46 transitions and 368 restrictions passed, including $k=24,25,26$ for $A,B$ and $k=29,30,31$ for $C$, beyond the respective cutoffs in every residue. Of 636 explicit table layers, 594 occur at actual states. The other 42 arise solely from the broader parity guards for $A,B$ (9, 6 and 6 per family). Three capped gaps and two marks give representative lengths at most 8 or 14 respectively for periods 1 or 3. A saturated gap at period 1 can take one extra position to restore parity. As a negative control, changing the vertical homotopy sign to $+1$ produced diagonal defect $-2$ at the vertical-3 copy of $(v_0,0)$ for $A_0$. These finite checks do not justify extrapolation on their own.
