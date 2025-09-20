from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from uuid import uuid4
import sqlite3
from fastapi.middleware.cors import CORSMiddleware
import os

# Database path
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data.db")

# Initialize SQLite database
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS entries (
        id TEXT PRIMARY KEY,
        service TEXT,
        username TEXT,
        password TEXT
    )''')
    conn.commit()
    conn.close()

init_db()

# FastAPI app
app = FastAPI(title="Password Manager Backend")

# Allow CORS for frontend (React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response models
class EntryIn(BaseModel):
    service: str
    username: str
    password: str

class EntryOut(EntryIn):
    id: str

# Get all entries
@app.get("/api/entries", response_model=List[EntryOut])
def list_entries():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id, service, username, password FROM entries")
    rows = c.fetchall()
    conn.close()
    return [{"id": r[0], "service": r[1], "username": r[2], "password": r[3]} for r in rows]

# Add a new entry
@app.post("/api/entries", response_model=EntryOut)
def add_entry(payload: EntryIn):
    entry_id = str(uuid4())
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO entries (id, service, username, password) VALUES (?, ?, ?, ?)",
              (entry_id, payload.service, payload.username, payload.password))
    conn.commit()
    conn.close()
    return {"id": entry_id, "service": payload.service, "username": payload.username, "password": payload.password}

# Delete entry by ID
@app.delete("/api/entries/{entry_id}")
def delete_entry(entry_id: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
    changed = c.rowcount
    conn.commit()
    conn.close()
    if changed == 0:
        raise HTTPException(status_code=404, detail="Not found")
    return {"ok": True}
