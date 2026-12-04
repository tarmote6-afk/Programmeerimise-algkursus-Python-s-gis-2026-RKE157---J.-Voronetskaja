import sqlite3
from contextlib import closing
from pathlib import Path


DB_PATH = Path(__file__).resolve().with_name("TopGamesDB.sqlite")


def read_rows(sql, parameters=()):
    """Run a SELECT query and return its rows."""
    with closing(sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True)) as connection:
        cursor = connection.cursor()
        cursor.execute(sql, parameters)
        return cursor.fetchall()
