# fipy-stubs

Type stubs for [FiPy](https://github.com/usnistgov/fipy) 4.0.3, the
finite-volume solver of partial differential equations from NIST.

**Status:** work in progress. The stubs come from `stubgen`, and most types
are not complete yet. Do not use this package yet.

## Checks

```shell
uv sync --locked
uv run --locked python -m mypy.stubtest fipy
uv run --locked python scripts/count_untyped.py
```

`stubtest` compares each stub with FiPy at run time. `count_untyped.py`
counts the parameters, returns and variables that have no complete type. A
type is not complete if it is missing, or if it contains `Incomplete` or
`Any`. `pyright --verifytypes` does not examine stub packages, so this
package does not use it.

## Licence

MIT, see [`LICENSE`](LICENSE). The stubs describe the interface of FiPy, so
[`NOTICE-FiPy.rst`](NOTICE-FiPy.rst) also gives the terms of use of FiPy.
