
import pandas as pd

from app_model.db import connect_database


conn = connect_database()

from pathlib import Path

PROJECT = Path(__file__).parent
CSV_PATH = PROJECT / "DATA" / "raw.csv"

df = pd.read_csv(CSV_PATH)

df.to_sql(
    "records",
    conn,
    if_exists="replace",
    index=False
)

cur = conn.cursor()

cur.execute("SELECT COUNT(*) FROM records")

total = cur.fetchone()[0]

print("Database created successfully!")
print("Records transferred:", total)

conn.close()


from pathlib import Path

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.records import load_csv, count_records


PROJECT = Path(__file__).parent
CSV_PATH = PROJECT / "DATA" / "raw.csv"


def main():
    conn = connect_database()

    try:
        # Create the users table
        create_user_table(conn)

        # Load the COVID CSV into the records table
        if not CSV_PATH.exists():
            raise FileNotFoundError(CSV_PATH)

        total = load_csv(conn, CSV_PATH)

        print("Database setup successful!")
        print("COVID records loaded:", total)
        print("Total records in database:", count_records(conn))

    finally:
        conn.close()


if __name__ == "__main__":
    main()
