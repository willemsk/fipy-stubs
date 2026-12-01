from fipy._typing import FloatArray, Numeric
from fipy.meshes.nonUniformGrid1D import NonUniformGrid1D
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["CylindricalNonUniformGrid1D"]

class CylindricalNonUniformGrid1D(NonUniformGrid1D):
    origin: FloatArray
    def __init__(
        self,
        dx: Numeric = 1.0,
        nx: int | None = None,
        origin: Numeric = (0,),
        overlap: int = 2,
        communicator: CommWrapper = ...,
        *args: object,
        **kwargs: object,
    ) -> None: ...
    def __mul__(self, factor: Numeric) -> CylindricalNonUniformGrid1D: ...
