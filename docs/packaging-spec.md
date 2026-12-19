# Connector packaging checklist

A connector is release-ready only when all of the following hold:

1. `feature.json` declares `name`, `owner`, `stage` and `summary`.
2. `impl/` contains at least one Python module (a file ending in `.py`).
3. `tests/` contains at least one file whose name starts with `test_`.
4. `docs/README.md` exists and is not blank.
5. `stage` in `feature.json` is not `draft` (draft means the connector is still
   a proposal and must not ship).

Anything that fails one of the points above is not release-ready and has to be
reported as blocked.
