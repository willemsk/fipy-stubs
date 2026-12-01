from fipy._typing import Numeric
from fipy.meshes.nonUniformGrid2D import NonUniformGrid2D
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["PeriodicGrid2D", "PeriodicGrid2DLeftRight", "PeriodicGrid2DTopBottom"]

class _BasePeriodicGrid2D(NonUniformGrid2D):
    def __init__(
        self,
        dx: Numeric = 1.0,
        dy: Numeric = 1.0,
        nx: int | None = None,
        ny: int | None = None,
        overlap: int = 2,
        communicator: CommWrapper = ...,
        *args: object,
        **kwargs: object,
    ) -> None: ...

class PeriodicGrid2D(_BasePeriodicGrid2D): ...
class PeriodicGrid2DLeftRight(_BasePeriodicGrid2D): ...
class PeriodicGrid2DTopBottom(_BasePeriodicGrid2D): ...
