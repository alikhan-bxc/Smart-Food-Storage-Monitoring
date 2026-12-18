
import sqlite3
from datetime import datetime

DB_NAME = "food_storage.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT NOT NULL,
            temperature REAL NOT NULL,
            humidity REAL NOT NULL,
            source TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT NOT NULL,
            level TEXT NOT NULL,
            message TEXT NOT NULL,
            status TEXT DEFAULT 'ACTIVE',
            timestamp TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            warning_temp REAL DEFAULT 6.0,
            critical_temp REAL DEFAULT 8.0
        )
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO settings (id)
        VALUES (1)
    """)

    conn.commit()
    conn.close()


def save_reading(device_id, temperature, humidity, source):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO readings
        (device_id, temperature, humidity, source, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        device_id,
        temperature,
        humidity,
        source,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def get_latest_reading():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM readings
        ORDER BY id DESC LIMIT 1
    """)

    result = cursor.fetchone()
    conn.close()

    return result


def get_reading_history(limit=100):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM readings
        ORDER BY id DESC LIMIT ?
    """, (limit,))

    results = cursor.fetchall()
    conn.close()

    return results


def save_alert(device_id, level, message):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO alerts
        (device_id, level, message, timestamp)
        VALUES (?, ?, ?, ?)
    """, (
        device_id,
        level,
        message,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def get_alerts():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM alerts
        ORDER BY id DESC
    """)

    results = cursor.fetchall()
    conn.close()

    return results


def get_settings():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT warning_temp, critical_temp
        FROM settings WHERE id = 1
    """)

    result = cursor.fetchone()
    conn.close()

    return result


def update_settings(warning_temp, critical_temp):
    if warning_temp >= critical_temp:
        raise ValueError("Warning temperature must be lower than critical temperature.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE settings
        SET warning_temp = ?, critical_temp = ?
        WHERE id = 1
    """, (warning_temp, critical_temp))

    conn.commit()
    conn.close()
