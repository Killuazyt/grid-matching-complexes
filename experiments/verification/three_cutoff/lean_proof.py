"""Emit Lean proof terms for the fixed public data, one case per file."""
import sys

CASES = ["Single"+t for t in ("J7", "J3", "D", "E", "G", "C0")]
CASES += [f+str(r) for f in "ABC" for r in range(3)]


def through(proofs):
    result = "(empty _)"
    for body in proofs:
        result = f"(add {body} {result})"
    return result


def statement(tag):
    if tag.startswith("Single"):
        return 1, "n = 1", [1]
    r = int(tag[1])
    if tag[0] == "C":
        return (3, f"2 ≤ n ∧ n % 3 = ({r}+1) % 3",
                [n for n in range(2, 30) if (n-1) % 3 == r])
    m = 2 + int(r != 0)
    return 1, f"{m} ≤ n", list(range(m, 18))


def emit(tag):
    if tag not in CASES:
        raise ValueError(tag)
    d, ok, sizes = statement(tag)
    print("import ThreeColumnData\n\nopen ColumnTables")
    print(f"namespace ThreeColumnData.{tag}\nset_option maxHeartbeats 5000000\n")
    for n in sizes:
        for i in range(n):
            for j in range(n):
                print(f"private theorem q{n}_{i}_{j} : "
                      f"slot book {d} {n} {i} {j} = true := by decide +kernel")
            row = through(f"q{n}_{i}_{j}" for j in range(n))
            print(f"private theorem r{n}_{i} : Row book {d} {n} {i} :=\n  {row}")
        size = through(f"r{n}_{i}" for i in range(n))
        print(f"private theorem s{n} : Size book {d} {n} :=\n  {size}\n")

    cases = []
    for n in range(11+6*d+1):
        if n in sizes:
            cases.append(f"(fun _ => s{n})")
        else:
            no = ok.replace("n", str(n))
            cases.append(f"(fun h => False.elim ((by decide : ¬({no})) h))")
    print(f"private theorem tested : FiniteCheck book {d} (fun n => {ok}) :=\n  " +
          through(cases) + "\n")
    print(f"theorem certified : Verified book {d} (fun n => {ok}) :=")
    if tag.startswith("Single"):
        print("  verify book (Or.inl rfl) _ (by intro m hm h; omega) tested")
    elif d == 1:
        print(f"  verifyAB book {sizes[0]} (by decide) tested")
    else:
        print(f"  verifyC book {tag[1]} tested")
    print(f"\n#print axioms certified\nend ThreeColumnData.{tag}")


if __name__ == "__main__":
    emit(sys.argv[1])
