# Reproducing the calculations

Run in the repository root. Python 3.9+ suffices, with no third-party
packages. Tested on CPython 3.9.6 and 3.12.14. No network, external data
or background jobs are needed.

~~~sh
python3 experiments/verification/check_euler.py
python3 experiments/verification/check_strip.py
python3 experiments/verification/check_morse.py
~~~

| Check | Method | Scope |
|---|---|---|
| Euler | Row masks against vertex deletion | signed count through 40, full polynomial at 17 |
| Strip | Label-preserving integer chain contractions | $M_1,\ldots,M_{12}$ and the absolute and relative extension at 10 |
| Morse | Independent face-poset algorithm on the actual graph | $M_1,\ldots,M_{10}$ and the absolute and relative extension at 10 |

The first two checks compare the stored data in `experiments/results/`.
The third prints its own ranks and tests them against the finite lemma.
Its peak memory in a local run was about 100 MB. Each check can be
restarted from the beginning in seconds. A failed pivot search never
licenses reading off homology from a nonzero boundary matrix.

Regenerate the data intentionally with

~~~sh
python3 experiments/scripts/transfer.py 40 > experiments/results/transfer.csv
python3 experiments/verification/deletion.py 17 > experiments/results/coefficients-17.csv
python3 experiments/verification/check_strip.py --write
python3 experiments/verification/check_morse.py > experiments/results/morse.txt
~~~

For the mathematical justification see the [sign test](../research/proofs/euler.md),
[strip reduction](../research/lemmas/strip-chains.md) and [independent
Morse computation](../research/lemmas/morse-check.md).
