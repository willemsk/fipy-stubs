from fipy._typing import FloatArray, Numeric
from fipy.meshes.uniformGrid1D import UniformGrid1D
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["CylindricalUniformGrid1D"]

class CylindricalUniformGrid1D(UniformGrid1D):
    def __init__(
        self,
        dx: float = 1.0,
        nx: int = 1,
        origin: Numeric = (0,),
        overlap: int = 2,
        communicator: CommWrapper = ...,
        *args: object,
        **kwargs: object,
    ) -> None: ...
    @property
    def cellVolumes(self) -> FloatArray: ...
