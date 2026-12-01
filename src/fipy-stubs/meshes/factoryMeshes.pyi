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
from fipy.tools.dimensions.physicalField import PhysicalField

__all__ = ["Grid3D", "Grid2D", "Grid1D", "CylindricalGrid2D", "CylindricalGrid1D", "SphericalGrid1D"]

# The factories make a uniform grid if each spacing is a scalar, and a
# non-uniform grid if not:
#
# - A list, a tuple or a PhysicalField array of spacings gives a
#   non-uniform grid. The number of cells is the length of the list.
# - In a non-uniform grid, an axis with a scalar spacing needs its number
#   of cells, for example ny. Without it, FiPy raises TypeError, so the
#   overloads do not accept that call.
# - FiPy looks at the shape of a NumPy array, so an array can give either
#   class: the result is a union. With a list on another axis, the grid is
#   non-uniform.
_Spacings: TypeAlias = Sequence[float] | PhysicalField
_SpacingsOrArray: TypeAlias = _Spacings | AnyArray
_Spacing: TypeAlias = float | AnyArray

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
    dx: _Spacings,
    dy: _SpacingsOrArray,
    dz: _SpacingsOrArray,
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
    dx: AnyArray,
    dy: _Spacings,
    dz: _SpacingsOrArray,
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
    dx: AnyArray,
    dy: AnyArray,
    dz: _Spacings,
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
    dx: _Spacings,
    dy: _Spacings,
    dz: float = 1.0,
    nx: int | None = None,
    ny: int | None = None,
    *,
    nz: int,
    Lx: float | None = None,
    Ly: float | None = None,
    Lz: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> NonUniformGrid3D: ...
@overload
def Grid3D(
    dx: _Spacings,
    dy: float = 1.0,
    *,
    dz: _Spacings,
    nx: int | None = None,
    ny: int,
    nz: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    Lz: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> NonUniformGrid3D: ...
@overload
def Grid3D(
    dx: float = 1.0,
    *,
    dy: _Spacings,
    dz: _Spacings,
    nx: int,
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
    dx: _Spacings,
    dy: float = 1.0,
    dz: float = 1.0,
    nx: int | None = None,
    *,
    ny: int,
    nz: int,
    Lx: float | None = None,
    Ly: float | None = None,
    Lz: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> NonUniformGrid3D: ...
@overload
def Grid3D(
    dx: float = 1.0,
    *,
    dy: _Spacings,
    dz: float = 1.0,
    nx: int,
    ny: int | None = None,
    nz: int,
    Lx: float | None = None,
    Ly: float | None = None,
    Lz: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> NonUniformGrid3D: ...
@overload
def Grid3D(
    dx: float = 1.0,
    dy: float = 1.0,
    *,
    dz: _Spacings,
    nx: int,
    ny: int,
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
    dx: _Spacings,
    dy: _SpacingsOrArray,
    nx: int | None = None,
    ny: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> NonUniformGrid2D: ...
@overload
def Grid2D(
    dx: AnyArray,
    dy: _Spacings,
    nx: int | None = None,
    ny: int | None = None,
    Lx: float | None = None,
    Ly: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> NonUniformGrid2D: ...
@overload
def Grid2D(
    dx: _Spacings,
    dy: float = 1.0,
    nx: int | None = None,
    *,
    ny: int,
    Lx: float | None = None,
    Ly: float | None = None,
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> NonUniformGrid2D: ...
@overload
def Grid2D(
    dx: float = 1.0,
    *,
    dy: _Spacings,
    nx: int,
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
    dx: _Spacings,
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

# dr, dz, nr, nz, Lr and Lz replace dx, dy, nx, ny, Lx and Ly if they are not
# None. The overloads for a non-uniform grid use one set of names.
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
    dr: _Spacings,
    dz: _SpacingsOrArray,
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
) -> CylindricalNonUniformGrid2D: ...
@overload
def CylindricalGrid2D(
    dr: AnyArray,
    dz: _Spacings,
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
) -> CylindricalNonUniformGrid2D: ...
@overload
def CylindricalGrid2D(
    dr: _Spacings,
    dz: float | None = None,
    nr: int | None = None,
    *,
    nz: int,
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
) -> CylindricalNonUniformGrid2D: ...
@overload
def CylindricalGrid2D(
    dr: float | None = None,
    *,
    dz: _Spacings,
    nr: int,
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
) -> CylindricalNonUniformGrid2D: ...
@overload
def CylindricalGrid2D(
    dr: None = None,
    dz: None = None,
    nr: int | None = None,
    nz: int | None = None,
    Lr: float | None = None,
    Lz: float | None = None,
    *,
    dx: _Spacings,
    dy: _SpacingsOrArray,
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
    dr: None = None,
    dz: None = None,
    nr: int | None = None,
    nz: int | None = None,
    Lr: float | None = None,
    Lz: float | None = None,
    *,
    dx: AnyArray,
    dy: _Spacings,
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
    dr: None = None,
    dz: None = None,
    nr: int | None = None,
    nz: int | None = None,
    Lr: float | None = None,
    Lz: float | None = None,
    *,
    dx: _Spacings,
    dy: float = 1.0,
    nx: int | None = None,
    ny: int,
    Lx: float | None = None,
    Ly: float | None = None,
    origin: Numeric = ((0,), (0,)),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> CylindricalNonUniformGrid2D: ...
@overload
def CylindricalGrid2D(
    dr: None = None,
    dz: None = None,
    nr: int | None = None,
    nz: int | None = None,
    Lr: float | None = None,
    Lz: float | None = None,
    dx: float = 1.0,
    *,
    dy: _Spacings,
    nx: int,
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
    dr: _Spacings,
    nr: int | None = None,
    Lr: float | None = None,
    dx: float = 1.0,
    nx: int | None = None,
    Lx: float | None = None,
    origin: Numeric = (0,),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> CylindricalNonUniformGrid1D: ...
@overload
def CylindricalGrid1D(
    dr: None = None,
    nr: int | None = None,
    Lr: float | None = None,
    *,
    dx: _Spacings,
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
    dr: _Spacings,
    nr: int | None = None,
    Lr: float | None = None,
    dx: float = 1.0,
    nx: int | None = None,
    Lx: float | None = None,
    origin: Numeric = (0,),
    overlap: int = 2,
    communicator: CommWrapper = ...,
) -> SphericalNonUniformGrid1D: ...
@overload
def SphericalGrid1D(
    dr: None = None,
    nr: int | None = None,
    Lr: float | None = None,
    *,
    dx: _Spacings,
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
