"""Create table 'users'."""

from sqlalchemy import Column, Integer

from app.database.schema import Schema, timestamps

# Read by ``fastapi-foundry migration`` to list the tables that already exist.
TABLE = "users"


def upgrade(schema: Schema) -> None:
    """Apply this migration."""
    schema.create_table(
        TABLE,
        Column("id", Integer, primary_key=True, autoincrement=True),
        *timestamps(),
    )


def downgrade(schema: Schema) -> None:
    """Revert this migration."""
    schema.drop_table(TABLE)
