# Original geometric construction and the twelve-column obstruction

These are the first geometric lower bound and its extension at width thirteen.
The [stronger construction](../upgrade.md) changes the auxiliary series.
The three scripts listed below use only the standard library and can be run
independently. Run all three
with a standard Python 3 interpreter and assertions enabled.

* [Proof and audit](proof.md) gives the geometric construction, the finite
  reduction for the repeated families, the asymptotic upper bound and the
  exact short-cycle obstruction at width twelve.
* [Marker certificate](marker_certificate.py) is the authoritative table of
  21 finite rows, their reflections and four repeated rows with reflections.
  It checks 4,753 directed exclusions, including all cases needed for the
  proof by periodicity.
* [Maximal matching transfer](maximal_count.py) constructs the unrestricted
  and reduced finite-state counts and independently checks their generating
  functions. It also checks both transfers against direct enumeration on
  small boards.
* [Rank 42 certificate](rank42.py) enumerates the short-cycle library and
  bounds its actual rational homology rank using four local residual graphs.

Only the first certificate is needed for the geometric lower bound. The
asymptotic count follows directly from the state table and its path argument.
The determinant calculation provides a separate check. The rank 42
calculation is a distinct result at width twelve.

The separate [thirteen-column note](thirteen.md) uses
[geometry140.py](geometry140.py), [extension.py](extension.py) and an
independent [signed reduction](rank140.py). The second imports the first.
The default choice in the induction is the list from `extension.py`.
