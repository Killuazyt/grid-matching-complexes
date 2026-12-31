"""Feed all seven-vertex representatives to the compiled ten-vertex check."""

import argparse
import subprocess
from pathlib import Path

from check_first_homotopy import representatives


def run(executable):
    masks = [m for m, _ in representatives()]
    if len(masks) != 1044:
        raise ArithmeticError("seven-vertex count")
    result = subprocess.run(
        [str(executable.resolve())],
        input="".join(f"{m}\n" for m in masks),
        text=True,
        stdout=subprocess.PIPE,
        check=True,
    )
    print(result.stdout, end="")
    return result.stdout.splitlines()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path, help="compiled second_ten.cpp")
    lines = run(parser.parse_args().executable)
    counts = [7006237, 7949301, 160174, 9887, 5321, 2563, 1464, 619, 165]
    expected = [
        "templates 960 2400 320",
        "counts 1044 12478 278059",
        "graphs 15345026 cores 15135731",
    ]
    expected.extend(f"{j} {n}" for j, n in enumerate(counts))
    if lines != expected:
        raise ArithmeticError("ten-vertex output mismatch")


if __name__ == "__main__":
    main()
