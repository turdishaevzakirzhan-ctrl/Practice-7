import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="turdisaevzakirzan",
    password=""
)

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS phonebook(
    id SERIAL PRIMARY KEY,
    username VARCHAR(100),
    phone VARCHAR(20)
)
""")

conn.commit()

cur.close()
conn.close()

print("Table created")