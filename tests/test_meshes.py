"""The grid factories and the geometry of a mesh."""

import numpy as np
import pytest
from fipy import (
    CellVariable,
    CylindricalGrid1D,
    CylindricalGrid2D,
    FaceVariable,
    Grid1D,
    Grid2D,
    Grid3D,
    PeriodicGrid1D,
    PhysicalField,
    SkewedGrid2D,
    Tri2D,
)
from fipy.meshes.cylindricalNonUniformGrid1D import CylindricalNonUniformGrid1D
from fipy.meshes.cylindricalNonUniformGrid2D import CylindricalNonUniformGrid2D
from fipy.meshes.mesh import Mesh
from fipy.meshes.mesh1D import Mesh1D
from fipy.meshes.mesh2D import Mesh2D
from fipy.meshes.nonUniformGrid1D import NonUniformGrid1D
from fipy.meshes.nonUniformGrid2D import NonUniformGrid2D
from fipy.meshes.nonUniformGrid3D import NonUniformGrid3D
from fipy.meshes.uniformGrid1D import UniformGrid1D
from fipy.meshes.uniformGrid2D import UniformGrid2D
from fipy.meshes.uniformGrid3D import UniformGrid3D
from fipy.solvers import DefaultSolver, LinearGMRESSolver, LinearLUSolver
from numpy.typing import NDArray
from typing_extensions import assert_never, assert_type


def test_factories_give_the_class_of_the_spacing() -> None:
    uniform = Grid1D(nx=3, dx=0.5)
    assert_type(uniform, UniformGrid1D)
    assert isinstance(uniform, UniformGrid1D)
    listed = Grid1D(dx=[0.5, 1.0])
    assert_type(listed, NonUniformGrid1D)
    assert isinstance(listed, NonUniformGrid1D)
    # FiPy looks at the shape of an array, so the type is a union.
    zero_d = Grid1D(dx=np.array(object=0.5), nx=3)
    assert_type(zero_d, UniformGrid1D | NonUniformGrid1D)
    assert isinstance(zero_d, UniformGrid1D)
    one_d = Grid1D(dx=np.array(object=[0.5, 1.0]))
    assert isinstance(one_d, NonUniformGrid1D)
    assert_type(Grid2D(nx=2, ny=2), UniformGrid2D)
    assert_type(Grid3D(nx=2, ny=2, nz=2), UniformGrid3D)
    assert_type(Grid3D(dx=[1.0, 2.0], dy=1.0, dz=1.0, ny=1, nz=1), NonUniformGrid3D)
    assert isinstance(Grid3D(dx=[1.0, 2.0], dy=1.0, dz=1.0, ny=1, nz=1), NonUniformGrid3D)


def test_geometry_has_float_and_integer_arrays() -> None:
    mesh = Grid2D(dx=[1.0, 2.0], dy=[1.0, 1.0])
    assert_type(mesh.numberOfCells, int)
    assert mesh.numberOfCells == 4
    assert_type(mesh.cellVolumes, NDArray[np.float64])
    assert mesh.cellVolumes.dtype == np.float64
    assert_type(mesh.cellFaceIDs, NDArray[np.int64])
    assert mesh.cellFaceIDs.dtype == np.int64
    assert_type(mesh.faceCellIDs, "np.ma.MaskedArray[tuple[int, ...], np.dtype[np.int64]]")
    assert isinstance(mesh.faceCellIDs, np.ma.MaskedArray)
    # The stubs of NumPy 2.2 give no type for MaskedArray.dtype.
    assert np.asarray(mesh.faceCellIDs).dtype == np.int64
    assert_type(mesh.vertexCoords, NDArray[np.float64])
    assert mesh.vertexCoords.dtype == np.float64
    assert mesh.faceNormals.dtype == np.float64
    assert_type(mesh.cellCenters, CellVariable)
    assert isinstance(mesh.cellCenters, CellVariable)
    assert_type(mesh.exteriorFaces, FaceVariable)
    assert isinstance(mesh.exteriorFaces, FaceVariable)
    assert mesh.exteriorFaces.value.dtype == np.bool_
    assert_type(mesh.interiorFaceIDs, NDArray[np.int64])
    assert mesh.interiorFaceIDs.dtype == np.int64


def test_uniform_3d_normals_are_integers() -> None:
    mesh = Grid3D(nx=2, ny=1, nz=1)
    assert_type(mesh.faceNormals, NDArray[np.int64])
    assert mesh.faceNormals.dtype == np.int64


def test_a_non_uniform_grid_needs_a_count_for_a_scalar_spacing() -> None:
    # A scalar spacing needs its number of cells. Without ny, FiPy raises
    # TypeError, so no overload accepts the call.
    with pytest.raises(expected_exception=TypeError):
        Grid2D(dx=[1.0, 2.0])  # type: ignore[call-overload]  # pyright: ignore[reportCallIssue, reportArgumentType]
    with pytest.raises(expected_exception=TypeError):
        CylindricalGrid2D(dr=[1.0, 2.0])  # type: ignore[call-overload]  # pyright: ignore[reportCallIssue, reportArgumentType]
    rows = Grid2D(dx=[1.0, 2.0], ny=3)
    assert_type(rows, NonUniformGrid2D)
    assert isinstance(rows, NonUniformGrid2D)
    columns = Grid2D(dy=[1.0, 2.0], nx=3)
    assert_type(columns, NonUniformGrid2D)
    assert isinstance(columns, NonUniformGrid2D)
    layers = Grid3D(dz=[1.0, 2.0], nx=2, ny=2)
    assert_type(layers, NonUniformGrid3D)
    assert isinstance(layers, NonUniformGrid3D)
    radial = CylindricalGrid2D(dr=[1.0, 2.0], nz=2)
    assert_type(radial, CylindricalNonUniformGrid2D)
    assert isinstance(radial, CylindricalNonUniformGrid2D)
    axial = CylindricalGrid2D(dr=1.0, dz=[1.0, 2.0], nr=2)
    assert_type(axial, CylindricalNonUniformGrid2D)
    assert isinstance(axial, CylindricalNonUniformGrid2D)
    cartesian = CylindricalGrid2D(dx=[1.0, 2.0], ny=2)
    assert_type(cartesian, CylindricalNonUniformGrid2D)
    assert isinstance(cartesian, CylindricalNonUniformGrid2D)
    line = CylindricalGrid1D(dx=[1.0, 2.0])
    assert_type(line, CylindricalNonUniformGrid1D)
    assert isinstance(line, CylindricalNonUniformGrid1D)
    # A PhysicalField array of spacings also gives a non-uniform grid.
    with_unit = Grid1D(dx=PhysicalField(value=[1.0, 2.0], unit="m"))
    assert_type(with_unit, NonUniformGrid1D)
    assert isinstance(with_unit, NonUniformGrid1D)
    # With a list on one axis, an array on another axis is correct.
    mixed = Grid2D(dx=[1.0, 2.0], dy=np.array(object=[1.0, 2.0, 3.0]))
    assert_type(mixed, NonUniformGrid2D)
    assert isinstance(mixed, NonUniformGrid2D)
    flipped = CylindricalGrid2D(dr=np.array(object=[1.0, 2.0]), dz=[1.0, 2.0])
    assert_type(flipped, CylindricalNonUniformGrid2D)
    assert isinstance(flipped, CylindricalNonUniformGrid2D)


def test_the_spacings_of_a_non_uniform_grid() -> None:
    # A scalar spacing gives a number, and a list gives an array.
    periodic = PeriodicGrid1D(dx=0.5, nx=4)
    assert_type(periodic.dx, "float | NDArray[np.float64]")
    assert isinstance(periodic.dx, float)
    listed = NonUniformGrid1D(dx=[0.5, 1.0])
    assert isinstance(listed.dx, np.ndarray)


def test_mesh_arithmetic() -> None:
    mesh = Grid1D(nx=2, dx=1.0)
    moved = mesh + (1.0,)
    assert_type(moved, UniformGrid1D)
    assert isinstance(moved, UniformGrid1D)
    assert float(moved.cellCenters.value[0][0]) == 1.5
    assert_type([[1.0]] + mesh, UniformGrid1D)
    assert isinstance([[1.0]] + mesh, UniformGrid1D)
    assert_type(mesh * 2, UniformGrid1D)
    assert isinstance(mesh * 2, UniformGrid1D)
    both = mesh + (mesh + (2.0,))
    assert_type(both, Mesh1D)
    assert isinstance(both, Mesh1D)
    plane = Grid2D(dx=[1.0, 2.0], dy=[1.0])
    assert_type(plane + [[1.0], [0.0]], Mesh2D)
    assert isinstance(plane + [[1.0], [0.0]], Mesh2D)
    assert_type(plane * 2, Mesh2D)
    assert isinstance(plane * 2, Mesh2D)
    periodic = PeriodicGrid1D(nx=2)
    assert_type(periodic + [[1.0]], PeriodicGrid1D)
    assert isinstance(periodic + [[1.0]], PeriodicGrid1D)
    # Only a 3D Mesh accepts a factor on the left side.
    block = Grid3D(dx=[1.0], dy=[1.0], dz=[1.0])
    assert_type(2 * block, Mesh)
    assert isinstance(2 * block, Mesh)
    with pytest.raises(expected_exception=NotImplementedError):
        assert_never(2 * mesh)
    # NumPy 2.4 gives ValueError, and older NumPy gives IndexError.
    with pytest.raises(expected_exception=(ValueError, IndexError)):
        assert_never(2 * plane)


def test_properties_that_fipy_cannot_compute() -> None:
    with pytest.raises(expected_exception=AttributeError):
        assert_never(Grid1D(nx=2).cellToFaceDistanceVectors)
    with pytest.raises(expected_exception=AttributeError):
        assert_never(Grid1D(nx=2).scaledFaceToCellDistances)
    with pytest.raises(expected_exception=AttributeError):
        assert_never(Grid2D(nx=2, ny=2).scale)
    with pytest.raises(expected_exception=TypeError):
        assert_never(Tri2D(nx=2, ny=2).physicalShape)
    with pytest.raises(expected_exception=TypeError):
        assert_never(SkewedGrid2D(nx=2, ny=2).physicalShape)
    assert_type(Grid1D(nx=2).scale, "dict[str, float | PhysicalField]")
    assert isinstance(Grid1D(nx=2).scale, dict)


def test_solvers_of_the_scipy_suite() -> None:
    assert DefaultSolver is LinearLUSolver
    solver = LinearGMRESSolver(tolerance=1e-8, iterations=50)
    assert_type(solver.tolerance, float)
    assert solver.tolerance == 1e-8
    with LinearLUSolver() as lu:
        assert_type(lu, LinearLUSolver)
        assert isinstance(lu, LinearLUSolver)
