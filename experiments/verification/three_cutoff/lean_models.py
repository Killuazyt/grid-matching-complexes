"""Emit one proof of agreement with the named column models."""
import sys

from lean_proof import CASES


def emit(tag):
    if tag not in CASES:
        raise ValueError(tag)
    if tag.startswith("Single"):
        f, r = tag[6:], 0
        if f == "C0":
            f = "Czero"
    else:
        f, r = tag
    print("import ColumnModels\n\nopen ColumnModels ColumnTables")
    print(f"namespace ThreeColumnData.{tag}\nset_option maxHeartbeats 5000000\n")
    term = f"pointCheck .{f} {r} book"
    prior = "(empty _)"
    for k in range(375):
        print(f"private theorem c{k} : {term} {k} = true := by decide +kernel")
        prior = f"(add c{k} {prior})"
        if (k+1) % 25 == 0:
            name = f"block{k+1}"
            print(f"private theorem {name} : Through {k+1} (fun j => {term} j = true) :=\n"
                  f"  {prior}\n")
            prior = name
    print(f"theorem examined : Examined .{f} {r} book := {prior}")
    print(f"\n#print axioms examined\nend ThreeColumnData.{tag}")


if __name__ == "__main__":
    emit(sys.argv[1])
