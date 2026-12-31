"""Database configuration read from environment variables."""

import os

from sqlalchemy.engine import URL

DB_CONNECTION: str = os.getenv("DB_CONNECTION", "mysql+pymysql")
DB_HOST: str = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT: int = int(os.getenv("DB_PORT", "3306"))
DB_DATABASE: str = os.getenv("DB_DATABASE", "fastapiproject")
DB_USERNAME: str = os.getenv("DB_USERNAME", "root")
DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")

# URL.create escapes special characters in the username and password.
# A complete DATABASE_URL, if set, takes precedence over the DB_* settings.
DATABASE_URL: str = os.getenv("DATABASE_URL") or URL.create(
    drivername=DB_CONNECTION,
    username=DB_USERNAME,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_DATABASE,
).render_as_string(hide_password=False)
