from collections.abc import Sequence
from typing import Any, Literal, TypeAlias, overload

import numpy as np
import scipy.sparse as sp
from scipy.io import mmwrite as mmwrite
from typing_extensions import Self

from fipy._typing import AnyArray, FloatArray, IntArray, Numeric
from fipy.matrices.sparseMatrix import _IndexArray, _SparseMatrix
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.tools import numerix as numerix

__all__: list[str] = []

__docformat__: str

_CSR: TypeAlias = sp.csr_matrix[np.float64]
_CSROrCSC: TypeAlias = sp.csr_matrix[np.float64] | sp.csc_matrix[np.float64]
# The indices of take. A tuple is a list of indices, as for NumPy.
_Index: TypeAlias = int | np.integer[Any]
_Indices: TypeAlias = Sequence[int] | IntArray

# A matrix of the SciPy solver suite. It holds a SciPy sparse matrix of
# float64. The matrices that FiPy assembles hold a CSR matrix. The
# transpose holds a CSC matrix.
class _ScipyMatrix(_SparseMatrix):
    matrix: _CSROrCSC
    def __init__(self, matrix: _CSROrCSC) -> None: ...
    def copy(self) -> _ScipyMatrix: ...
    # One element gives a number. A slice gives a matrix.
    def __getitem__(self, index: object) -> float | _ScipyMatrix: ...
    # "+=" and "-=" also accept a number, which FiPy adds to each stored
    # element. "+" does not, so mypy reports "misc".
    def __iadd__(self, other: _SparseMatrix | float) -> Self: ...  # type: ignore[misc]
    # Zero gives the matrix itself. Another number raises AttributeError.
    @overload
    def __add__(self, other: Literal[0]) -> Self: ...
    @overload
    def __add__(self, other: _SparseMatrix) -> _ScipyMatrix: ...
    __radd__ = __add__
    @overload
    def __sub__(self, other: Literal[0]) -> Self: ...
    @overload
    def __sub__(self, other: _SparseMatrix) -> _ScipyMatrix: ...
    def __rsub__(self, other: _SparseMatrix | Literal[0]) -> _ScipyMatrix: ...
    def __isub__(self, other: _SparseMatrix | float) -> Self: ...  # type: ignore[misc]
    # A matrix or a scalar gives a matrix. A vector gives a vector.
    @overload
    def __mul__(self, other: _SparseMatrix | float) -> _ScipyMatrix: ...
    @overload
    def __mul__(self, other: AnyArray | Sequence[float]) -> FloatArray: ...
    @overload
    def __rmul__(self, other: AnyArray | Sequence[float]) -> FloatArray: ...
    @overload
    def __rmul__(self, other: float) -> _ScipyMatrix: ...
    def asformat(self, format: str | None, copy: bool = False) -> sp.spmatrix[np.float64]: ...
    def put(self, vector: Numeric, id1: Numeric, id2: Numeric, overlapping: bool = False) -> None: ...
    def putDiagonal(self, vector: Numeric) -> None: ...
    # Two scalar indices give a number. A scalar index and a list of indices
    # give a sparse row or column. Two lists of indices give a dense
    # numpy.matrix. The stubs of NumPy 2.2 report an overlap of the NumPy
    # integers with Numeric, and newer stubs do not.
    @overload
    def take(self, id1: _Index, id2: _Index) -> np.float64: ...  # type: ignore[overload-overlap, unused-ignore]
    @overload
    def take(self, id1: _Index, id2: _Indices) -> _CSR: ...
    @overload
    def take(self, id1: _Indices, id2: _Index) -> _CSR: ...
    @overload
    def take(self, id1: Numeric, id2: Numeric) -> np.matrix[tuple[int, int], np.dtype[np.float64]]: ...
    def takeDiagonal(self) -> FloatArray: ...
    def addAt(self, vector: Numeric, id1: Numeric, id2: Numeric) -> None: ...
    def addAtDiagonal(self, vector: Numeric) -> None: ...
    @property
    def numpyArray(self) -> FloatArray: ...
    def matvec(self, x: AnyArray) -> FloatArray: ...
    def exportMmf(self, filename: str) -> None: ...
    @property
    def CSR(self) -> tuple[_IndexArray, _IndexArray, FloatArray]: ...
    @property
    def LIL(self) -> tuple[AnyArray, AnyArray]: ...
    @property
    def T(self) -> _ScipyMatrix: ...
    def zeroEntries(self) -> None: ...

class _ScipyMatrixFromShape(_ScipyMatrix):
    def __init__(
        self,
        rows: int,
        cols: int,
        nonZerosPerRow: int | Numeric = 0,
        exactNonZeros: bool = False,
        matrix: _CSROrCSC | None = None,
        storeZeros: bool = True,
    ) -> None: ...

class _ScipyBaseMeshMatrix(_ScipyMatrixFromShape):
    mesh: AbstractMesh
    def __init__(
        self,
        mesh: AbstractMesh,
        rows: int,
        cols: int,
        nonZerosPerRow: int | Numeric = 0,
        exactNonZeros: bool = False,
        matrix: _CSROrCSC | None = None,
        storeZeros: bool = True,
    ) -> None: ...

class _ScipyRowMeshMatrix(_ScipyBaseMeshMatrix):
    numberOfEquations: int
    def __init__(
        self,
        mesh: AbstractMesh,
        cols: int,
        numberOfEquations: int = 1,
        nonZerosPerRow: int | Numeric = 0,
        exactNonZeros: bool = False,
        matrix: _CSROrCSC | None = None,
        storeZeros: bool = True,
    ) -> None: ...

class _ScipyColMeshMatrix(_ScipyBaseMeshMatrix):
    numberOfVariables: int
    def __init__(
        self,
        mesh: AbstractMesh,
        rows: int,
        numberOfVariables: int = 1,
        nonZerosPerRow: int | Numeric = 0,
        exactNonZeros: bool = False,
        matrix: _CSROrCSC | None = None,
        storeZeros: bool = True,
    ) -> None: ...

# The matrix of an equation on a mesh. Term.matrix gives this class. It
# holds a CSR matrix.
class _ScipyMeshMatrix(_ScipyRowMeshMatrix):
    matrix: _CSR
    numberOfVariables: int
    def __init__(
        self,
        mesh: AbstractMesh,
        numberOfVariables: int = 1,
        numberOfEquations: int = 1,
        nonZerosPerRow: int | Numeric = 0,
        exactNonZeros: bool = False,
        matrix: _CSR | None = None,
        storeZeros: bool = True,
    ) -> None: ...
    @overload  # type: ignore[override]
    def __mul__(self, other: _ScipyMeshMatrix) -> _ScipyMeshMatrix: ...
    @overload
    def __mul__(self, other: _SparseMatrix | float) -> _ScipyMatrix: ...
    @overload
    def __mul__(self, other: AnyArray | Sequence[float]) -> FloatArray: ...
    # The SciPy suite raises NotImplementedError.
    def asTrilinosMeshMatrix(self) -> _SparseMatrix: ...
    def flush(self) -> None: ...

class _ScipyIdentityMatrix(_ScipyMatrixFromShape):
    def __init__(self, size: int) -> None: ...

class _ScipyIdentityMeshMatrix(_ScipyIdentityMatrix):
    def __init__(self, mesh: AbstractMesh) -> None: ...
