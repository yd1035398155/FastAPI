"""Apply and roll back the migrations in app/database/.

Run from the project root (``fastapi-foundry migrate`` does this for you):

    python -m app.database.migrator migrate    # apply pending migrations
    python -m app.database.migrator rollback   # revert the last batch
    python -m app.database.migrator status     # list migrations and their state

Applied migrations are recorded in the ``foundry_migrations`` table. Each
``migrate`` run is one batch, and ``rollback`` reverts the latest batch.
"""

import importlib.util
import re
import sys
from collections.abc import Callable
from pathlib import Path
from types import ModuleType

from sqlalchemy import Column, Integer, MetaData, String, Table, delete, insert, select
from sqlalchemy.engine import Connection

from app.config.sqlalchemy_connection import engine
from app.database.schema import Schema

MIGRATIONS_DIR = Path(__file__).resolve().parent

# Migration files start with the timestamp ``fastapi-foundry migration`` gives
# them, which also orders them. Other modules here, like this one, are skipped.
_MIGRATION_FILE = re.compile(r"^\d{14}_\w+\.py$")

_metadata = MetaData()
migrations_table = Table(
    "foundry_migrations",
    _metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("migration", String(255), nullable=False, unique=True),
    Column("batch", Integer, nullable=False),
)


class MigrationError(Exception):
    """Raised when a migration cannot be loaded or fails to run."""


def migration_names() -> list[str]:
    """Return the names of all migration files, oldest first."""
    return sorted(
        path.stem for path in MIGRATIONS_DIR.glob("*.py") if _MIGRATION_FILE.fullmatch(path.name)
    )


def migrate() -> int:
    applied = _applied()
    pending = [name for name in migration_names() if name not in applied]
    if not pending:
        print("Nothing to migrate.")
        return 0

    batch = max(applied.values(), default=0) + 1
    for name in pending:
        print(f"Migrating:    {name}")
        # One transaction per migration. On databases where DDL is
        # transactional a failed migration is undone; MySQL commits each DDL
        # statement immediately, so check the database after a failure there.
        with engine.begin() as connection:
            _run_step(name, "upgrade", connection)
            connection.execute(insert(migrations_table).values(migration=name, batch=batch))
        print(f"Migrated:     {name}")
    return 0


def rollback() -> int:
    applied = _applied()
    if not applied:
        print("Nothing to roll back.")
        return 0

    last_batch = max(applied.values())
    for name in sorted((n for n, b in applied.items() if b == last_batch), reverse=True):
        print(f"Rolling back: {name}")
        with engine.begin() as connection:
            _run_step(name, "downgrade", connection)
            connection.execute(delete(migrations_table).where(migrations_table.c.migration == name))
        print(f"Rolled back:  {name}")
    return 0


def status() -> int:
    applied = _applied()
    names = sorted(set(migration_names()) | set(applied))
    if not names:
        print("No migrations found.")
        return 0

    print(f"{'Status':<9}{'Batch':<7}Migration")
    for name in names:
        batch = applied.get(name)
        state = "Pending" if batch is None else "Ran"
        print(f"{state:<9}{'' if batch is None else batch:<7}{name}")
    return 0


def _applied() -> dict[str, int]:
    """Return applied migrations and their batch, creating the table if needed."""
    _metadata.create_all(engine)
    with engine.connect() as connection:
        rows = connection.execute(select(migrations_table.c.migration, migrations_table.c.batch))
        return {name: batch for name, batch in rows}


def _run_step(name: str, step: str, connection: Connection) -> None:
    try:
        function: Callable[[Schema], None] = getattr(_load(name), step)
        function(Schema(connection))
    except Exception as error:
        raise MigrationError(f"{name}: {error}") from error


def _load(name: str) -> ModuleType:
    path = MIGRATIONS_DIR / f"{name}.py"
    if not path.is_file():
        raise MigrationError(f"migration file '{path.name}' not found in app/database/")
    # Migration names start with a digit, so they are loaded by path, not imported.
    spec = importlib.util.spec_from_file_location(f"migration_{name}", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_ACTIONS: dict[str, Callable[[], int]] = {
    "migrate": migrate,
    "rollback": rollback,
    "status": status,
}


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1 or args[0] not in _ACTIONS:
        print(f"Usage: python -m app.database.migrator {{{'|'.join(_ACTIONS)}}}", file=sys.stderr)
        return 2
    try:
        return _ACTIONS[args[0]]()
    except MigrationError as error:
        # Flush progress first, so a piped log shows the error after it.
        sys.stdout.flush()
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
