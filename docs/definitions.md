# Conventions

Rows are $1,2,3$ and columns are $1,\ldots,n$. Vertices are adjacent at
Manhattan distance one. Thus $G_n$ has $3n$ vertices and $5n-3$ edges.
There are neither wrapped horizontal edges nor diagonal edges.

* A matching with $k$ edges has dimension $k-1$ in $M_n$. A maximal matching
  need not have maximum size. We include every matching, even one that
  cannot be extended to a maximum matching.
* $m_k(G)$ counts size-$k$ matchings and $m_0(G)=1$. Use the ordinary
  generating polynomial $Z_G(t)=\sum_k m_k(G)t^k$.
* Write $b_i=\dim_{\mathbb Q}\widetilde H_i(M_n;\mathbb Q)$. Unless a field
  is given, use reduced integral homology. Orient simplices by a fixed total
  ordering of the edges. In augmented chains indexed by size, the empty face
  has degree zero. Homology in this grading at degree $k$ is the usual
  reduced homology in dimension $k-1$.
* The reduced Euler characteristic is
  $\widetilde\chi(M_n)=\sum_{k\geq 0}(-1)^{k-1}m_k(G_n)=-Z_{G_n}(-1)$.
  The normalized value $a_n=(-1)^{n-1}\widetilde\chi(M_n)=(-1)^n Z_{G_n}(-1)$
  would equal the number of spheres under the conjecture.
* A row subset is encoded by the mask with bits of weights $1,2,4$ from top
  to bottom. A grid of length zero has only the empty matching and is used
  for initializing recurrences.
