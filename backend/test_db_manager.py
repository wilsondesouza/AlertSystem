import sqlite3
import unittest
from datetime import datetime, timedelta
from unittest.mock import patch

import db_manager


class RecentAveragedReadingsTests(unittest.TestCase):
    def test_reads_recent_average_columns_as_alert_metrics(self):
        now = datetime.now(db_manager.BR_TZ).replace(microsecond=0)
        recent_timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
        old_timestamp = (now - timedelta(minutes=11)).strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        conn = sqlite3.connect(":memory:")
        try:
            conn.execute("""
                CREATE TABLE sistema_info_media (
                    id INTEGER PRIMARY KEY,
                    timestamp TEXT,
                    cpu_media REAL,
                    ram_media REAL,
                    temperatura_media REAL,
                    potencia_media REAL
                )
            """)
            conn.executemany("""
                INSERT INTO sistema_info_media
                (timestamp, cpu_media, ram_media, temperatura_media, potencia_media)
                VALUES (?, ?, ?, ?, ?)
            """, [
                (recent_timestamp, 21.5, 42.0, 55.0, 8.2),
                (old_timestamp, 10.0, 20.0, 30.0, 4.0),
            ])

            with patch("db_manager.sqlite3.connect", return_value=conn):
                readings = db_manager.get_recent_readings(minutes=10)
        finally:
            conn.close()

        self.assertEqual(len(readings), 1)
        self.assertEqual(readings[0]["timestamp"], recent_timestamp)
        self.assertEqual(readings[0]["cpu"], 21.5)
        self.assertEqual(readings[0]["ram"], 42.0)
        self.assertEqual(readings[0]["temperatura"], 55.0)
        self.assertEqual(readings[0]["potencia"], 8.2)


if __name__ == "__main__":
    unittest.main()
