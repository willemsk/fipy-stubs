from fipy._typing import FloatArray, Numeric
from fipy.meshes.uniformGrid2D import UniformGrid2D
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["CylindricalUniformGrid2D"]

class CylindricalUniformGrid2D(UniformGrid2D):
    def __init__(
        self,
        dx: float = 1.0,
        dy: float = 1.0,
        nx: int = 1,
        ny: int = 1,
        origin: Numeric = ((0,), (0,)),
        overlap: int = 2,
        communicator: CommWrapper = ...,
        *args: object,
        **kwargs: object,
    ) -> None: ...
    @property
    def cellVolumes(self) -> FloatArray: ...
