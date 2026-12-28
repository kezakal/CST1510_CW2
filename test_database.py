
from app_model.db import connect_database

conn = connect_database()

cur = conn.cursor()

cur.execute("SELECT * FROM records LIMIT 5")

rows = cur.fetchall()

for row in rows:
    print(row)

conn.close()

from app_model.db import connect_database
from app_model.users import register_user, login_user, get_user
from app_model.records import (
    get_all_records,
    count_records,
    search_records
)

conn = connect_database()

register_user(conn, "teststudent", "Password123")
print(login_user(conn, "teststudent", "Password123"))
print(login_user(conn, "teststudent", "wrongpassword"))
user = get_user(conn, "teststudent")
print("Stored password:", user[2])
print("Password is hashed:", user[2] != "Password123")
print("Total records:", count_records(conn))
print("\nFirst five records:")
print(get_all_records(conn).head())
print("\nCountry search:")
print(search_records(conn, "country", "United"))

conn.close()
from app_model.db import connect_database
from app_model.users import delete_user

conn = connect_database()
delete_user(conn, "teststudent")
conn.close()