import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="turdisaevzakirzan",         
    password=""
)

cur = conn.cursor()

name = input("Enter name: ")
phone = input("Enter phone: ")

cur.execute(
    "INSERT INTO phonebook(username, phone) VALUES(%s,%s)",
    (name, phone)
)

conn.commit()

cur.close()
conn.close()

print("Inserted successfully")