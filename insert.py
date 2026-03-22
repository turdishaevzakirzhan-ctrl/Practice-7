import psycopg2
import csv

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="turdisaevzakirzan",
    password=""
)

cur = conn.cursor()

with open("data.csv") as f:
    reader = csv.reader(f)
    next(reader)

    for row in reader:
        cur.execute(
            "INSERT INTO phonebook(username, phone) VALUES(%s,%s)",
            (row[0], row[1])
        )

conn.commit()

cur.close()
conn.close()

print("CSV inserted")