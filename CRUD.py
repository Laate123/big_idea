import sqlite3

conn = sqlite3.connect("school.db")
cur = conn.cursor()

# Create a table
cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        score INTEGER
)
""")

# Create (insert) rows
cur.execute("INSERT INTO students (name, score) VALUES (?, ?)", ("Esi", 88))
cur.execute("INSERT INTO students (name, score) VALUES (?, ?)", ("Yaw", 74))
conn.commit()    # save the changes

# Read
cur.execute("SELECT name, score FROM students WHERE score > ? ORDER BY score DESC", (75,))
for name, score in cur.fetchall():
    print(name, score)

# Update
cur.execute("UPDATE students SET score = ? WHERE name = ?", (80, "Yaw"))

# Delete
cur.execute("DELETE FROM students WHERE name = ?", ("Yaw",))

conn.commit()
conn.close()