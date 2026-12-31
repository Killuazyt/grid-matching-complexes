"""Check the simultaneous stable lifting widths for an independent lower transfer.

Integer t is the starting weight 4n-3k. The default 1 checks n = 1 mod 3.
The modes 0 and -1 are exploratory only. Uses the independent bottom
checker in this directory without the main verification modules.
"""

from collections import Counter
from pathlib import Path
import runpy
import sys
from time import monotonic

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
t0 = monotonic()
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 250
cell_limit = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
sys.argv = sys.argv[:1]
source = Path(__file__).with_name("four_bottom.py")
lib = runpy.run_path(str(source))
restore, transfer, components = [lib[k] for k in ("restore", "transfer", "components")]
dual, horizontal, fiber, V = [lib[k] for k in ("dual", "horizontal", "fiber", "V")]


def step(t, state):
    X = restore(state)
    X.retire(15)
    X.simplify()
    assert not any(X.d.values())
    terminal = Counter(X.dim.values())
    if t % 3 == 0:
        assert all(3 * k + t == 0 for k in terminal), (
            "extra terminal homology",
            t,
            terminal,
        )
    Z = dual(horizontal(horizontal(transfer(restore(state)))), 4)
    tests = []
    for mask in range(16):
        all_labels = Counter(Z.dim[a] for a in Z.d if Z.m[a] == mask)
        selected = Counter(
            {
                d: m
                for d, m in all_labels.items()
                if V[mask] - 3 * (mask.bit_count() - d) < t - 4
            }
        )
        tests.append((all_labels, selected))
        fiber(Z, mask, t - 4)
    new = horizontal(dual(Z))
    return tests, Counter(components(new, t - 4)), sum(terminal.values())


def inspect():
    states = [(seed, ((0, 15, ()),))]
    ids = {states[0]: 0}
    data = {}
    seen = {}
    checks, widths, n = Counter(), Counter(), 0
    current = Counter({0: 1})
    while (n % 3, frozenset(current)) not in seen:
        key = n % 3, frozenset(current)
        seen[key] = n
        shifts = {}
        for i in current:
            t, state = states[i]
            shift, rem = divmod(t - seed + 4 * n, 3)
            assert rem == 0
            shifts[i] = shift
            if i not in data:
                if (
                    len(states) > limit
                    or len(state) > cell_limit
                    or monotonic() - t0 > 75
                ):
                    raise RuntimeError(("Scope limit", len(states), len(state), n))
                tests, dst, output = step(t, state)
                row = Counter()
                for st, m in dst.items():
                    if st not in ids:
                        ids[st] = len(states)
                        states.append(st)
                    row[ids[st]] += m
                data[i] = tests, row, output
        for S in range(16):
            quotients, tops = [], []
            for i in current:
                all_labels, selected = data[i][0][S]
                quotients.extend(shifts[i] - j for j in all_labels)
                tops.extend(shifts[i] - d for d in selected)
            if tops:
                width = max(tops) - min(quotients)
                widths[width] += 1
                if width > 1:
                    checks[n, S] += 1
                    if len(checks) <= 3:
                        print(
                            "Lifting obstruction test",
                            n,
                            S,
                            width,
                            "lowest model degree",
                            min(quotients),
                            "highest source degree",
                            max(tops),
                        )
        terminal = sum(current[i] * data[i][2] for i in current)
        print(
            "Step",
            n,
            "active",
            len(current),
            "states",
            len(states),
            "max",
            max(len(st[1]) for st in states),
            "terminal",
            terminal if (seed - 4 * n) % 3 == 0 else None,
            "time",
            round(monotonic() - t0, 2),
            flush=True,
        )
        nxt = Counter()
        for i, u in current.items():
            for j, v in data[i][1].items():
                nxt[j] += u * v
        n += 1
        current = nxt
    print("Repeat", n, "previous", seen[n % 3, frozenset(current)])
    print("Transition widths", dict(widths), "bad", len(checks))
    if seed == 1:
        assert len(states) == 61 and not checks and all(x in (0, 1) for x in widths)
        print("All independent stable-lift checks passed.")


if __name__ == "__main__":
    inspect()
