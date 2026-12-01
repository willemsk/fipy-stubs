# fipy-stubs

Type stubs for [FiPy](https://github.com/usnistgov/fipy) 4.0.3, the
finite-volume solver of partial differential equations from NIST.

## Install

The stubs are for FiPy 4.0.3 and NumPy 2.2 or later. Install a release
from GitHub:

```shell
pip install "fipy-stubs @ git+https://github.com/willemsk/fipy-stubs@v4.0.3.0"
```

The types of the viewers come from matplotlib. Without matplotlib, a type
checker gives `Any` for these types.

## Status

The stubs give full types for these parts of FiPy:

- the top-level package `fipy`
- `boundaryConditions`, `meshes`, `variables`, `terms` and `steppers`
- `solvers`: the base classes, the SciPy suite and the PyAMG
  preconditioner
- `matrices`: the parts that the SciPy suite uses
- `tools`, with `numerix`, `PhysicalField` and the communicators
- `viewers`: the matplotlib, TSV, VTK and multi viewers, and the Mayavi
  client

`scripts/count_untyped.py` gives the number of places that do not have a
complete type yet.

## Backlog

These items are not in the stubs yet:

- The PETSc and Trilinos solver suites and their matrices. The checks
  must install petsc4py and PyTrilinos, probably through conda.
- The pyamgx solver suite. It needs CUDA.
- The Mayavi daemon. It needs Mayavi.
- Tests for the VTK viewers and the Mayavi client. They need tvtk from
  Mayavi, so the tests cannot run them.
- An offer of the stubs to FiPy, or to typeshed as `types-fipy`.

The stubs for these modules exist, so imports pass. Most of their types
are `Incomplete`.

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
  equation. `eq1 & eq2` gives a `_CoupledBinaryTerm`. `c == DiffusionTerm()`
  gives a variable of bools and not an equation, so put the term first.
- Coupled equations give a `_CoupledCellVariable` for the error vector, the
  right side and the arguments of `residualFn`. It is not a `CellVariable`.
- A mesh plus a vector gives the class that FiPy makes, for example the
  same uniform grid. A mesh plus a mesh gives `Mesh1D`, `Mesh2D` or `Mesh`.
- `Grid1D`, `Grid2D` and the other factories give a uniform grid for
  scalar spacings and a non-uniform grid for a list of spacings. For a
  NumPy array, the result is a union of the two classes.
- In a non-uniform grid, an axis with a scalar spacing needs its number of
  cells. For example, `Grid2D(dx=[1.0, 2.0])` needs `ny`.
- The stubs give `Never` for an operation that always fails in FiPy
  4.0.3. A type checker then marks the code after it as unreachable. The
  list of defects below gives these operations.
- `fipy.solvers` describes the SciPy suite. FiPy selects this suite when
  PETSc and Trilinos are not installed.
- `numerix` gives the types of NumPy for the functions that FiPy does not
  change.
- The ufuncs of `numerix`, for example `numerix.exp(c)` and
  `numerix.maximum(c, 0)`, give a variable when the first argument is a
  variable. The variable has the class of that argument.

`fipy._typing` exists only in the stubs. Import it only for type checks:

```python
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from fipy._typing import AnyUnit
```

## Known limits

Types that are not precise:

- The stubs use `NDArray[Any]` where the dtype follows the values of the
  user. Stage 1 has 117 places that are not complete, and most of them
  have this type. `scripts/count_untyped.py` counts them.
- An index, and `sum`, `max`, `min` and `std` with an axis, give a
  `Variable`. FiPy gives a `CellVariable` or a `FaceVariable` if the
  result keeps the mesh axis, for example `c.grad[0]`. The rank of the
  variable selects the class, so the stubs cannot know it. Use
  `isinstance` to get the class.
- `c.unit = "m"` gives a unit to a variable. The type of `c` does not
  change, so a type checker still gives a NumPy array for `c.value`.
  Make the variable with a unit instead.
- `numerix.max`, `numerix.min`, `numerix.amax` and `numerix.amin` are the
  functions of NumPy. With a variable, they raise `TypeError`, but the
  stubs of NumPy accept the variable. Use `c.max()` and `c.min()`.
- `DiffusionTerm()` without a coefficient, and a tuple of coefficients,
  keep a tuple. Then `*` and `/` raise `TypeError`. The stubs cannot see
  the difference with a list.
- The overloads of the grid factories for a non-uniform grid take the
  number of cells as a keyword. In `CylindricalGrid2D`, they use one set
  of names: `dr`, `dz`, `nr` and `nz`, or `dx`, `dy`, `nx` and `ny`.
  FiPy also accepts a positional number and a mix of the two sets.
- `sum()` of matrices does not type-check, because the stubs accept only
  the number 0 in `matrix + number`. Use `functools.reduce` with
  `operator.add`.
- `np.exp(c)` and `np.ones(3) + c` give a variable at run time, but the
  stubs of NumPy give an array. Use `numerix.exp(c)` and `c + np.ones(3)`.
- A ufunc of `numerix` without a variable argument has the types of NumPy.
  For a scalar, NumPy gives no precise type.
- The VTK viewers keep tvtk objects, so `VTKViewer.dataset` and
  `VTKViewer.raw()` are `Incomplete`.
- The stubs have 92 `# type: ignore` comments: 53 "override", 19
  "overload-overlap", 17 "misc" and 3 "assignment". Most of them are for
  the overloaded operators of the variables, for example `__eq__` that
  gives a variable, and for subclasses that narrow a type or give
  `Never`. Nobody has examined each one again.

Parts that the tests do not run:

- The VTK viewers and the Mayavi client need tvtk from Mayavi. stubtest
  checks their signatures, but no test runs them.
- The PETSc, Trilinos and pyamgx suites and the Mayavi daemon are not
  complete. See the backlog.

Differences with the versions of other packages:

- The stubs follow NumPy 2.4 and later. With NumPy 2.3 and older,
  `numerix` also exports `in1d`, `row_stack` and `trapz`, but the stubs do
  not give them.
- `fipy.solvers` exports `SmoothedAggregationPreconditioner` at run time
  only if PyAMG is installed. The stub of `fipy.solvers` does not give it.
  Import it from `fipy.solvers.pyAMG.preconditioners`.
- Without matplotlib, a type checker gives `Any` for the matplotlib types
  of the viewers.
- CI tests Python 3.10 and 3.14 on Linux only. Python 3.15 passed the
  checks as a beta, but CI does not test it.

Defects of FiPy 4.0.3 that the stubs and the tests show:

- `numerix.maximum(0, c)` and the other ufuncs with two arguments give
  `NotImplemented` if only the second argument is a `CellVariable` or a
  `FaceVariable`. Put the variable first.
- `Variable` has no reflected `%`, `&` and `|`. So `v % c`, `v & c` and
  `v | c` raise `TypeError` if `c` is a `CellVariable` or a
  `FaceVariable`. The stubs give `Never`. `v.dot(c)` gives
  `NotImplemented` and no error, and the stubs give that type.
- If `f` is a `FaceVariable`, then `f + term`, `f - term`, `term + f`,
  `term - f` and `term == f` raise `TypeError`. The stubs give `Never`.
- `AdvectionTerm`, `FirstOrderAdvectionTerm` and `ResidualTerm` cannot
  make a negative copy. So `-term`, `factor * term`, `other - term` and
  `other == term` raise `TypeError`. The stubs give `Never`.
- `copy()` of an equation, of coupled equations, of the advection terms
  and of `ResidualTerm` raises `TypeError`. `factor * (eq1 & eq2)` raises
  `NotImplementedError`. The stubs give `Never`.
- `factor * mesh` raises an error for each mesh, except a 3D `Mesh`. Use
  `mesh * factor`. The stubs give `Never`.
- These properties raise an error, and the stubs give `Never`:
  - `scale` of `UniformGrid2D` and `UniformGrid3D`.
  - `cellToFaceDistanceVectors` and `cellDistanceVectors` of the uniform
    grids.
  - `scaledFaceToCellDistances` of `UniformGrid1D` and `UniformGrid3D`.
  - `physicalShape` of `Tri2D` and `SkewedGrid2D`.
- A grid factory with a scalar `PhysicalField` spacing raises
  `TypeError`. An array of spacings with a unit is correct.
- `numerix.sum` raises `AttributeError` for a list, and `TypeError` for a
  NumPy scalar or a bool. The stubs do not accept a list, and give `Never`
  for the other values. `numerix.take` raises `TypeError` for a number.
- A `CylindricalGrid1D` or a `SphericalGrid1D` from a list of spacings
  keeps the list. Then `mesh * factor` and `mesh / factor` raise an
  error. Give a NumPy array of spacings instead.
- A matplotlib viewer without a title has the title `None`.
- `MultiViewer` does not call `AbstractViewer.__init__`, so it has no
  `vars`, `title` or `limits` at run time. The stubs still give them,
  because `MultiViewer` is a subclass of `AbstractViewer`.
- `Matplotlib2DContourViewer` fails with `ImportError`. It uses
  `matplotlib.mlab.griddata`, which matplotlib 3.1 removed.
- `TSVViewer.plot` fails with `TypeError` for a file name that ends in
  `.gz`.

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
   `stubtest-allowlist.txt` lists the exceptions and their reasons. With
   NumPy 2.3 and older, the script also uses
   `stubtest-allowlist-numpy-2.3.txt`.
4. pyright in strict mode and mypy in strict mode on `tests`.
5. pytest on `tests`. The tests use FiPy the way a user does, and they
   show that the types are true at run time.
6. `scripts/count_untyped.py`, which counts the parameters, returns and
   variables that have no complete type. A type is not complete in these
   conditions:
   - The type is missing.
   - The type contains `Incomplete` or `Callable[..., X]`.
   - A return or a variable contains `Any`, for example `NDArray[Any]`.
   - `Any` is the full type of a parameter, or an element of a union.

   The script expands the type aliases. `NDArray[Any]` is correct for a
   parameter, because it accepts an array of each dtype.

`pyproject.toml` holds the settings of mypy, pyright and pytest.
`pyright --verifytypes` does not examine stub packages, so this package
does not use it.

GitHub Actions runs the checks on Linux with Python 3.10 and 3.14. With
Python 3.10, uv installs NumPy 2.2.

## Release

The version is the FiPy version, then a revision of the stubs. For
example, `4.0.3.0` is the first release for FiPy 4.0.3.

1. Set the version in `pyproject.toml` and run `uv lock`.
2. Run the checks and make a commit.
3. Make the tag `v` plus the version, for example `v4.0.3.0`, and push it.
4. Make a GitHub release from the tag.

To publish on PyPI, do these steps one time:

1. On pypi.org, add a pending trusted publisher for `fipy-stubs`. Use this
   repository, the workflow `publish.yml` and the environment `pypi`.
2. On GitHub, make the environment `pypi`. Add yourself as a required
   reviewer.

Then start the workflow "Publish" by hand on the tag. A publication on
PyPI is public, and you cannot use the same version again.

## Licence

MIT, see [`LICENSE`](LICENSE). The stubs describe the interface of FiPy, so
[`NOTICE-FiPy.rst`](NOTICE-FiPy.rst) also gives the terms of use of FiPy.
