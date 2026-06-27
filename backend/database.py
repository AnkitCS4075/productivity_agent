"""
Database initialization and management
"""

import sqlite3
import os
from datetime import datetime

DB_PATH = "data/productivity.db"

def init_db():
    """Initialize SQLite database with required tables"""
    os.makedirs("data", exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Todos table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS todos (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT DEFAULT 'medium',
            status TEXT DEFAULT 'pending',
            due_date TEXT,
            created_at TEXT,
            completed_at TEXT
        )
    """)
    
    # Meetings table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meetings (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            start_time TEXT,
            duration_minutes INTEGER,
            attendees TEXT,
            description TEXT,
            notes TEXT,
            summary TEXT,
            action_items TEXT,
            created_at TEXT
        )
    """)
    
    # Calendar events table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS calendar_events (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            start_time TEXT,
            end_time TEXT,
            description TEXT,
            attendees TEXT,
            created_at TEXT
        )
    """)
    
    # Slides table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS slides (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            file_path TEXT,
            created_at TEXT,
            last_modified TEXT
        )
    """)
    
    conn.commit()
    conn.close()

def get_db_connection():
    """Get database connection"""
    return sqlite3.connect(DB_PATH)
