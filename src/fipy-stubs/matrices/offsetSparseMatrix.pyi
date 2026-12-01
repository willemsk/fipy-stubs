from fipy.matrices.sparseMatrix import _SparseMatrix

__all__ = ["OffsetSparseMatrix"]

# The function makes a subclass of SparseMatrix that puts the entries of one
# equation and one variable into a block of a coupled matrix.
def OffsetSparseMatrix(
    SparseMatrix: type[_SparseMatrix],
    numberOfVariables: int,
    numberOfEquations: int,
    equationIndex: int,
    varIndex: int,
) -> type[_SparseMatrix]: ...
