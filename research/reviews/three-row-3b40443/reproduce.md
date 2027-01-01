# Reproducing the independent checks

These scripts accompany [the mathematical report](report.md) on *Matching complexes of three-row grids*, revision `3b40443e5e81594a7e1abd802d9abd016298e7d0`. They implement the definitions and finite checks independently of the repository's programs. They run entirely from this directory, using only the Python standard library. They do not read a checkout of the paper or use network services.

## Run

Use Python 3.9 or newer with assertions enabled. The included [reference log](checks.log) was produced using CPython 3.9.6. From this directory run

```sh
python3 -B run_checks.py
```

The runner stops on the first failed check and returns a nonzero status. A successful run ends with `All selected checks passed.` To compare the complete output with the reference log, use a fresh file.

```sh
python3 -B run_checks.py > replay.log
diff -u checks.log replay.log
```

The full run took about 26 seconds on the review machine. For a narrower run, pass one or more module names in the desired order.

```sh
python3 -B run_checks.py series witness grid
python3 -B run_checks.py lists relations mixed
python3 -B run_checks.py boards k7
```

All eight tests are included by default. Exact logs may depend on the Python version because the two sampled tests use the standard library's seeded random generator and because elimination order can affect intermediate basis sizes. The scripts test the mathematical agreements directly.

## What each module checks

| Module | Scope |
|---|---|
| [series.py](series.py) | First-vertex matching polynomial for lengths 0 through 50, the signed orbit matrix, cleared polynomial identities and both binomial formulas through length 80. |
| [witness.py](witness.py) | The antiprism, ten- and twelve-column layouts, private edges, seams, two 6,912-term signed cycles and the three-column links. |
| [grid.py](grid.py) | Two edge orders through length 15, complete raw enumeration through length 5, and 375 individual transition tests with 27 homology comparisons each. |
| [lists.py](lists.py) | Integral inverse basis changes, acyclic discarded subcomplexes, the two lengthening maps, their commutation and the two tables of variable entries. It uses the allowed mask throughout, including for the path family. |
| [relations.py](relations.py) | The endpoint recurrence below, for all 417,199 relations on $\mathbb F_2^4$ and 2,340 samples on 13 other abelian groups. |
| [mixed.py](mixed.py) | The actual mixed chain image before the list reductions. It compares all three maps for thirty pairs of attachments, three families and eleven indices each, a total of 2,970 homology length vectors. |
| [boards.py](boards.py) | The rank formulas for targets and images against direct integer computations for 2,704 independent-vertex boards with lengths counted separately. |
| [k7.py](k7.py) | Integral reduction on the 232 augmented faces for $K_7$ and the two order-three classes detected in the image for seven joining patterns at length ten. |

[complexes.py](complexes.py) implements sparse integral cancellation and graph-edge insertion. [families.py](families.py) constructs the manuscript's predicted state bases and transition paths. The edge-insertion algorithm has no dependence on the state definitions. As in the paper, the empty matching has size zero and homological dimension $-1$. A mask uses row bits 1, 2, 4. In the attachment tests the exterior vertices use distinct higher bits.

## Method details

### Integral reduction

For a unit entry $d(i)=w j+u$ with $w=\pm1$, the reduction removes $i$ and replaces $j$ by $-wu$. The two labels must be identical while any future edge can depend on them. For the absolute test at mask $s$ we retain cells with labels contained in $s$. For a relative test we then remove cells in the smaller mask. In these final unlabelled complexes the routine that reports free ranks requires every residual boundary to be zero. It will stop if a nonzero block survives. The $K_7$ calculation separately tests its expected nonzero block.

The 27 tests are the eight absolute sublevels and the nineteen strictly nested pairs. They give a finite consistency check on the diagrams. The proof of a compatible integral equivalence for every index uses the basis calculations in the paper.

### Endpoint recurrence for Lemma 9.8

Let $B\le X^2$ be a relation on a finite abelian group, with coordinate images $P,Q$ and horizontal axis subgroup $A=\{x:(x,0)\in B\}$. The two proposed starting indices are $d(P\cap Q)$ and $1+d(P/A)$, since first-coordinate projection identifies the two-axis quotient $J$ with $P/A$.

In degree $m$ let $R_m:B^m\to X^{m+1}$ send the successive pairs $(x_i,y_i)$ to

```math
(x_1,y_1+x_2,\ldots,y_{m-1}+x_m,y_m).
```

Use $\ker R_0=0$. Define $E_0=\{0\}$ and $E_{m+1}=\{y:(x,y)\in B\text{ for some }x\in-E_m\}$. The set $E_m$ contains the reachable final values when each coordinate except the last is zero. Every attainable final value has exactly $|\ker R_m|$ lifts. Thus

```math
|\ker R_{m+1}|=|\ker R_m|\,|E_m\cap A|.
```

The cokernel has order $|X|^{m+1}|\ker R_m|/|B|^m$. The reachable sets form an increasing sequence that is stationary after the first equality. This gives an exact test of where the log-order becomes affine without using either proposed bound to decide when to stop. The binary test enumerates subspaces by reduced row echelon bases. The other relations use seed `20270101`.

### Mixed coefficients

The three maps are inclusion, projection and the connecting map to the signed suspension. For a map $f:S\to T$ the pullback sits in two copies modulo $p^{a+e}$ after multiplying the first coordinate by $p^e$. Its incoming image is generated by

```math
(p^e d_S x,d_T f(x)),\qquad (0,p^a d_T y).
```

Each unit pivot modulo $p^N$ contributes $N$ to the base-$p$ log-order. After all these pivots are removed, divide the residual block by $p$ and continue modulo $p^{N-1}$. For each chain degree subtract both adjacent image lengths from the chain length given by the short exact sequence. The run uses seed `5921` and records every sampled pair as lists of endpoint bit masks. It checks the common three-step increment for $K\le k\le K+6$, where $K=\max(1,\lfloor(M-1)/2\rfloor)$.

### Image torsion at ten

The $K_7$ test first separates connected components of the labelled grid differential. Two components have nonzero homology in size eleven. They remain separate after extension by all the exterior matchings. For each component, lift source cycles modulo three in size fourteen, take their integral boundaries and divide by three. These are integral cycles in size thirteen killed in homology by three. Appending them to the target boundary increases its rank modulo three by one for each component. A linear functional on the resulting quotient gives a left inverse on each order-three subgroup. The two components therefore detect a split $(\mathbb Z/3)^2$ in homological dimension twelve.

## Scope

The saved programs cover all the numerical checks described in the report. The geometric argument, the all-index transition proof and the proof of the uniform cutoff are mathematical checks in the report. These programs do not formally verify those arguments or any external compilation.
