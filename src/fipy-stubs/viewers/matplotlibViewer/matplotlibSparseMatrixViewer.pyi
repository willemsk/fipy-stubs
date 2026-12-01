from typing import Literal

from fipy._typing import Numeric
from fipy.matrices.sparseMatrix import _SparseMatrix

__all__ = ["MatplotlibSparseMatrixViewer"]

# The viewer shows the matrix and the right-hand side of an equation.
class MatplotlibSparseMatrixViewer:
    title: str
    L_width: float
    margin: float
    b_width: float
    c_width: float
    buffer: float
    aspect: float
    # The number of the matplotlib figure.
    id: int
    def __init__(self, title: str = "Sparsity") -> None: ...
    # log="auto" gives a log scale if the values span more than two decades.
    def plot(self, matrix: _SparseMatrix, RHSvector: Numeric, log: bool | Literal["auto"] = "auto") -> None: ...
