"""Check ordinary matching number four in the two finite ranges.

Compile second_nine.cpp first and pass the resulting executable as an
argument. The board check uses only the Python standard library.
"""

import argparse
import subprocess
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path

from check_first_homotopy import representatives
from plane_faces import homology, reduced


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def nine(executable):
    input_masks = [m for m, _ in representatives()]
    require(len(input_masks) == 1044, "seven-vertex masks")
    result = subprocess.run(
        [str(executable.resolve())],
        text=True,
        capture_output=True,
        input="".join(f"{m}\n" for m in input_masks),
        check=True,
    )
    lines = result.stdout.splitlines()
    last = lines.pop().split()
    require(last[0] == "totals", "missing totals")
    counts = tuple(map(int, last[1:]))
    require(counts == (1044, 28711, 1631170, 7335, 136), counts)
    require(len(lines) == counts[-1], "missing Smith cases")
    smith = Counter()
    for line in lines:
        label, value = line.split()
        mask = int(value)
        require(label == "pending" and 0 <= mask < 1 << 36, line)
        edges = [
            (u, v)
            for v in range(9)
            for u in range(v)
            if (mask >> (v * (v - 1) // 2 + u)) & 1
        ]
        _, matrices = reduced(edges)
        _, torsion = homology(matrices)
        group = torsion.get(3, ())
        require(all(a == 3 for a in group), ("nine", mask, group))
        require((len(group) == 8) == (mask == (1 << 36) - 1), "K9 multiplicity")
        smith[len(group)] += 1
    require(smith == {5: 57, 6: 70, 7: 8, 8: 1}, smith)
    print("Seven, eight, nine, detected 3, Smith cases", counts)
    print("Smith cases by multiplicity of 3", dict(sorted(smith.items())))


TYPES = tuple(mask for mask in range(16) if mask & (mask - 1))
ACTIONS = [
    (p, {j: sum(1 << p[i] for i in range(4) if (j >> i) & 1) for j in TYPES})
    for p in permutations(range(4))
]


def boards():
    # Sorting rows by decreasing degree leaves only the permutations
    # within equal-degree parts for the final lexicographic test.
    for m in range(4, 13):
        for columns in combinations_with_replacement(TYPES, m):
            degrees = [sum((mask >> r) & 1 for mask in columns) for r in range(4)]
            if degrees[-1] < 2 or degrees != sorted(degrees, reverse=True):
                continue
            if degrees[0] >= 7 and (
                degrees[1] >= 8 or any(j in (3, 5, 9) for j in columns)
            ):
                continue
            if any(
                all(degrees[i] == degrees[p[i]] for i in range(4))
                and tuple(sorted(action[j] for j in columns)) < columns
                for p, action in ACTIONS
            ):
                continue
            yield columns


def top_relations(columns):
    rows = [[j for j, mask in enumerate(columns) if (mask >> i) & 1] for i in range(4)]
    equations = defaultdict(list)
    for index, assignment in enumerate(product(*rows)):
        if len(set(assignment)) == 4:
            for i in range(4):
                equations[i, assignment[:i] + assignment[i + 1 :]].append(index)
    # All terms in a fixed equation omit the same row and have the same sign.
    return [{j: 1 for j in row} for row in sorted(equations.values(), key=len)]


def unit_reduction(relations):
    rules = {}
    while relations:
        pending = []
        for row in relations:
            while True:
                pivot = next((j for j in row if j in rules), None)
                if pivot is None:
                    break
                a = row.pop(pivot)
                for j, b in rules[pivot].items():
                    value = row.get(j, 0) + a * b
                    if value:
                        row[j] = value
                    else:
                        del row[j]
            if not row:
                continue
            unit = next((j for j, a in row.items() if abs(a) == 1), None)
            if unit is None:
                pending.append(row)
            else:
                sign = row.pop(unit)
                rules[unit] = {j: -sign * b for j, b in row.items()}
        if len(pending) == len(relations):
            return False
        relations = pending
    return True


def board_check():
    counts = Counter()
    for columns in boards():
        require(unit_reduction(top_relations(columns)), ("nonunit residual", columns))
        counts[len(columns)] += 1
    require(
        [counts[m] for m in range(4, 13)] == [42, 140, 391, 707, 786, 530, 217, 47, 7],
        ("board counts", counts),
    )
    print("Board tests", sum(counts.values()), dict(sorted(counts.items())))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path, help="compiled second_nine.cpp")
    args = parser.parse_args()
    nine(args.executable)
    board_check()


if __name__ == "__main__":
    main()
