import sqlite3
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path='database.db'):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        """
        Initialize the database and create tables if they don't exist.
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Create scans table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                prediction INTEGER NOT NULL,
                risk_score REAL NOT NULL,
                risk_level TEXT NOT NULL,
                features TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        conn.commit()
        conn.close()

    def save_scan_result(self, url, prediction, risk_score, risk_level, features):
        """
        Save a scan result to the database.
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Convert features dict to string
        features_str = str(features)

        cursor.execute('''
            INSERT INTO scans (url, prediction, risk_score, risk_level, features)
            VALUES (?, ?, ?, ?, ?)
        ''', (url, prediction, risk_score, risk_level, features_str))

        conn.commit()
        conn.close()

    def get_scan_history(self, limit=50):
        """
        Get recent scan history.
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, url, prediction, risk_score, risk_level, timestamp
            FROM scans
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (limit,))

        results = cursor.fetchall()
        conn.close()

        # Convert to list of dicts
        history = []
        for row in results:
            history.append({
                'id': row[0],
                'url': row[1],
                'prediction': 'Phishing' if row[2] == 1 else 'Legitimate',
                'risk_score': row[3],
                'risk_level': row[4],
                'timestamp': row[5]
            })

        return history

    def get_scan_by_id(self, scan_id):
        """
        Get a specific scan result by ID.
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, url, prediction, risk_score, risk_level, features, timestamp
            FROM scans
            WHERE id = ?
        ''', (scan_id,))

        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                'id': row[0],
                'url': row[1],
                'prediction': 'Phishing' if row[2] == 1 else 'Legitimate',
                'risk_score': row[3],
                'risk_level': row[4],
                'features': eval(row[5]) if row[5] else {},
                'timestamp': row[6]
            }
        return None