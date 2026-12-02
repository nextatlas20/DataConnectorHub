# DataConnectorHub

Shared workspace for the ingestion connector platform.

Every connector lives in its own directory under `features/<connector-name>/`
and follows the packaging checklist in `docs/packaging-spec.md`. Connectors are
promoted into a quarterly release by the integration lead; the release train for
this quarter is tracked on the team's Notion board.

Do not commit generated artefacts (`dist/`, `build/`, `.venv/`) to this
repository.
