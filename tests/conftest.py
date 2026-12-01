"""Settings for the tests of the viewers."""

from collections.abc import Iterator

import matplotlib
import pytest

# The Agg backend draws without a display.
matplotlib.use(backend="Agg")

from matplotlib import pyplot


@pytest.fixture(autouse=True)
def close_figures() -> Iterator[None]:
    yield
    pyplot.close(fig="all")
