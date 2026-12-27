####Goal: file creates a SQLite database file called trades.db and, inside it, a table named trades with four columns: time, side, price, and size — each with a sensible type.
import sqlite3

# 1. Connect to the database (creates the file if it doesn't exist)
conn = sqlite3.connect("trades.db")

# 2. Create a cursor object to execute SQL commands
cursor = conn.cursor()

# 3. Write and execute the CREATE TABLE SQL statement
cursor.execute("""
    CREATE TABLE IF NOT EXISTS trades (
      time TEXT,
      side TEXT,
      size REAL,
      price REAL
    )
""")

# 4. Save (commit) the changes and close the connection
conn.commit()
conn.close()

print("Table created successfully!")