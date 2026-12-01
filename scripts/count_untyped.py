"""Count the places in the stubs that have no complete type.

A place is a parameter, a return or a module or class variable. A place is
not complete if it has no annotation, or if its annotation contains
``Incomplete`` or ``Any``. For a type alias, the script examines the value
of the alias. Run: ``uv run --locked python scripts/count_untyped.py``.

The script shows the stage 2 modules (the solver suites that need other
libraries, their matrices and the viewers) apart from the stage 1 modules.
"""

import ast
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent / "src" / "fipy-stubs"
LOOSE = ("Incomplete", "Any")
STAGE2 = (
    "viewers/",
    "solvers/petsc/",
    "solvers/trilinos/",
    "solvers/pyamgx/",
    "solvers/pyAMG/",
    "matrices/petscMatrix.pyi",
    "matrices/trilinosMatrix.pyi",
)


def loose(annotation: ast.expr | None) -> bool:
    if annotation is None:
        return True
    names = {n.id for n in ast.walk(annotation) if isinstance(n, ast.Name)}
    names |= {n.attr for n in ast.walk(annotation) if isinstance(n, ast.Attribute)}
    return bool(names & set(LOOSE))


def count(path: pathlib.Path) -> tuple[int, int]:
    """Give the number of places and the number of places that are not complete."""
    tree = ast.parse(path.read_text())
    total = open_ = 0
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            a = node.args
            params = a.posonlyargs + a.args + a.kwonlyargs
            params += [p for p in (a.vararg, a.kwarg) if p is not None]
            for i, p in enumerate(params):
                if i == 0 and p.arg in ("self", "cls"):
                    continue
                total += 1
                open_ += loose(p.annotation)
            if node.name != "__init__":
                total += 1
                open_ += loose(node.returns)
        elif isinstance(node, ast.AnnAssign):
            total += 1
            alias = isinstance(node.annotation, ast.Name) and node.annotation.id == "TypeAlias"
            open_ += loose(node.value if alias else node.annotation)
    return total, open_


def main() -> None:
    by_package: Counter[str] = Counter()
    open_by_package: Counter[str] = Counter()
    for path in sorted(ROOT.rglob("*.pyi")):
        rel = path.relative_to(ROOT)
        package = rel.parts[0] if len(rel.parts) > 1 else "(top)"
        if rel.as_posix().startswith(STAGE2):
            package = "stage 2: " + package
        total, open_ = count(path)
        by_package[package] += total
        open_by_package[package] += open_
    width = max(len(p) for p in by_package)
    for package in sorted(by_package):
        t, o = by_package[package], open_by_package[package]
        print(f"{package:{width}}  {t - o:5d} of {t:5d} complete")
    for stage, keep in (("stage 1", False), ("stage 2", True)):
        names = [p for p in by_package if p.startswith("stage 2") == keep]
        t = sum(by_package[p] for p in names)
        o = sum(open_by_package[p] for p in names)
        print(f"{stage:{width}}  {t - o:5d} of {t:5d} complete ({100 * (t - o) / t:.1f} %)")
    t, o = sum(by_package.values()), sum(open_by_package.values())
    print(f"{'all':{width}}  {t - o:5d} of {t:5d} complete ({100 * (t - o) / t:.1f} %)")
    sys.exit(0)


if __name__ == "__main__":
    main()
