from _typeshed import Incomplete

__all__ = ['app']

class ChangeLog:
    repository: Incomplete
    auth: Incomplete
    username: Incomplete
    state: Incomplete
    after: Incomplete
    before: Incomplete
    milestone: Incomplete
    def __init__(self, repository, auth, username, state, after, before, milestone) -> None: ...
    def read_pull(self, x): ...
    def format_pull(self, x): ...
    def format_issue(self, x): ...
    gh: Incomplete
    repo: Incomplete
    collaborators: Incomplete
    def run(self): ...

app: Incomplete
