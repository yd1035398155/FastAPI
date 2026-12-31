# fastapiProject

A FastAPI application.

## Learn FastAPI

New to FastAPI? Follow the step-by-step Chinese tutorial
[FastAPI 从 0 到全栈实战](docs/fastapi-from-zero-to-fullstack.md). It starts from this
repository, builds the TaskFlow API (authentication, projects, tasks, permissions, and
tests), and ends with frontend integration and deployment notes.

## Install dependencies

```bash
uv sync
```

## Configure the environment

`.env` holds your local settings and is not committed. `.env.example` lists the same keys
and is committed, so after cloning the project create your own `.env` from it:

```bash
cp .env.example .env
```

When you add a setting, add its key to `.env.example` too.

## Run the application

```bash
uv run uvicorn app.routes:app --reload --env-file .env
```

The `--env-file .env` option loads settings from `.env` before the app is imported.

## Database

`app/config/database.py` builds the SQLAlchemy URL from the `DB_*` settings in `.env`
(MySQL via PyMySQL by default). Update them with your own credentials:

```text
DB_CONNECTION=mysql+pymysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=<database>
DB_USERNAME=<user>
DB_PASSWORD=<password>
```

Special characters in the username or password need no escaping. To use a complete
URL instead, set `DATABASE_URL`; it takes precedence over the `DB_*` settings.

Use `get_db` as a FastAPI dependency to get a session per request:

```python
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.config.sqlalchemy_connection import get_db


@app.get("/items")
def list_items(db: Annotated[Session, Depends(get_db)]) -> list[dict]:
    ...
```

## URLs

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- OpenAPI schema: http://127.0.0.1:8000/openapi.json
