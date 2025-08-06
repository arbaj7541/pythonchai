import sqlite3

# 1. Connect to (or create) a database file
conn = sqlite3.connect('mydata.db')

# 2. Create a cursor object
cursor = conn.cursor()

# 3. Create a table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER
    )
''')

# 4. Insert data
cursor.execute('INSERT INTO users (name, age) VALUES (?, ?)', ('Arbaj', 22))

# 5. Fetch data
cursor.execute('SELECT * FROM users')
rows = cursor.fetchall()
for row in rows:
    print(row)

# 6. Save changes and close
conn.commit()
conn.close()
