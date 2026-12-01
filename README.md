# fipy-stubs

Type stubs for [FiPy](https://github.com/usnistgov/fipy) 4.0.3, the
finite-volume solver of partial differential equations from NIST.

**Status:** stage 1 is complete. The stubs give full types for the core of
FiPy:

- the top-level package `fipy`
- `boundaryConditions`, `meshes`, `variables`, `terms` and `steppers`
- `solvers` (the base classes and the SciPy suite)
- `matrices` (the parts that the SciPy suite uses)
- `tools` (with `numerix`, `PhysicalField` and the communicators)

Stage 2 will complete the viewers and the PETSc, Trilinos, pyamgx and PyAMG
solver suites. mypy accepts these stubs, but most of their types are not
complete yet.

## Design

- `Variable`, `CellVariable` and `FaceVariable` are generic in a unit
  marker from `fipy._typing`. `CellVariable` alone means
  `CellVariable[NoUnit]`, and its `value` is a NumPy array. A variable with
  a unit is `CellVariable[AnyUnit]`, and its `value` can be a
  `PhysicalField`.
- An operator gives the class that FiPy makes at run time. For example,
  `CellVariable + 1` gives a `CellVariable`, and `c > 0` gives a
  `CellVariable` of bools, not a bool.
- `TransientTerm() == DiffusionTerm()` gives a `_BinaryTerm`, which is an
  equation. `eq1 & eq2` gives a `_CoupledBinaryTerm`.
- `Grid1D`, `Grid2D` and the other factories give a uniform grid for
  scalar spacings and a non-uniform grid for a list of spacings. For a
  NumPy array, the result is a union of the two classes.
- `fipy.solvers` describes the SciPy suite. FiPy selects this suite when
  PETSc and Trilinos are not installed.
- `numerix` gives the types of NumPy for the functions that FiPy does not
  change.

`fipy._typing` exists only in the stubs. Import it only for type checks:

```python
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from fipy._typing import AnyUnit
```

## Checks

Run all the checks with one command:

```shell
uv sync --locked
sh scripts/check.sh
```

The script stops at the first check that fails. It runs these checks:

1. `ruff check` and `ruff format --check` on `scripts` and `tests`.
2. mypy in strict mode on the stubs, for the default Python version and
   for Python 3.10.
3. `stubtest`, which compares each stub with FiPy at run time. The file
   `stubtest-allowlist.txt` lists the exceptions and their reasons.
4. pyright in strict mode and mypy in strict mode on `tests`.
5. pytest on `tests`. The tests use FiPy the way a user does, and they
   show that the types are true at run time.
6. `scripts/count_untyped.py`, which counts the parameters, returns and
   variables that have no complete type. A type is not complete if it is
   missing, or if it contains `Incomplete` or `Any`.

`pyproject.toml` holds the settings of mypy, pyright and pytest.
`pyright --verifytypes` does not examine stub packages, so this package
does not use it.

## Licence

MIT, see [`LICENSE`](LICENSE). The stubs describe the interface of FiPy, so
[`NOTICE-FiPy.rst`](NOTICE-FiPy.rst) also gives the terms of use of FiPy.
