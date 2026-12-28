
import pandas as pd

TABLE = "records"


def load_csv(conn, csv_path):
    df = pd.read_csv(csv_path)

    df.to_sql(
        TABLE,
        conn,
        if_exists="replace",
        index=False
    )

    return len(df)


def get_columns(conn):
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")

    return [column[0] for column in cur.description]


def get_all_records(conn):
    return pd.read_sql(
        f"SELECT rowid AS row_id, * FROM {TABLE}",
        conn
    )


def count_records(conn):
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {TABLE}")

    return cur.fetchone()[0]


def search_records(conn, column, text):
    if column not in get_columns(conn):
        raise ValueError("Invalid column")

    return pd.read_sql(
        f"SELECT rowid AS row_id, * FROM {TABLE} "
        f"WHERE {column} LIKE ?",
        conn,
        params=(f"%{text}%",)
    )


def add_record(conn, values):
    columns = get_columns(conn)

    if not values or not all(c in columns for c in values):
        raise ValueError("Invalid column")

    names = ", ".join(values.keys())
    placeholders = ", ".join("?" for _ in values)

    cur = conn.cursor()

    cur.execute(
        f"INSERT INTO {TABLE} ({names}) VALUES ({placeholders})",
        tuple(values.values())
    )

    conn.commit()


def update_record(conn, row_id, column, value):
    if column not in get_columns(conn):
        raise ValueError("Invalid column")

    cur = conn.cursor()

    cur.execute(
        f"UPDATE {TABLE} SET {column} = ? WHERE rowid = ?",
        (value, row_id)
    )

    conn.commit()

    return cur.rowcount


def delete_record(conn, row_id):
    cur = conn.cursor()

    cur.execute(
        f"DELETE FROM {TABLE} WHERE rowid = ?",
        (row_id,)
    )

    conn.commit()

    return cur.rowcount
