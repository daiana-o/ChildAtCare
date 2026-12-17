import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
DATABASE = PROJECT_DIR / "instance" / "childatcare.db"


def connect():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    DATABASE.parent.mkdir(exist_ok=True)

    with connect() as connection:
        schema = (PROJECT_DIR / "schema.sql").read_text(encoding="utf-8")
        connection.executescript(schema)