"""The operations a migration uses to change the database structure.

Every migration's ``upgrade()`` and ``downgrade()`` receive a ``Schema``. Make
structural changes through it rather than by importing your models, so each
migration stays a fixed record of one change however the models evolve.
"""

from collections.abc import Sequence
from typing import Any

from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import Column, DateTime, func
from sqlalchemy.engine import Connection


class Schema:
    """Changes the database structure, using Alembic to generate the SQL."""

    def __init__(self, connection: Connection) -> None:
        self._op = Operations(MigrationContext.configure(connection))

    def create_table(self, table: str, *columns: Column[Any]) -> None:
        self._op.create_table(table, *columns)

    def drop_table(self, table: str) -> None:
        self._op.drop_table(table)

    def rename_table(self, table: str, new_name: str) -> None:
        self._op.rename_table(table, new_name)

    def add_column(self, table: str, column: Column[Any]) -> None:
        self._op.add_column(table, column)

    def drop_column(self, table: str, column: str) -> None:
        self._op.drop_column(table, column)

    def alter_column(self, table: str, column: str, **changes: Any) -> None:
        """Change a column, e.g. ``nullable=False`` or ``new_column_name="email"``.

        MySQL needs the column's current type for most changes, so pass
        ``existing_type`` too. The keywords are those of Alembic's ``alter_column``.
        """
        self._op.alter_column(table, column, **changes)

    def create_index(self, table: str, columns: Sequence[str], *, unique: bool = False) -> None:
        self._op.create_index(index_name(table, columns), table, list(columns), unique=unique)

    def drop_index(self, table: str, columns: Sequence[str]) -> None:
        self._op.drop_index(index_name(table, columns), table_name=table)

    def execute(self, sql: str) -> None:
        """Run raw SQL, e.g. to backfill data after adding a column."""
        self._op.execute(sql)


def index_name(table: str, columns: Sequence[str]) -> str:
    """The name ``create_index`` gives an index, so ``drop_index`` can find it."""
    return f"ix_{table}_{'_'.join(columns)}"


def timestamps() -> tuple[Column[Any], Column[Any]]:
    """``created_at`` and ``updated_at`` columns that default to the current time."""
    return (
        Column("created_at", DateTime, nullable=False, server_default=func.current_timestamp()),
        Column("updated_at", DateTime, nullable=False, server_default=func.current_timestamp()),
    )
