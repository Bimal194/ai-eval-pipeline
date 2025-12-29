
import sqlite3
import json
import asyncio
from pathlib import Path

DB_PATH = Path("evaluations.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS conversations
                 (conversation_id TEXT PRIMARY KEY, data TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS evaluations
                 (conversation_id TEXT PRIMARY KEY, data TEXT)''')
    conn.commit()
    conn.close()

async def store_conversation(conv):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO conversations VALUES (?, ?)",
              (conv["conversation_id"], json.dumps(conv)))
    conn.commit()
    conn.close()

async def get_conversation(cid):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT data FROM conversations WHERE conversation_id = ?", (cid,))
    row = c.fetchone()
    conn.close()
    return json.loads(row[0]) if row else None

async def store_evaluation(cid, result):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO evaluations VALUES (?, ?)",
              (cid, json.dumps(result)))
    conn.commit()
    conn.close()

def get_evaluation(cid):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT data FROM evaluations WHERE conversation_id = ?", (cid,))
    row = c.fetchone()
    conn.close()
    return json.loads(row[0]) if row else None

# Initialize DB on import
init_db()
