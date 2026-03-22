import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="turdisaevzakirzan",
    password=""
)

cur = conn.cursor()

cur.execute("SELECT * FROM phonebook")

rows = cur.fetchall()

for r in rows:
    print(r)

cur.close()
conn.close()