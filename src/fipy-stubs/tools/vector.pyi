from fipy._typing import AnyArray, Numeric

__all__ = ["putAdd", "prune"]

# ids must be an array, because FiPy reads ids.flat.
def putAdd(vector: AnyArray, ids: AnyArray, additionVector: Numeric) -> None: ...
def prune(array: AnyArray, shift: int, start: int = 0, axis: int = 0) -> AnyArray: ...
