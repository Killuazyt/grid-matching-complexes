# The Euler characteristic never vanishes, and the sharp sign window is 22

[PROVED, internal review] Write $a_n=(-1)^{n-1}\widetilde\chi(M(P_3\square P_n))$
for $n\ge1$, and $a_0=1$. A negative term refutes the prediction
of a wedge of spheres all in dimension $n-1$ at that length. There
is a sharp quantitative description of this elementary test.

* No term is zero. In fact $v_2(a_{12k-1})=4+v_2(k)$ for every $k\ge1$.
* The first positive run is $0,\ldots,16$. Every subsequent maximal
  run of either sign has length 20 or 21. Every window of 22 consecutive
  lengths sees both signs, and 21 would not suffice.
* Each sign has natural density $1/2$, even on every fixed infinite
  arithmetic progression of positive step. The limiting fraction of
  runs of length 21 among all runs is $\pi/\theta-20$, where $\theta$
  is specified below.

This supplements the [short proof](euler.md). It does not use the
homotopy classification. In the other direction a positive value does
not imply the predicted homotopy type.

## 1. An integer argument for nonvanishing

By the [six-state transfer](../../paper/signed.tex), with $E$ the
forward shift, $P(E)a=0$ for

$$
P(z)=z^6-2z^5-2z^3+4z^2+2z+1,\qquad
(a_0,\ldots,a_5)=(1,1,2,5,9,16).
$$

The constant coefficient permits integral backward extension, giving
$a_{-1}=0$. Iteration modulo 18 gives the following 48 residues, then
the initial six again. The recurrence proves periodicity.

~~~text
 1  1  2  5  9 16 13  1  4  1  1  0
 7  3 14  3  1  4 17 11  6  7 13 10
 7  7 16  9  7 12 11 15 10  7  5  8
 3  7  4  1  1  4 13  9 16  3 17  0
~~~

Thus an integral zero could occur only at $11$ or $47$ modulo 48,
both of the form $12k-1$. Put $D=E^{12}-1$. Modulo $P(z)$,

$$
z^{12}-1\equiv4(-19-47z-99z^2-13z^3-7z^4+35z^5).
$$

On the other hand the first six values of $Da$ are
$672,992,1344,1600,1360,-336$, all divisible by 16. The same holds
at **all** indices by the recurrence in both directions. Consequently
$D^ja$ is divisible termwise by $2^{4+2(j-1)}$ for $j\ge1$.
For $k\ge1$ expand

$$
a_{12k-1}=\big((1+D)^k a\big)_{-1}
          =432k+\sum_{j=2}^k\binom{k}{j}(D^ja)_{-1}.
$$

Here $(Da)_{-1}=a_{11}=432$. Since
$j\binom{k}{j}=k\binom{k-1}{j-1}$, every term in the sum has
valuation at least $4+v_2(k)+2(j-1)-v_2(j)>4+v_2(k)$.
The leading term gives the claimed valuation and finishes the argument.

## 2. Isolating the dominant pair

All decimals in the bounds that follow denote rationals. The three
upper half-plane roots lie in the open disks of radius $10^{-5}$
with centers

$$
1.767326+0.269470i,\quad -0.515014+1.111218i,\quad
-0.252311+0.380688i.
$$

Here are details to reproduce the isolation. Put $Q(z)=z^5-z^4-z^2+z$.
At each displayed center $c$, direct substitution (squaring moduli)
gives $|P(c)|<10^{-5}$, $3<|P'(c)|<18$ and $|Q(c)|<8$.
More precisely, in the same order the bounds for $|P'(c)|$ are
$(14,16),(16,18),(3,4)$ and those for $|Q(c)|$ are
$(7,8),(2,3),(0,1)$. On $|z|\le2$, the triangle inequality gives
$|P''(z)|\le832$ and $|Q'(z)|\le117$.
On the boundary of each disk the linear term $P'(c)(z-c)$
therefore dominates the constant plus the Taylor remainder,
whose modulus is bounded by $10^{-5}+416\cdot10^{-10}$.
Rouché's theorem gives one root per disk. The three conjugate
disks account for the other roots and all six are simple.

Write the first root as $\alpha=\rho e^{i\theta}$ with $\theta>0$
in the first quadrant. We have $\rho>1.78$, and all roots outside
this pair have modulus below $1.23$. The tangent is between
$269460/1767336$ and $269480/1767316$. Using
$u-u^3/3<\arctan u<u-u^3/3+u^5/5$ here gives

$$
0.15128<\theta<0.15134,\qquad 20.74<\pi/\theta<20.79.
$$

The generating function is $zQ(z)/P(z)$ at $z=1/x$.
Partial fractions give $a_n=\sum_{P(w)=0}C_w w^n$ with
$C_w=Q(w)/P'(w)$. The center bounds and derivative estimates above
give $|C_\alpha|>0.4$ and $|C_w|<0.4$ for the four other roots
outside the dominant pair. With $\beta=\arg C_\alpha$ we obtain

$$
\left|\frac{a_n}{2|C_\alpha|\rho^n}-\cos(n\theta+\beta)\right|
   <2(1.23/1.78)^n <0.003 \qquad(n\ge20).
$$

## 3. Lengths of sign runs

For $n\ge20$, a positive term has phase in a positive cosine
half-circle enlarged by $0.004$ radians at each end. The corresponding
statement holds for a negative term. This follows from
$\sin(0.004)>0.003$. Use unwrapped phases on the line. Successive
terms of one sign stay in a single enlarged interval since the gap
to the next such interval exceeds the step $\theta$. Thus a run
of length $L$ in this range has $(L-1)\theta<\pi+0.008$ and $L\le21$.
For a full run with both flanking terms also in this range, those two
terms must be in distinct intervals of the opposite sign. Indeed,
two flanking points in the same interval would place the whole run
inside it, and the first interior point is at distance at least
$\theta$ from both ends, outside either overlap of width $0.008$.
Hence $(L+1)\theta>\pi-0.008$ and $L\ge20$.
Direct recurrence through index 38 gives positives through 16,
negatives from 17 through 37, and $a_{38}=192567874>0$.
This covers the initial runs and proves sharpness.

## 4. Frequencies

The angle $\theta/\pi$ is irrational. Otherwise, in lowest terms
$\theta/\pi=h/k$, the ratio $\alpha/\bar\alpha$ is a primitive
$k$-th root of unity. Its degree $\varphi(k)$ is at most $6\cdot5$
by adjoining the first root and then a different root of the same
sextic. Four distinct prime factors would already give
$\varphi(k)\ge(2-1)(3-1)(5-1)(7-1)=48$. Thus
$k/\varphi(k)\le(2/1)(3/2)(5/4)=15/4$ and $k\le112$.
Since $20.74h<k<20.79h$, we have $1\le h\le5$.
Only $(h,k)=(4,83)$ passes these inequalities, and $\varphi(83)=82$.

The phases on every such progression are therefore equidistributed
modulo $2\pi$. Indeed each nonconstant integral Fourier mode has
bounded partial sums by the geometric series, and trigonometric
approximation gives the interval frequencies. The decaying error can
alter a sign only in arbitrarily small fixed neighborhoods of the two
zeros of cosine, apart from finitely many terms. Such changes have
density zero. This proves the sign densities. The fraction of adjacent
pairs with a sign change is $\theta/\pi$, from the symmetric difference
of two half-circles separated by $\theta$. Thus the mean length of a
run tends to $\pi/\theta$. Since after the first run the only possible
lengths are 20 and 21, the claimed frequency follows. $\square$

[Exact arithmetic check](../../experiments/verification/check_sign_runs.py)
covers the numerical inequalities, recurrence and transfer identity.
The analytic and divisibility arguments are separate from the Lean
verification of the first negative term.
