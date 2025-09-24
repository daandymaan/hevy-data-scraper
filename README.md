# Hevy Data Scraper

A small Python application for scraping/exporting workout data from Hevy and persisting it to PostgreSQL. The codebase is organized with clear layers: HTTP/Hevy/DB clients, mappers, DAOs, and models.

## Features
- Fetch workouts, exercises, segments, and sets from Hevy
- Map remote payloads to internal models
- Persist to PostgreSQL via DAOs
- Simple, modular architecture for extension

## Project structure
```
hevy-data-scraper/
  clients/
    hevy_client.py      # Hevy-specific higher-level API client
    http_client.py      # Low-level HTTP client wrapper
    pgsql_client.py     # PostgreSQL connection/utility
  dao/
    exercise_dao.py
    routine_dao.py
    segment_dao.py
    set_dao.py
    workout_dao.py
  loggers/
    hevy_logger.py      # Logging setup
  mappers/
    exercise_mapper.py
    routine_mapper.py
    workout_mapper.py
  models/
    exercise.py
    routine.py
    segment.py
    set.py
    workout.py
  hevy_main.py          # Entrypoint script
  requirements.txt
```

## Prerequisites
- Python 3.10+ (3.11 recommended)
- PostgreSQL 12+

## Quick start (Windows PowerShell)
```powershell
# 1) Clone
# git clone https://github.com/your-org/hevy-data-scraper.git
# cd hevy-data-scraper

# 2) Create & activate venv
py -3 -m venv .venv
. .\.venv\Scripts\Activate.ps1

# 3) Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4) Configure environment (see below), then run
$env:LOG_LEVEL = "INFO"
python hevy_main.py
```

## Configuration
Set configuration via environment variables. Create a local `.env` if you use a loader, otherwise export in your shell. Common settings:

- Hevy/API
  - `HEVY_API_BASE_URL` — Base URL for Hevy API (if configurable)
  - `HEVY_API_TOKEN` — Bearer/API token if required
  - `HTTP_TIMEOUT_SECONDS` — Request timeout (default sensible in code)

- PostgreSQL
  - `PGHOST` — e.g. `localhost`
  - `PGPORT` — e.g. `5432`
  - `PGDATABASE` — database name
  - `PGUSER` — database user
  - `PGPASSWORD` — database password

- Logging
  - `LOG_LEVEL` — `DEBUG` | `INFO` | `WARNING` | `ERROR`

If you prefer a template, copy this into `.env.example` and fill values locally:
```
HEVY_API_BASE_URL=https://api.hevyapp.com
HEVY_API_TOKEN=
HTTP_TIMEOUT_SECONDS=30

PGHOST=localhost
PGPORT=5432
PGDATABASE=hevy
PGUSER=postgres
PGPASSWORD=postgres

LOG_LEVEL=INFO
```

## Running
Basic run:
```bash
python hevy_main.py
```

If `hevy_main.py` supports CLI options (date ranges, limits, dry-run, etc.), you can discover them with:
```bash
python hevy_main.py -h
```

## Development
### Recommended tooling
- Formatter: `black`
- Linter: `ruff`
- Type checking: `mypy`
- Testing: `pytest`

Install dev tools:
```bash
pip install black ruff mypy pytest
```

Format and lint:
```bash
black .
ruff check .
```

Type check:
```bash
mypy .
```

Run tests (when tests are added):
```bash
pytest -q
```

## Troubleshooting
- Connection errors to PostgreSQL: verify `PG*` env vars and that the DB is reachable from your host.
- Hevy API 401/403: confirm `HEVY_API_TOKEN` is set and valid.
- Timeouts: increase `HTTP_TIMEOUT_SECONDS` or reduce concurrency (if implemented).
- Duplicate rows: ensure unique constraints and/or idempotent upserts in the DAOs.

## Roadmap / Ideas
- Add CLI flags (date range, user, resume, dry-run, log level)
- Retries with exponential backoff and rate-limit handling
- Batch inserts and upserts, DB indexes for hot paths
- Progress bars and basic metrics
- Dockerfile and CI pipeline

