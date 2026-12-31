"""Two independent cuts in a twisted strip of length nine, modulo 27.

Pass the compiled four_mod27.cpp program as the only argument.
Run from the repository root with Python 3.9+.
"""

from pathlib import Path
import subprocess
import sys

sys.path.insert(
    0, str(Path(__file__).resolve().parents[2] / "experiments" / "verification")
)
from check_four_row_uniform import (
    BITS,
    attach,
    check,
    copy,
    eliminate,
    require,
    two_columns,
)


def extend(a):
    """Hold column one in bits 4..7, column j in bits 0..3."""
    a = copy(a)
    keep = 4095
    for b in BITS:
        attach(a, 257 * b, 0)
        keep ^= b
        a = eliminate(a, keep)
    for g in a:
        require(not g.used & 15, "old right bits")
        g.used = (g.used >> 8) | (g.used & 240)
    for e in (3, 6, 12):
        attach(a, e, 0)
        a = eliminate(a, 255)
    check(a)
    return a


def reversed_end(mask):
    first, last = divmod(mask, 16)
    return 16 * last + int(f"{first:04b}"[::-1], 2)


def encode(a, flip):
    lines = [str(len(a))]
    for g in a:
        mask = reversed_end(g.used) if flip else g.used
        row = [g.size, mask, len(g.boundary)]
        for i, c in sorted(g.boundary.items()):
            row.extend([i, c])
        lines.append(" ".join(map(str, row)))
    return "\n".join(lines) + "\n"


def verify(program):
    a = extend(extend(two_columns()))
    b = extend(a)
    data = encode(a, True) + encode(b, False)
    run = subprocess.run(
        [program], input=data, text=True, check=True, capture_output=True
    )
    rows = [tuple(map(int, line.split())) for line in run.stdout.splitlines()]
    require(
        rows
        == [
            (10, 10, 0, 0, 0),
            (11, 11007, 10, 0, 0),
            (12, 75736, 10997, 0, 0),
            (13, 122644, 64707, 27, 2),
            (14, 65354, 54144, 0, 0),
            (15, 11822, 11210, 0, 0),
            (16, 621, 612, 0, 0),
            (17, 9, 9, 0, 0),
        ],
        "Smith factors modulo 27",
        rows,
    )
    print("Mod 27, two cuts at 4+5 columns. Size, columns, unit, 3, 9.")
    print(run.stdout, end="")


if __name__ == "__main__":
    verify(sys.argv[1])
