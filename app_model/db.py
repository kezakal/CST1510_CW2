
import sqlite3
from pathlib import Path
PROJECT = Path(__file__).parent.parent

DB_PATH = PROJECT / "DATA" / "app.db"

def connect_database():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)


    conn = sqlite3.connect(DB_PATH)

    return conn
