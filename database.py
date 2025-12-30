import sqlite3


conn = sqlite3.connect('patients.db', check_same_thread=False)
cursor = conn.cursor()


cursor.execute('''
CREATE TABLE IF NOT EXISTS patients (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
age INTEGER,
symptoms TEXT,
diagnosis TEXT
)
''')


conn.commit()