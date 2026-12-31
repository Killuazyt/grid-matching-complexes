"""Cross-check ranks of the SCOPE 2026-10-18 binary matrices by column elimination.
Pass a directory containing the original ascending_mod2.txt and descending_mod2.txt.
No archived code is imported or executed.
"""
from pathlib import Path
import sys

def rank_columns(matrix):
    pivots = {}
    for col in zip(*matrix):
        support = {i for i, v in enumerate(col) if v == "1"}
        while support:
            pivot = min(support)
            if pivot not in pivots:
                pivots[pivot] = support
                break
            support ^= pivots[pivot]
    return len(pivots)

def check(directory):
    for label, height, width, rank in (("ascending",122,393,120),("descending",30,301,28)):
        records = (directory / (label + "_mod2.txt")).read_text().splitlines()
        ids, rows = zip(*(line.split() for line in records))
        assert len(records) == len(set(ids)) == height
        assert all(bin(int(identifier)).count('1') == 11 for identifier in ids)
        assert all(len(line)==width and set(line)<={'0','1'} for line in rows)
        actual = rank_columns(rows)
        assert actual == rank
        print(label,height,width,actual, "b9, b10", width-actual, height-actual)

if __name__ == "__main__":
    check(Path(sys.argv[1]))
