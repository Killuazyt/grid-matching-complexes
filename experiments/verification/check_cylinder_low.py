"""Recompute and independently verify the first-degree cylinder matrices.

Requires Python 3.9+, the standard library and Clang or GCC in C++17
mode. Output files live in a temporary directory. To resume at a
particular length, supply that length and any later lengths explicitly,
for example python3 -B check_cylinder_low.py 18 19.
"""
import argparse
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import time

from cylinder_low_matrix import BETTI, sectors


HERE = Path(__file__).resolve().parent


def run(*args):
    start = time.perf_counter()
    subprocess.run(args, check=True)
    return time.perf_counter()-start


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lengths", nargs="*", type=int, metavar="N",
                        help="lengths 13 to 20, default 13 to 19")
    args = parser.parse_args()
    lengths = args.lengths or range(13, 20)
    if any(n not in range(13, 21) for n in lengths):
        parser.error("the checked range is 13 through 20")

    with tempfile.TemporaryDirectory(prefix="cylinder-low-") as temp:
        scratch = Path(temp)
        compiler = shlex.split(os.environ.get("CXX", "c++"))
        finder = scratch/"find"
        checker = scratch/"check"
        for source, target in [("find_cylinder_pivots.cpp", finder),
                               ("check_cylinder_pivots.cpp", checker)]:
            run(*compiler, "-std=c++17", "-O3", HERE/source, "-o", target)

        matrix = scratch/"matrix.bin"
        schedule = scratch/"pivots.bin"
        for n in lengths:
            print(f"Checking length {n}.", flush=True)
            made = run(sys.executable, "-B", HERE/"cylinder_low_matrix.py",
                       str(n), matrix)
            found = run(finder, str(n), matrix, schedule)
            first, second = BETTI[n]
            extra = len(sectors(n))+6*(n % 3 == 0)
            if n == 20:
                # The separate top-layer proof gives the additional 48
                # spheres used in the signed count of the second rank.
                residual = scratch/"residual.txt"
                checked = run(checker, matrix, schedule, str(first-extra+46),
                              residual)
                checked += run(sys.executable, "-B",
                               HERE/"check_cylinder_residual.py", residual)
                checked += run(sys.executable, "-B", HERE/"check_cylinder_top.py")
            else:
                checked = run(checker, matrix, schedule, str(first-extra))
            labels = f"{first}, {second}" + (", 48" if n == 20 else "")
            print(f"Length {n} verified. Betti ranks {labels}. "
                  f"Generation {made:.2f}s, search {found:.2f}s, "
                  f"replay {checked:.2f}s.", flush=True)


if __name__ == "__main__":
    main()
