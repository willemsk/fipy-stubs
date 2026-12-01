from fipy.solvers.scipy.preconditioners.scipyPreconditioner import ScipyPreconditioner

__all__ = ["SmoothedAggregationPreconditioner"]

# A preconditioner for the SciPy solvers from the smoothed aggregation
# multigrid of PyAMG. It needs PyAMG.
class SmoothedAggregationPreconditioner(ScipyPreconditioner):
    def __init__(self) -> None: ...
