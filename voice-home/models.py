import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_name="voice_home.db"):
        self.db_name = db_name
        self.init_db()

    def init_db(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS actions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                device TEXT,
                action TEXT,
                timestamp TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def log_action(self, device, action):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        timestamp = datetime.now().isoformat()
        cursor.execute('INSERT INTO actions (device, action, timestamp) VALUES (?, ?, ?)', (device, action, timestamp))
        conn.commit()
        conn.close()

    def get_logs(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM actions ORDER BY timestamp DESC')
        logs = cursor.fetchall()
        conn.close()
        return logs
