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
    "UPDATE phonebook SET phone=%s WHERE username=%s",
    ("999", "John")
)

cur.close()
conn.close()