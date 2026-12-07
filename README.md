# Notes API

[![CI](https://github.com/MeerMusabih/notes-api/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/MeerMusabih/notes-api/actions/workflows/ci.yml)

A tiny REST service for creating and managing short notes with full-text search and usage statistics. It exists to be a
realistic-but-small application around which a full CI/CD pipeline can be built:
unit tests, linting, coverage, Docker images, load tests and staged deployments.

The whole service is a single Python process with an in-memory store, so it
starts in under a second and needs no database or external services.

## Endpoints

| Method | Path               | Description                                  | Success | Errors |
| ------ | ------------------ | -------------------------------------------- | ------- | ------ |
| GET    | `/health`          | Liveness probe                               | `200`   | –      |
| POST   | `/notes`           | Create a note (`title`, optional `content`)  | `201`   | `422`  |
| GET    | `/notes`           | List all notes                               | `200`   | –      |
| GET    | `/notes/search?q=` | Search title and content, case-insensitive   | `200`   | `422`  |
| GET    | `/notes/stats`     | Note count and total characters              | `200`   | –      |
| GET    | `/notes/{note_id}` | Fetch one note                               | `200`   | `404`  |
| DELETE | `/notes/{note_id}` | Delete one note                              | `204`   | `404`  |

Interactive API docs are served at `/docs` while the app is running.

## Requirements

- Python 3.12 or newer
- `pip`

## Run locally

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Then try it:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/notes \
     -H "Content-Type: application/json" \
     -d '{"title": "First note", "content": "Hello CI/CD"}'
curl http://localhost:8000/notes
curl "http://localhost:8000/notes/search?q=hello"
curl http://localhost:8000/notes/stats
```

## Project layout

```text
app/
  main.py     # FastAPI routes
  models.py   # Request/response models
  store.py    # Thread-safe in-memory storage
```

## Notes on behaviour

- Storage is in memory: restarting the process clears every note. That is
  intentional for a demo service and keeps tests and containers fast.
- Titles are required and limited to 200 characters; content is optional and
  limited to 10,000 characters. Both limits are enforced by Pydantic and
  surface as `422` responses.
- Search is a case-insensitive substring match over title and content; it does
  not tokenise words or rank results.

## Development

Install the test and lint tooling, then run the checks that CI runs:

```bash
pip install -r requirements-dev.txt

ruff check .          # lint
ruff format --check . # formatting
pytest -q             # tests
```

The test suite covers the storage layer directly and every HTTP endpoint through
FastAPI's `TestClient`, including edge cases (empty and whitespace-only titles,
maximum lengths, unicode, special characters) and error cases (422 validation
failures and 404s).

## License

MIT
