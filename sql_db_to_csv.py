import sqlite3
import csv

conn = sqlite3.connect('feedback.db')
cursor = conn.cursor()
cursor.execute("SELECT * FROM feedback")

with open('feedback.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow([i[0] for i in cursor.description])
    writer.writerows(cursor.fetchall())

conn.close()
print("Database exported to feedback.csv")
