
import sqlite3
from pathlib import Path

PROJECT = Path(__file__).parent.parent

DB_PATH = PROJECT / "DATA" / "app.db"


def connect_database(db_path=DB_PATH):
    db_path = Path(db_path)

    db_path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(db_path)

    return conn
