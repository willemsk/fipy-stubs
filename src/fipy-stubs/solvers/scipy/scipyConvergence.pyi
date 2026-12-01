from ..convergence import BreakdownDivergence as BreakdownDivergence, Convergence as Convergence, IterationDivergence as IterationDivergence

class SciPy_Convergence(Convergence):
    status_code: int
    status_name: str
    suite: str

class SciPy_BreakdownDivergence(BreakdownDivergence):
    status_code: int
    status_name: str
    suite: str

class SciPy_IterationDivergence(IterationDivergence):
    status_code: int
    status_name: str
    suite: str
