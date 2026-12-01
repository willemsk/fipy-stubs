from collections.abc import Sequence
from typing import TypeAlias, overload

from fipy._typing import AnyArray, Numeric
from fipy.meshes.cylindricalNonUniformGrid1D import CylindricalNonUniformGrid1D
from fipy.meshes.cylindricalNonUniformGrid2D import CylindricalNonUniformGrid2D
from fipy.meshes.cylindricalUniformGrid1D import CylindricalUniformGrid1D
from fipy.meshes.cylindricalUniformGrid2D import CylindricalUniformGrid2D
from fipy.meshes.nonUniformGrid1D import NonUniformGrid1D
from fipy.meshes.nonUniformGrid2D import NonUniformGrid2D
from fipy.meshes.nonUniformGrid3D import NonUniformGrid3D
from fipy.meshes.sphericalNonUniformGrid1D import SphericalNonUniformGrid1D
from fipy.meshes.sphericalUniformGrid1D import SphericalUniformGrid1D
from fipy.meshes.uniformGrid1D import UniformGrid1D
from fipy.meshes.uniformGrid2D import UniformGrid2D
from fipy.meshes.uniformGrid3D import UniformGrid3D
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["Grid3D", "Grid2D", "Grid1D", "CylindricalGrid2D", "CylindricalGrid1D", "SphericalGrid1D"]

# The factories make a uniform grid if each spacing is a scalar, and a
# non-uniform grid if not. A list or tuple of spacings always gives a
# non-uniform grid. FiPy looks at the shape of an array, so a NumPy array
# can give either class: the result is a union.
_Spacing: TypeAlias = float | Sequence[float] | AnyArray

@overload
def Grid3D(
    dx: float = 1.0,
    dy: float = 1.0,
    dz: float = 1.0,
    nx: int | None = None,
    ny: int | None = None,
    nz: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    Lz: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> UniformGrid3D: ...
@overload
def Grid3D(
    dx: Sequence[float],
    dy: _Spacing = 1.0,
    dz: _Spacing = 1.0,
    nx: int | None = None,
    ny: int | None = None,
    nz: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    Lz: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> NonUniformGrid3D: ...
@overload
def Grid3D(
    dx: _Spacing = 1.0,
    dy: _Spacing = 1.0,
    dz: _Spacing = 1.0,
    nx: int | None = None,
    ny: int | None = None,
    nz: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    Lz: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> UniformGrid3D | NonUniformGrid3D: ...
@overload
def Grid2D(
    dx: float = 1.0,
    dy: float = 1.0,
    nx: int | None = None,
    ny: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> UniformGrid2D: ...
@overload
def Grid2D(
    dx: Sequence[float],
    dy: _Spacing = 1.0,
    nx: int | None = None,
    ny: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> NonUniformGrid2D: ...
@overload
def Grid2D(
    dx: _Spacing = 1.0,
    dy: _Spacing = 1.0,
    nx: int | None = None,
    ny: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> UniformGrid2D | NonUniformGrid2D: ...
@overload
def Grid1D(
    dx: float = 1.0,
    nx: int | None = None,
    Lx: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> UniformGrid1D: ...
@overload
def Grid1D(
    dx: Sequence[float],
    nx: int | None = None,
    Lx: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> NonUniformGrid1D: ...
@overload
def Grid1D(
    dx: _Spacing = 1.0,
    nx: int | None = None,
    Lx: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> UniformGrid1D | NonUniformGrid1D: ...

# dr, dz, nr, nz, Lr and Lz replace dx, dy, nx, ny, Lx and Ly if they are not None.
@overload
def CylindricalGrid2D(
    dr: float | None = None,
    dz: float | None = None,
    nr: int | None = None,
    nz: int | None = None,
    Lr: float | None = None,
    Lz: float | None = None,
    dx: float = 1.0,
    dy: float = 1.0,
    nx: int | None = None,
    ny: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    origin: Numeric = ((0,), (0,)),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> CylindricalUniformGrid2D: ...
@overload
def CylindricalGrid2D(
    dr: Sequence[float],
    dz: _Spacing | None = None,
    nr: int | None = None,
    nz: int | None = None,
    Lr: float | None = None,
    Lz: float | None = None,
    dx: _Spacing = 1.0,
    dy: _Spacing = 1.0,
    nx: int | None = None,
    ny: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    origin: Numeric = ((0,), (0,)),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> CylindricalNonUniformGrid2D: ...
@overload
def CylindricalGrid2D(
    dr: _Spacing | None = None,
    dz: _Spacing | None = None,
    nr: int | None = None,
    nz: int | None = None,
    Lr: float | None = None,
    Lz: float | None = None,
    dx: _Spacing = 1.0,
    dy: _Spacing = 1.0,
    nx: int | None = None,
    ny: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    origin: Numeric = ((0,), (0,)),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> CylindricalUniformGrid2D | CylindricalNonUniformGrid2D: ...
@overload
def CylindricalGrid1D(
    dr: float | None = None,
    nr: int | None = None,
    Lr: float | None = None,
    dx: float = 1.0,
    nx: int | None = None,
    Lx: float | None = None,
    origin: Numeric = (0,),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> CylindricalUniformGrid1D: ...
@overload
def CylindricalGrid1D(
    dr: Sequence[float],
    nr: int | None = None,
    Lr: float | None = None,
    dx: _Spacing = 1.0,
    nx: int | None = None,
    Lx: float | None = None,
    origin: Numeric = (0,),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> CylindricalNonUniformGrid1D: ...
@overload
def CylindricalGrid1D(
    dr: _Spacing | None = None,
    nr: int | None = None,
    Lr: float | None = None,
    dx: _Spacing = 1.0,
    nx: int | None = None,
    Lx: float | None = None,
    origin: Numeric = (0,),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> CylindricalUniformGrid1D | CylindricalNonUniformGrid1D: ...
@overload
def SphericalGrid1D(
    dr: float | None = None,
    nr: int | None = None,
    Lr: float | None = None,
    dx: float = 1.0,
    nx: int | None = None,
    Lx: float | None = None,
    origin: Numeric = (0,),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> SphericalUniformGrid1D: ...
@overload
def SphericalGrid1D(
    dr: Sequence[float],
    nr: int | None = None,
    Lr: float | None = None,
    dx: _Spacing = 1.0,
    nx: int | None = None,
    Lx: float | None = None,
    origin: Numeric = (0,),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> SphericalNonUniformGrid1D: ...
@overload
def SphericalGrid1D(
    dr: _Spacing | None = None,
    nr: int | None = None,
    Lr: float | None = None,
    dx: _Spacing = 1.0,
    nx: int | None = None,
    Lx: float | None = None,
    origin: Numeric = (0,),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> SphericalUniformGrid1D | SphericalNonUniformGrid1D: ...
