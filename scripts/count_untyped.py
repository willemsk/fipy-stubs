"""Count the places in the stubs that have no complete type.

A place is a parameter, a return or a module or class variable. These rules
apply:

- A place is not complete if it has no annotation.
- A place is not complete if its annotation contains ``Incomplete`` or a
  ``Callable`` with ``...`` as its parameters.
- A return or a variable is not complete if its annotation contains
  ``Any``. ``NDArray[Any]`` loses the dtype, for example.
- A parameter is not complete if ``Any`` is its full type or an element of
  a union. ``Any`` as a type argument is correct for a parameter:
  ``NDArray[Any]`` accepts an array of each dtype.

The script expands the type aliases, so a use of an alias follows the
same rules as its value. An alias definition is not a place.

The script shows the stage 2 modules (the solver suites that need other
libraries, their matrices and the Mayavi daemon) apart from the stage 1
modules.
Run: ``uv run --locked python scripts/count_untyped.py``.
"""

import ast
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent / "src" / "fipy-stubs"
STAGE2 = (
    "viewers/mayaviViewer/mayaviDaemon.pyi",
    "solvers/petsc/",
    "solvers/trilinos/",
    "solvers/pyamgx/",
    "matrices/petscMatrix.pyi",
    "matrices/trilinosMatrix.pyi",
)

# The values of all the type aliases in the stubs, by name. Two aliases can
# have the same name in different modules. The script then examines all
# their values.
Aliases = dict[str, list[ast.expr]]


def is_alias(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.AnnAssign)
        and isinstance(node.annotation, ast.Name)
        and node.annotation.id == "TypeAlias"
    )


def name_of(node: ast.expr) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def find_aliases(trees: list[ast.Module]) -> Aliases:
    aliases: Aliases = {}
    for tree in trees:
        for node in ast.walk(tree):
            if is_alias(node=node):
                assert isinstance(node, ast.AnnAssign)
                target = name_of(node=node.target)
                if target is not None and node.value is not None:
                    aliases.setdefault(target, []).append(node.value)
    return aliases


def contains(annotation: ast.expr, aliases: Aliases, test: str, seen: frozenset[str]) -> bool:
    """Tell if a part of the annotation passes the test, through the aliases too.

    The test "loose" finds ``Incomplete`` and ``Callable[..., X]``. The test
    "any" finds ``Any`` at each depth.
    """
    for node in ast.walk(annotation):
        name = name_of(node=node) if isinstance(node, ast.expr) else None
        if name is None:
            if (
                test == "loose"
                and isinstance(node, ast.Subscript)
                and name_of(node=node.value) == "Callable"
                and isinstance(node.slice, ast.Tuple)
                and isinstance(node.slice.elts[0], ast.Constant)
                and node.slice.elts[0].value is Ellipsis
            ):
                return True
            continue
        if name == "Incomplete" or (test == "any" and name == "Any"):
            return True
        if name in aliases and name not in seen:
            for value in aliases[name]:
                if contains(annotation=value, aliases=aliases, test=test, seen=seen | {name}):
                    return True
    return False


def top_any(annotation: ast.expr, aliases: Aliases, seen: frozenset[str]) -> bool:
    """Tell if ``Any`` is the full type or an element of a union."""
    if isinstance(annotation, ast.BinOp) and isinstance(annotation.op, ast.BitOr):
        left = top_any(annotation=annotation.left, aliases=aliases, seen=seen)
        return left or top_any(annotation=annotation.right, aliases=aliases, seen=seen)
    if isinstance(annotation, ast.Subscript) and name_of(node=annotation.value) in (
        "Union",
        "Optional",
    ):
        elts = (
            annotation.slice.elts if isinstance(annotation.slice, ast.Tuple) else [annotation.slice]
        )
        return any(top_any(annotation=e, aliases=aliases, seen=seen) for e in elts)
    name = name_of(node=annotation)
    if name == "Any":
        return True
    if name in aliases and name not in seen:
        values = aliases[name]
        return any(top_any(annotation=v, aliases=aliases, seen=seen | {name}) for v in values)
    return False


def loose(annotation: ast.expr | None, aliases: Aliases, parameter: bool) -> bool:
    if annotation is None:
        return True
    if contains(annotation, aliases, test="loose", seen=frozenset()):
        return True
    if parameter:
        return top_any(annotation, aliases, seen=frozenset())
    return contains(annotation, aliases, test="any", seen=frozenset())


def count(tree: ast.Module, aliases: Aliases) -> tuple[int, int]:
    """Give the number of places and the number of places that are not complete."""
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
                open_ += loose(annotation=p.annotation, aliases=aliases, parameter=True)
            if node.name != "__init__":
                total += 1
                open_ += loose(annotation=node.returns, aliases=aliases, parameter=False)
        elif isinstance(node, ast.AnnAssign) and not is_alias(node=node):
            total += 1
            open_ += loose(annotation=node.annotation, aliases=aliases, parameter=False)
    return total, open_


def main() -> None:
    paths = sorted(ROOT.rglob(pattern="*.pyi"))
    trees = {path: ast.parse(source=path.read_text()) for path in paths}
    aliases = find_aliases(trees=list(trees.values()))
    by_package: Counter[str] = Counter()
    open_by_package: Counter[str] = Counter()
    for path, tree in trees.items():
        rel = path.relative_to(ROOT)
        package = rel.parts[0] if len(rel.parts) > 1 else "(top)"
        if rel.as_posix().startswith(STAGE2):
            package = "stage 2: " + package
        total, open_ = count(tree=tree, aliases=aliases)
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
