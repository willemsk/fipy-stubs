"""The viewers, as a user shows the results of a simulation."""

from collections.abc import Sequence
from pathlib import Path
from typing import TYPE_CHECKING

import numpy as np
import pytest
from fipy import (
    CellVariable,
    DiffusionTerm,
    FaceVariable,
    Grid1D,
    Grid2D,
    Tri2D,
    Viewer,
)
from fipy.viewers import AbstractViewer, DummyViewer, MultiViewer, TSVViewer
from fipy.viewers.matplotlibViewer import (
    Matplotlib1DViewer,
    Matplotlib2DContourViewer,
    Matplotlib2DGridContourViewer,
    Matplotlib2DGridViewer,
    Matplotlib2DViewer,
    MatplotlibStreamViewer,
    MatplotlibVectorViewer,
    MatplotlibViewer,
)
from fipy.viewers.matplotlibViewer.matplotlibSparseMatrixViewer import (
    MatplotlibSparseMatrixViewer,
)
from matplotlib.axes import Axes
from matplotlib.collections import PolyCollection
from matplotlib.colorbar import Colorbar
from matplotlib.colors import Colormap
from matplotlib.figure import Figure, SubFigure
from matplotlib.lines import Line2D
from numpy.typing import NDArray
from typing_extensions import assert_type

if TYPE_CHECKING:
    from fipy._typing import AnyUnit  # noqa: F401


def test_viewer_selects_a_viewer_for_the_mesh(tmp_path: Path) -> None:
    mesh = Grid1D(nx=10, dx=0.1)
    phi = CellVariable(mesh=mesh, value=0.0, name="phi")
    phi.setValue(value=1.0, where=mesh.x > 0.5)

    viewer = Viewer(vars=phi, datamin=0.0, datamax=1.0)
    assert_type(viewer, AbstractViewer)
    assert isinstance(viewer, Matplotlib1DViewer)
    viewer.plot(filename=str(tmp_path / "phi.png"))
    assert (tmp_path / "phi.png").stat().st_size > 0

    # Variables on two meshes need two viewers, so Viewer gives a MultiViewer.
    plane = CellVariable(mesh=Grid2D(nx=3, ny=3), value=1.0, name="plane")
    both = Viewer(vars=[phi, plane])
    assert isinstance(both, MultiViewer)
    assert_type(both.viewers, list[AbstractViewer] | tuple[AbstractViewer, ...])
    assert [type(v) for v in both.viewers] == [Matplotlib1DViewer, Matplotlib2DGridViewer]
    both.setLimits(datamin=0.0)
    both.plot()

    dummy = Viewer(vars=phi, FIPY_VIEWER="dummy")
    assert isinstance(dummy, DummyViewer)
    dummy.plot()


def test_viewers_take_a_list_that_you_keep() -> None:
    mesh = Grid1D(nx=4, dx=1.0)
    first = CellVariable(mesh=mesh, value=1.0, name="first")
    second = CellVariable(mesh=mesh, value=2.0, name="second")
    flux = FaceVariable(mesh=mesh, value=3.0, name="flux")
    # A list is invariant, so these calls need a type variable in the stubs.
    cells = [first, second]
    assert isinstance(Viewer(vars=cells), Matplotlib1DViewer)
    assert isinstance(MatplotlibViewer(vars=cells), Matplotlib1DViewer)
    lines = Matplotlib1DViewer(vars=cells)
    assert len(lines.vars) == 2
    both = [first, flux]
    assert isinstance(TSVViewer(vars=both), TSVViewer)
    viewers = [Matplotlib1DViewer(vars=first), Matplotlib1DViewer(vars=second)]
    multi = MultiViewer(viewers=viewers)
    assert len(multi.viewers) == 2
    multi.plot()


def test_matplotlib_1d_viewer() -> None:
    mesh = Grid1D(nx=4, dx=1.0)
    phi = CellVariable(mesh=mesh, value=[1.0, 2.0, 3.0, 4.0], name="phi")
    viewer = Matplotlib1DViewer(vars=phi, limits={"datamin": 0.0}, datamax=5.0, legend=None)

    # Without a title, a matplotlib viewer keeps None.
    assert_type(viewer.title, str | None)
    assert viewer.title is None
    viewer.title = "Concentration"
    assert viewer.axes.get_title() == "Concentration"

    assert_type(viewer.vars, "Sequence[CellVariable[AnyUnit]]")
    assert viewer.vars == [phi]
    assert_type(viewer.limits, dict[str, float | None])
    assert viewer.limits == {"datamin": 0.0, "datamax": 5.0}
    assert_type(viewer.axes, Axes)
    assert isinstance(viewer.axes, Axes)
    assert_type(viewer.fig, Figure | SubFigure)
    assert isinstance(viewer.fig, Figure)
    assert_type(viewer.id, int)
    assert viewer.id == viewer.fig.number
    assert_type(viewer.cmap, str | Colormap)
    assert isinstance(viewer.cmap, Colormap)
    assert_type(viewer.colorbar, Colorbar | None)
    assert viewer.colorbar is None

    lines = viewer.lines
    assert_type(lines, list[list[Line2D]])
    assert isinstance(lines[0][0], Line2D)

    assert_type(viewer.log, bool)
    viewer.log = True
    assert viewer.axes.get_yscale() == "log"
    viewer.plot()


def test_matplotlib_2d_viewers(tmp_path: Path) -> None:
    grid = Grid2D(nx=4, ny=3, dx=1.0, dy=1.0)
    phi = CellVariable(mesh=grid, value=grid.x * grid.y, name="phi")

    image = Matplotlib2DGridViewer(vars=phi, title="phi", cmap="viridis")
    assert_type(image.colorbar, Colorbar | None)
    assert isinstance(image.colorbar, Colorbar)
    aspect = image.figaspect(figaspect="auto", colorbar="vertical")
    assert_type(aspect, float)
    assert isinstance(aspect, float)
    image.plot(filename=str(tmp_path / "grid.png"))

    contour = Matplotlib2DGridContourViewer(vars=phi, levels=5, colorbar=None)
    assert_type(contour.levels, int | Sequence[float] | NDArray[np.float64] | None)
    assert contour.levels == 5
    contour.levels = [0.0, 1.0, 2.0]
    contour.plot()

    triangles = Tri2D(nx=2, ny=2)
    psi = CellVariable(mesh=triangles, value=triangles.x)
    polygons = Matplotlib2DViewer(vars=psi, colorbar="horizontal")
    assert_type(polygons.collection, PolyCollection)
    assert isinstance(polygons.collection, PolyCollection)
    polygons.plot()

    chosen = MatplotlibViewer(vars=phi)
    assert_type(
        chosen,
        Matplotlib1DViewer | Matplotlib2DGridViewer | Matplotlib2DViewer | MatplotlibVectorViewer,
    )
    assert isinstance(chosen, Matplotlib2DGridViewer)


def test_matplotlib_2d_contour_viewer_needs_an_old_matplotlib() -> None:
    # FiPy 4.0.3 imports matplotlib.mlab.griddata. Matplotlib 3.1 removed it.
    triangles = Tri2D(nx=2, ny=2)
    psi = CellVariable(mesh=triangles, value=1.0)
    with pytest.raises(expected_exception=ImportError):
        Matplotlib2DContourViewer(vars=psi)


def test_matplotlib_vector_and_stream_viewers() -> None:
    grid = Grid2D(nx=5, ny=5)
    phi = CellVariable(mesh=grid, value=grid.x**2 + grid.y)

    arrows = MatplotlibVectorViewer(vars=phi.grad, scale=10.0)
    assert_type(arrows.indices, NDArray[np.int64])
    assert arrows.indices.dtype == np.int64
    assert len(arrows.indices) == grid.numberOfCells
    arrows.quiver(sparsity=10)
    assert len(arrows.indices) == 10
    arrows.plot()

    flux = FaceVariable(mesh=grid, value=phi.faceGrad)
    face_arrows = MatplotlibVectorViewer(vars=flux, log=True)
    assert face_arrows.log
    assert len(face_arrows.indices) == grid.numberOfFaces

    stream = MatplotlibStreamViewer(vars=phi.grad, color=phi, linewidth=2.0)
    assert_type(stream.kwargs, dict[str, object])
    assert stream.kwargs["linewidth"] == 2.0
    stream.plot()


def test_tsv_viewer_writes_columns(tmp_path: Path) -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    phi = CellVariable(mesh=mesh, value=[1.0, 2.0, 3.0], name="phi")
    viewer = TSVViewer(vars=(phi,))
    assert_type(viewer.vars, "Sequence[CellVariable[AnyUnit] | FaceVariable[AnyUnit]]")
    assert viewer.title == "phi"

    viewer.plot(filename=str(tmp_path / "phi.tsv"))
    rows = (tmp_path / "phi.tsv").read_text().splitlines()
    assert rows[:2] == ["phi", "x\tphi"]
    assert rows[2:] == ["0.5\t1", "1.5\t2", "2.5\t3"]

    # FiPy 4.0.3 writes text to a binary gzip file, so ".gz" fails.
    with pytest.raises(expected_exception=TypeError):
        viewer.plot(filename=str(tmp_path / "phi.tsv.gz"))


# The log scale takes log10 of the zeros of the matrix, so NumPy gives a warning.
@pytest.mark.filterwarnings("ignore::RuntimeWarning")
def test_sparse_matrix_viewer() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    phi = CellVariable(mesh=mesh, value=0.0)
    phi.constrain(value=1.0, where=mesh.facesLeft)
    eq = DiffusionTerm(coeff=1.0)
    eq.cacheMatrix()
    eq.cacheRHSvector()
    eq.solve(var=phi)
    matrix = eq.matrix
    rhs = eq.RHSvector
    assert matrix is not None
    assert rhs is not None

    viewer = MatplotlibSparseMatrixViewer(title="L")
    assert_type(viewer.id, int)
    assert isinstance(viewer.id, int)
    assert_type(viewer.aspect, float)
    assert isinstance(viewer.aspect, float)
    viewer.plot(matrix=matrix, RHSvector=rhs, log=False)
    viewer.plot(matrix=matrix, RHSvector=rhs)
