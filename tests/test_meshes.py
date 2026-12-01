"""The grid factories and the geometry of a mesh."""

import numpy as np
from fipy import CellVariable, FaceVariable, Grid1D, Grid2D, Grid3D
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.meshes.nonUniformGrid1D import NonUniformGrid1D
from fipy.meshes.nonUniformGrid3D import NonUniformGrid3D
from fipy.meshes.uniformGrid1D import UniformGrid1D
from fipy.meshes.uniformGrid2D import UniformGrid2D
from fipy.meshes.uniformGrid3D import UniformGrid3D
from fipy.solvers import DefaultSolver, LinearGMRESSolver, LinearLUSolver
from numpy.typing import NDArray
from typing_extensions import assert_type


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


def test_translated_mesh() -> None:
    mesh = Grid1D(nx=2, dx=1.0)
    moved = mesh + (1.0,)
    assert_type(moved, AbstractMesh)
    assert float(moved.cellCenters.value[0][0]) == 1.5


def test_solvers_of_the_scipy_suite() -> None:
    assert DefaultSolver is LinearLUSolver
    solver = LinearGMRESSolver(tolerance=1e-8, iterations=50)
    assert_type(solver.tolerance, float)
    assert solver.tolerance == 1e-8
    with LinearLUSolver() as lu:
        assert_type(lu, LinearLUSolver)
        assert isinstance(lu, LinearLUSolver)
