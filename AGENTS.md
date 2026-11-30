# AGENTS.md

Async client for the Kohler Energy Management (KEM, Rehlko) API, used by the Home Assistant Kohler integration.

## Layout

- `src/aiokem/main.py`: the whole client, the `AioKem` class.
  - Auth: `authenticate()` logs in through Kohler's Okta token endpoint (`AUTHENTICATION_URL`) with email and password; `authenticate_with_refresh_token()` resumes from a stored refresh token. `check_and_refresh_token()` refreshes before expiry, and the callback set with `set_refresh_token_callback()` receives each new refresh token so the caller can store it.
  - Reads: `get_homeowner`, `get_notifications`, `get_homes`, `get_generator_data`, `get_alerts`, `get_events`, `get_maintenance_notes`. Each goes through `_retry_get_helper` → `_get_helper`, which sends the API key and bearer token to `https://api.hems.rehlko.com/kem/api/v3/...`.
  - Retries: `set_retry_policy()` sets how many times and how long to wait on `CommunicationError`/`ServerError`; a 401 makes it sign in again with the stored email and password, then retry.
- `src/aiokem/exceptions.py`: `AioKemError` and its subclasses (`AuthenticationError`, `AuthenticationCredentialsError`, `CommunicationError`, `ServerError`).
- `src/aiokem/helpers.py`: response clean-up used by `get_generator_data` (local timestamps converted with the home timezone, MAC address byte order, absolute values).
- `src/aiokem/message_logger.py`: debug logging of responses with personal fields redacted (`REDACTED_FIELDS`, `REDACTED_LISTS`). Add any new personal field here.
- `sample/sample.py`: a runnable example script.
- `tests/`: pytest with `asyncio_mode = "auto"` (no `@pytest.mark.asyncio` needed). `conftest.py` mocks the `ClientSession`; real response shapes live in `tests/fixtures/*.json` and expected parsed output in syrupy snapshots (`tests/__snapshots__/`). Tests never reach the real API.
- `docs/`: Sphinx + MyST docs, built on Read the Docs.

## Setup and checks

```sh
uv sync
uv run pytest                       # with coverage
uv run pytest --snapshot-update     # after an intended change to parsed output
pre-commit run --all-files          # ruff, ruff-format, mypy, codespell, prettier, pyproject-fmt, ...
```

Python 3.12+ is supported; CI tests 3.12 to 3.15.

## Conventions

- Keep the API async and fully typed.
- `AioKem` takes the caller's `aiohttp.ClientSession`; never create one inside the library.
- Never log or raise tokens, passwords or unredacted responses. Response logging goes through `log_json_message`.
- New endpoints need a fixture with a real (redacted) response shape and a test against it.
- Lint rules match uiprotect's ruff configuration; fix findings rather than adding ignores.

## Pull requests and releases

- PRs are squash-merged, so the PR title becomes the commit on `main`. The title must follow Conventional Commits (`feat:`, `fix:`, `chore:`, `ci:`, `docs:`, `test:`, ...) with a lowercase subject; the "Lint PR Title" CI job checks it. Individual commits on a branch are not checked.
- Fill in the PR template (`.github/PULL_REQUEST_TEMPLATE.md`).
- Releases are automatic: python-semantic-release runs on each push to `main` and picks the version from the commit type (`feat` = minor, `fix`/`perf` = patch). It bumps `pyproject.toml`, `src/aiokem/__init__.py` and `docs/conf.py`, relocks `uv.lock` and updates `CHANGELOG.md`. Do not edit versions or the changelog by hand.

## Dependencies

Dependabot opens weekly pip and monthly GitHub Actions updates. `.github/workflows/dependabot-auto-merge.yml` squash-merges minor and patch bumps once CI passes on the PR's head commit; major bumps wait for a human.
