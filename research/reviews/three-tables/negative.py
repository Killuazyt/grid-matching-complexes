"""Run the independent reader on deliberately corrupted copies of the files."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import check_columns as reader

ROOT = Path(__file__).resolve().parents[3]
BOOK = "ThreeColumnData.lean"
SIGNS = "maps.txt"


def replace_first(text, old, new):
    assert old in text
    return text.replace(old, new, 1)


def corruptions(original):
    for letter in reader.ROLES:
        hit = re.search(r"⟨\." + letter + r", \d+, \d+, (true|false)⟩", original)
        assert hit is not None
        i, j = hit.span(1)
        flip = "true" if hit.group(1) == "false" else "false"
        yield "sign of " + letter, original[:i] + flip + original[j:]
    for name, old, new in (
        ("basis mask", "413, 516, 700,", "413, 516, 701,"),
        ("basis degree", "413, 516, 700,", "413, 516, 710,"),
        ("type order", "a b g mu nu r v", "b a g mu nu r v"),
        ("branch", "if c == 1 then p1 ", "if c == 1 then p2 "),
        ("pattern", "-- =01", "-- =00"),
    ):
        yield name, replace_first(original, old, new)


def main():
    book = (ROOT / "formalization/lean" / BOOK).read_text(encoding="utf8")
    signs = (ROOT / "experiments/verification/three_cutoff" / SIGNS).read_text()
    with TemporaryDirectory() as tmp:
        work = Path(tmp)

        def run(b, s):
            (work / BOOK).write_text(b, encoding="utf8")
            (work / SIGNS).write_text(s)
            with redirect_stdout(StringIO()):
                reader.main(work)

        run(book, signs)
        for label, broken in corruptions(book):
            try:
                run(broken, signs)
            except AssertionError:
                print("rejected", label)
            else:
                raise RuntimeError("undetected error in " + label)
        try:
            run(book, replace_first(signs, " v 1 ", " v -1 "))
        except AssertionError:
            print("rejected sign in maps.txt")
        else:
            raise RuntimeError("undetected error in maps.txt")


if __name__ == "__main__":
    main()
