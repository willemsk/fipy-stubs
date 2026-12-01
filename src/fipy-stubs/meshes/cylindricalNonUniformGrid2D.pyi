from fipy._typing import FloatArray, Numeric
from fipy.meshes.nonUniformGrid2D import NonUniformGrid2D
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["CylindricalNonUniformGrid2D"]

class CylindricalNonUniformGrid2D(NonUniformGrid2D):
    origin: FloatArray
    def __init__(
        self,
        dx: Numeric = 1.0,
        dy: Numeric = 1.0,
        nx: int | None = None,
        ny: int | None = None,
        origin: Numeric = ((0.0,), (0.0,)),
        overlap: int = 2,
        communicator: CommWrapper = ...,
        *args: object,
        **kwargs: object,
    ) -> None: ...
    def __mul__(self, factor: Numeric) -> CylindricalNonUniformGrid2D: ...
