import psycopg2
import csv

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="turdisaevzakirzan",
    password=""
)

cur = conn.cursor()

cur.execute(
    "DELETE FROM phonebook WHERE username=%s",
    ("Anna",)
)


cur.close()
conn.close()