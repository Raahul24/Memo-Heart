import sqlite3
import os
from datetime import datetime

DB_PATH = "memoheart.db"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    # People Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS people (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            relation_type TEXT,
            contact_email TEXT,
            contact_phone TEXT,
            contact_telegram TEXT
        )
    ''')

    # Events Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            person_id INTEGER,
            event_name TEXT NOT NULL,
            event_date TEXT NOT NULL, -- Format: YYYY-MM-DD
            recurrence TEXT DEFAULT 'yearly',
            FOREIGN KEY (person_id) REFERENCES people (id)
        )
    ''')

    # Memories Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            person_id INTEGER,
            description TEXT NOT NULL,
            date TEXT,
            place TEXT,
            media_url TEXT,
            FOREIGN KEY (person_id) REFERENCES people (id)
        )
    ''')

    # Preferences Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS preferences (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            person_id INTEGER,
            preferred_language TEXT DEFAULT 'English',
            preferred_channel TEXT DEFAULT 'email', -- email, whatsapp, telegram
            notify_user_before_send BOOLEAN DEFAULT 1,
            schedule_offset_hours INTEGER DEFAULT 6, -- Hours before event to notify/send
            FOREIGN KEY (person_id) REFERENCES people (id)
        )
    ''')

    # Message Logs Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS message_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id INTEGER,
            generated_message TEXT,
            status TEXT DEFAULT 'draft', -- draft, approved, sent, failed
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (event_id) REFERENCES events (id)
        )
    ''')

    conn.commit()
    conn.close()
    print(f"Database initialized at {DB_PATH}")

def add_person(name, relation_type, email=None, phone=None, telegram=None):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO people (name, relation_type, contact_email, contact_phone, contact_telegram) VALUES (?, ?, ?, ?, ?)',
                   (name, relation_type, email, phone, telegram))
    person_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return person_id

def add_event(person_id, event_name, event_date):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO events (person_id, event_name, event_date) VALUES (?, ?, ?)',
                   (person_id, event_name, event_date))
    event_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return event_id

def add_memory(person_id, description, date=None, place=None, media_url=None):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO memories (person_id, description, date, place, media_url) VALUES (?, ?, ?, ?, ?)',
                   (person_id, description, date, place, media_url))
    conn.commit()
    conn.close()

def add_preference(person_id, language='English', channel='email', notify=True, offset=6):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO preferences (person_id, preferred_language, preferred_channel, notify_user_before_send, schedule_offset_hours) VALUES (?, ?, ?, ?, ?)',
                   (person_id, language, channel, notify, offset))
    conn.commit()
    conn.close()

def get_events_for_date(target_date):
    """
    Fetch events matching the target date (ignoring year for recurring events if needed, 
    but for simplicity in this prototype we might check exact match or handle recurrence logic).
    Here we'll do a simple substring match for MM-DD if we assume yearly recurrence.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    # Simple logic: get all events and filter in python for MM-DD match to handle yearly recurrence
    cursor.execute('SELECT e.*, p.name as person_name, p.contact_email, p.contact_phone FROM events e JOIN people p ON e.person_id = p.id')
    all_events = cursor.fetchall()
    conn.close()
    
    matching_events = []
    target_md = target_date[5:] # MM-DD
    
    for event in all_events:
        event_md = event['event_date'][5:]
        if event_md == target_md:
            matching_events.append(dict(event))
            
    return matching_events

def get_person_details(person_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM people WHERE id = ?', (person_id,))
    person = cursor.fetchone()
    
    cursor.execute('SELECT * FROM memories WHERE person_id = ?', (person_id,))
    memories = cursor.fetchall()
    
    cursor.execute('SELECT * FROM preferences WHERE person_id = ?', (person_id,))
    prefs = cursor.fetchone()
    
    conn.close()
    return dict(person) if person else None, [dict(m) for m in memories], dict(prefs) if prefs else None

if __name__ == "__main__":
    init_db()
