import sqlite3

# Connect to your SQLite database
conn = sqlite3.connect('OOP.db')
cursor = conn.cursor()

# Execute a SELECT query to get all data from the sales table
cursor.execute("SELECT * FROM expiration")

# Fetch all rows
rows = cursor.fetchall()

# Print each row
for row in rows:
    print(row)

# Close the connection
conn.close()
