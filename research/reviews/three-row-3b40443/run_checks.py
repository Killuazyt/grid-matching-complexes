"""Run all independent checks, or specify check names on the command line."""

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TESTS = ("series", "witness", "grid", "lists", "relations", "mixed", "boards", "k7")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "checks", nargs="*", help="Available checks include " + ", ".join(TESTS)
    )
    args = parser.parse_args()
    if not __debug__:
        parser.error("Enable assertions by removing -O and PYTHONOPTIMIZE.")
    if sys.version_info < (3, 9):
        parser.error("Use Python 3.9 or newer.")
    selected = args.checks or TESTS
    for test in selected:
        if test not in TESTS:
            parser.error("Unknown check " + test)
    for test in selected:
        print("=== " + test + ".py ===", flush=True)
        subprocess.run([sys.executable, "-B", str(HERE / (test + ".py"))], check=True)
        print("PASS " + test, flush=True)
    print("All selected checks passed.", flush=True)


if __name__ == "__main__":
    main()
