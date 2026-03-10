
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import sqlite3
import os

app = FastAPI()

# db path
DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")

class ExpenseCreate(BaseModel):
    date:str
    amount:float
    category:str
    subcategory: Optional[str] = None
    note: Optional[str] = None

@app.on_event("startup")
def start_app_cycle():
    with sqlite3.connect(DB_PATH) as c:
        c.execute("""
            CREATE TABLE IF NOT EXISTS expenses(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                subcategory TEXT DEFAULT '',
                note TEXT DEFAULT ''
            )
        """)



@app.post("/add_expense_details")
def add_expense_details(payload: ExpenseCreate):
    '''Add a new expense entry to the database.'''
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute(
            """
                INSERT INTO expenses 
                (date, amount, category, subcategory, note) 
                VALUES (?,?,?,?,?)
            """,
            (payload.date, payload.amount, payload.category, payload.subcategory, payload.note)
        )
        return {"status": "ok", "id": cur.lastrowid}
       
