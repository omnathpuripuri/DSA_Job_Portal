import sqlite3

db = sqlite3.connect("database.db")
cur = db.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    college TEXT,
    total_solved INTEGER DEFAULT 0,
    easy INTEGER DEFAULT 0,
    medium INTEGER DEFAULT 0,
    hard INTEGER DEFAULT 0
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    difficulty TEXT
)
""")

cur.execute("INSERT INTO students (name,email,password,college) VALUES ('Om','om@mail.com','123','BCA College')")
cur.execute("INSERT INTO questions (title,difficulty) VALUES ('Two Sum','Easy')")
cur.execute("INSERT INTO questions (title,difficulty) VALUES ('Binary Search','Easy')")
cur.execute("INSERT INTO questions (title,difficulty) VALUES ('Longest Substring','Medium')")

db.commit()
db.close()

print("Database created successfully")