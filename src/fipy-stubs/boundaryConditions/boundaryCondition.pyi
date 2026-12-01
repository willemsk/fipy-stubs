from _typeshed import Incomplete

__all__ = ['BoundaryCondition']

class BoundaryCondition:
    faces: Incomplete
    value: Incomplete
    adjacentCellIDs: Incomplete
    boundaryConditionApplied: bool
    def __init__(self, faces, value) -> None: ...

class __BoundaryCondition(BoundaryCondition): ...
