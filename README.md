# fipy-stubs

Type stubs for [FiPy](https://github.com/usnistgov/fipy) 4.0.3, the
finite-volume solver of partial differential equations from NIST.

**Status:** work in progress. The stubs come from `stubgen`, and most types
are not complete yet. Do not use this package yet.

## Checks

```shell
uv sync --locked
uv run --locked python -m mypy.stubtest fipy
uv run --locked pyright --verifytypes fipy --ignoreexternal
```

`stubtest` compares each stub with FiPy at run time. `--verifytypes` gives
the percentage of the public names that have a complete type.
