# When was the disproof already public?

**Checked 31 December 2026 UTC.** The dated SCOPE result explicitly
disproving [Conjecture 4.1](https://arxiv.org/pdf/2609.27366v1#page=22)
at ten columns was public **by 25 October 2026**. We can distinguish
this observation from the record's date of 18 October. The sign
obstruction at seventeen was available by 12 October, in a symmetry
calculation dated 11 October. Our first [project commit](https://github.com/Killuazyt/grid-matching-complexes/commit/2b36c41b229c1574ac84e17174e1fac77bf40044)
is dated 31 December 2026. The earlier work has priority over our
project for a negative answer, including the first failure when
combined with the table in the original paper.

## Independent time evidence

[GH Archive](https://www.gharchive.org/) records events from the
public GitHub timeline. GitHub's [event specification](https://docs.github.com/en/rest/using-the-rest-api/github-event-types#pushevent)
identifies `payload.head` with the commit at the tip of the pushed ref
after the push. Both events below have `public=true`, identify
`SCOPE-Science/SCOPE2026` and refer to `refs/heads/main`. Lines are
one-based in the uncompressed hourly JSON streams.

| Event time, UTC | Public event ID | Hourly archive and line | Result at the reported head |
|---|---|---|---|
| 12 October 2026, 22:35:03 | `23817257665` | [gzip, 15 MB](https://data.gharchive.org/2026-10-12-22.json.gz), 48,261 | [Ordinary value at 17](https://github.com/SCOPE-Science/SCOPE2026/blob/e7970a86eb52a25c6e66d1138bd9c53e740fadc0/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/RESULT.md#L72-L85), [ordinary series](https://github.com/SCOPE-Science/SCOPE2026/blob/e7970a86eb52a25c6e66d1138bd9c53e740fadc0/2026/10/11/orthogonal-reflection-lefschetz-formulas-for-3-times-n-grid-matc--c1da8c8f4653/RESULT.md#L8-L14) |
| 25 October 2026, 20:24:45 | `25160710143` | [gzip, 13 MB](https://data.gharchive.org/2026-10-25-20.json.gz), 34,109 | [Explicit disproof at 10](https://github.com/SCOPE-Science/SCOPE2026/blob/f1e9bc437de5ae0bdb446ffca08fdf91d76280d7/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13) |

At the first head the identity trace gives the ordinary reduced
Euler characteristic $-320$ at seventeen, and the
[checking program](https://github.com/SCOPE-Science/SCOPE2026/blob/e7970a86eb52a25c6e66d1138bd9c53e740fadc0/2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/verify.py#L109-L119)
records the distinction from the quotient. This already implies a
contradiction. We do not attribute an explicit disproof claim to
the authors of that symmetry record.

The second head contains the same `RESULT.md` blob
`9aad2bcbc6054d24b0be571a38664fb3af2096a4` as the
[18 October commit](https://github.com/SCOPE-Science/SCOPE2026/commit/253fe0b6c5a086d6c72f69a24b1f3d5efc5270be).
The complete [directory at the public event](https://github.com/SCOPE-Science/SCOPE2026/tree/f1e9bc437de5ae0bdb446ffca08fdf91d76280d7/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd)
has tree ID `bb893c22780206d08adb93cd69729c11039c8054`. It agrees
with the [November version used for the replay](../three-row-literature.md#independent-replay-of-the-published-calculation).
The result, checking programs and two matrix files are covered by
this comparison. The result asserts nonzero degree-ten homology over
the field of two elements. A wedge solely of nine-spheres cannot
have that group.

Both dates in the event table are **upper bounds** on the first
public availability of the corresponding material. Git author dates
can precede publication. A third-party event archive can miss pushes.
We did not find a corresponding event in our samples from the
record dates themselves. We draw no negative inference from that.
These records do not establish who first thought of an argument or
certify human peer review.

## Reproduce the comparison

Save the path to the [checker](verify_public_date.py) as `check`.
Use a fresh scratch directory for the data and a Git with partial
clone support. No account, API key or Python package is needed. A
partial clone needs network access to resolve the requested Git trees
and two certificate blobs.

~~~sh
check="$PWD/docs/three-row-audit/verify_public_date.py"
work=$(mktemp -d)
cd "$work"
for hour in 2026-10-12-22 2026-10-25-20
do
    curl -fsSLO "https://data.gharchive.org/$hour.json.gz"
done
git clone --single-branch --no-tags --filter=tree:0 --bare \
  https://github.com/SCOPE-Science/SCOPE2026.git scope-commits
python3 "$check" . scope-commits
~~~

The checker verifies the compressed byte digests, selected event fields,
commit ancestry, result and program objects, shared ten-column tree and
the two matrix digests. It reads only public material and executes no
downloaded program. Python 3.9.6 and 3.12.14 produced the same output.
The [numerical replay](../../research/reviews/three-row-ade4516/integer-replay.md)
and [all-length proof](../../paper) address the mathematical claims
separately.
