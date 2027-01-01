"""Coordinator checks of the two reviewers' independent calculations."""

import ast
import itertools
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(name):
    return subprocess.check_output(
        [sys.executable, "-B", str(HERE / name)], text=True, cwd=HERE
    )


def deletions():
    code = (HERE / "topology" / "deletion.py").read_text()
    report = (HERE / "topology" / "report.md").read_text()
    assert code == report.split("```python\n")[1].split("```")[0]
    first, second = (
        run(case + "/deletion.py").splitlines() for case in ("algebra", "topology")
    )
    assert len(first) == len(second) == 11
    expected = [1, 2, 5, 9, 16, 31, 55, 94, 163, 273]
    for n in range(1, 11):
        target = {n: expected[n - 1]}
        if n == 10:
            target[11] = 2
        for line in (first[n - 1], second[n - 1]):
            length, rest = line.split(" ", 1)
            assert int(length) == n and dict(ast.literal_eval(rest)) == target
        print(n, sorted(target.items()))
    assert "misses=11288," in first[-1] and second[-1] == "351"
    print("Distinct edge sets including terminal calls", 11288, 351)


def exceptions():
    # Match each of the four exceptional masks with the stated induced grid.
    edges = []
    for c in range(10):
        for u, v in ((0, 1), (0, 3), (1, 2), (2, 5), (1, 4)):
            if 3 * c + v < 30:
                edges.append((3 * c + u, 3 * c + v))
    body = ast.parse((HERE / "topology" / "deletion.py").read_text()).body
    [expected] = [
        ast.literal_eval(stmt.value)
        for stmt in body
        if isinstance(stmt, ast.Assign)
        and isinstance(stmt.targets[0], ast.Name)
        and stmt.targets[0].id == "special"
    ]
    for reflect in (False, True):

        def vertex(c, r, reflect=reflect):
            return 3 * (c - 1) + (2 - r if reflect else r)

        removed = {vertex(4, 0), vertex(5, 0)}
        for step in range(2):
            if step:
                removed |= {vertex(8, 0), vertex(8, 1)}
            available = set(range(9, 30)) - removed
            live = sum(1 << i for i, (u, v) in enumerate(edges) if {u, v} <= available)
            want = (
                {vertex(6, 2), vertex(7, 2)} if step else {vertex(8, 0), vertex(8, 1)}
            )
            assert set(edges[expected.pop(live)]) == want
    assert not expected
    print("Four exception masks and deleted edges agree with the text.")


def seven():
    # Validate the F_3 cochain from the geometry report, independently
    # of the integral presentation computed by the algebra referee.
    points = range(7)
    pairs = {
        frozenset(((i - d) % 7, (i + d) % 7)): (i, d) for i in points for d in (1, 2, 4)
    }
    assert len(pairs) == 21

    def phi(a, b):
        assert a.isdisjoint(b)
        i, d = pairs[a]
        j, e = pairs[b]
        t = (j - i) * pow(d, -1, 7) % 7
        if e == d:
            return {1: 1, 3: 1, 6: -1, 4: -1}[t]
        if e == 2 * d % 7:
            return {0: -1, 2: 0, 5: 1}[t]
        assert d == 2 * e % 7
        return -phi(b, a)

    edges = faces = 0
    for a, b in itertools.combinations(pairs, 2):
        if not a & b:
            assert phi(a, b) == -phi(b, a)
            edges += 1
    for a, b, c in itertools.combinations(pairs, 3):
        if len(a | b | c) == 6:
            assert (phi(a, b) + phi(b, c) + phi(c, a)) % 3 == 0
            faces += 1
    cycle = list(map(frozenset, [(1, 2), (4, 5), (2, 3), (5, 6), (1, 2)]))
    value = sum(phi(cycle[i], cycle[i + 1]) for i in range(4))
    assert (edges, faces, value) == (105, 105, -2)
    print("K7 alternating cochain over F3 checked on 105 edges and 105 triangles.")
    print("Evaluation on the marked cycle", value % 3)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print(run("algebra/audit.py"), end="")
    deletions()
    exceptions()
    seven()
