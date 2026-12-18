"""Search for a false acceptance using only the generated triples and labels."""

from itertools import combinations
from subprocess import run
from tempfile import TemporaryDirectory
from pathlib import Path
from build import example


def formula(groups, count=None, family_size=1):
    d = len(groups)
    m = len(groups[0])
    n = m * d
    incidence = [[] for _ in range(3 * m)]
    clauses = []
    for label, matching in enumerate(groups):
        assert len(matching) == m
        variables = []
        for j, triple in enumerate(matching):
            var = label * m + j + 1
            variables.append(-var)
            for part, x in enumerate(triple):
                assert 0 <= x < m
                incidence[part * m + x].append(var)
        clauses.append(variables)  # each label omits at least one edge
    holes, doubles = [], []
    for hits in incidence:
        assert len(hits) == d
        n += 2
        holes.append(n - 1)
        doubles.append(n)
        clauses.append(hits + [n - 1])
        clauses.extend([-i, -j, n] for i, j in combinations(hits, 2))
    # At most one hole and at most one overloaded vertex.
    rows = [holes, doubles]
    if count is not None:
        assert count in (1, m - 1)
        assert 1 <= family_size < d and (count == 1 or family_size == 1)
        control = list(range(m * (d - family_size) + 1, m * d + 1))
        if count != 1:
            control = [-x for x in control]
        clauses.append(control)
        rows.append(control)
        # These cases can only require checking C errors. Require A,B exact.
        clauses.extend([-x] for x in holes[: 2 * m] + doubles[: 2 * m])
    for flags in rows:
        previous = None
        for x in flags:
            n += 1
            clauses.append([-x, n])
            if previous is not None:
                clauses.extend([[-previous, n], [-previous, -x]])
            previous = n
    return n, clauses


def check(groups, solver, count=None, family_size=1):
    n, clauses = formula(groups, count, family_size)
    with TemporaryDirectory() as tmp:
        src = Path(tmp) / "counts.cnf"
        with src.open("w") as out:
            print("p cnf", n, len(clauses), file=out)
            for clause in clauses:
                print(*clause, 0, file=out)
        p = run([solver, "-q", str(src)], text=True, capture_output=True)
    if p.returncode == 20 and "s UNSATISFIABLE" in p.stdout:
        return False
    assert p.returncode == 10 and "s SATISFIABLE" in p.stdout, p
    model = {
        int(v)
        for line in p.stdout.splitlines()
        if line.startswith("v ")
        for v in line.split()[1:]
    }
    chosen = [e for k, e in enumerate(sum(groups, []), 1) if k in model]
    assert len(chosen) == len(groups[0])
    assert sum(len(set(c)) for c in zip(*chosen)) >= 3 * len(chosen) - 1
    assert all(set(chosen) != set(group) for group in groups)
    if count is not None:
        assert len(set(chosen) & set(sum(groups[-family_size:], []))) == count
        assert all(len(set(c)) == len(chosen) for c in list(zip(*chosen))[:2])
    return True


if __name__ == "__main__":
    import sys

    node = example(int(sys.argv[1]))
    groups = [[node.edge(h, i) for i in range(node.n)] for h in range(node.d)]
    # Recolor one edge pair between two labels: an old perfect selection is now mixed.
    mutant = [row[:] for row in groups]
    mutant[0][0], mutant[1][0] = mutant[1][0], mutant[0][0]
    assert check(mutant, sys.argv[2])
    print(node.d, "labels: control witness verified", flush=True)
    if node.d == 2:
        assert not check(groups, sys.argv[2])
        print(node.n, "per part: no false acceptance (UNSAT)")
    else:
        for count in (1, node.n - 1):
            assert not check(groups, sys.argv[2], count)
            print(
                node.n,
                "per part, A and B exact,",
                count,
                "new edges: UNSAT",
                flush=True,
            )
