from typing_extensions import Never

from fipy.meshes.mesh2D import Mesh2D
from fipy.meshes.uniformGrid2D import UniformGrid2D

__all__ = ["SkewedGrid2D"]

class SkewedGrid2D(Mesh2D):
    nx: int
    ny: int
    dx: float
    dy: float
    grid: UniformGrid2D
    numberOfVertices: int
    def __init__(
        self,
        dx: float = 1.0,
        dy: float = 1.0,
        nx: int | None = None,
        ny: int = 1,
        rand: float = 0,
        *args: object,
        **kwargs: object,
    ) -> None: ...
    # FiPy 4.0.3 raises TypeError, because it multiplies a float by a dict.
    @property
    def physicalShape(self) -> Never: ...
    @property
    def shape(self) -> tuple[int, int]: ...
