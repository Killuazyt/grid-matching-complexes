"""Test all core and external profiles for matching number five."""

import argparse
from pathlib import Path

from check_second_ten import run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path, help="compiled second_five.cpp")
    lines = run(parser.parse_args().executable)
    expected = [
        "external 0 unary 0 binary 2400 ternary 320",
        "external 1 unary 3840 binary 2400 ternary 0",
        "external 2 unary 3840 binary 0 ternary 0",
        "counts 1044 12478 278059",
        "ten-vertex graphs 15345026",
        (
            "cores 15135731 cases 1840565839 nontrivial 1055267588 "
            "matrices 37313763 variants 31451737 excluded 1269812"
        ),
    ]
    counts = [
        29763982,
        2213838,
        3038074,
        1870725,
        384865,
        30059,
        11497,
        0,
        669,
        0,
        41,
        0,
        13,
    ]
    expected.extend(
        f"optional columns {j} cases {n}" for j, n in enumerate(counts) if n
    )
    if lines != expected:
        raise ArithmeticError("five-block output mismatch")


if __name__ == "__main__":
    main()
