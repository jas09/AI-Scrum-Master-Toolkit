import sqlite3
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATABASE_DIR = PROJECT_ROOT / "database"
DATABASE_DIR.mkdir(exist_ok=True)

DATABASE_PATH = DATABASE_DIR / "app.db"


def get_connection():

    return sqlite3.connect(DATABASE_PATH)


def create_tables():

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS retrospectives (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sprint_name TEXT NOT NULL,
            went_well TEXT,
            improvements TEXT,
            suggestions TEXT,
            ai_analysis TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")

    connection.commit()
    connection.close()


def save_retrospective(sprint_name,went_well,improvements,suggestions,ai_analysis):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""INSERT INTO retrospectives (
            sprint_name,
            went_well,
            improvements,
            suggestions,
            ai_analysis)VALUES (?, ?, ?, ?, ?)""", (sprint_name,went_well,improvements,suggestions,ai_analysis))

    connection.commit()
    connection.close()


def get_all_retrospectives():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""SELECT id, sprint_name, went_well, improvements, suggestions, ai_analysis, created_at FROM retrospectives ORDER BY id ASC""")
    records = cursor.fetchall()
    connection.close()
    return records

# This creates a separate table for improvement actions. We keep it separate from retrospective records because one Sprint can have multiple actions.

def create_action_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS retrospective_actions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sprint_name TEXT NOT NULL,
            action_description TEXT NOT NULL,
            owner_role TEXT,
            target_sprint TEXT,
            success_metric TEXT,
            status TEXT DEFAULT 'Pending',
            outcome_notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")

    connection.commit()
    connection.close()




def save_action(sprint_name,action_description,owner_role,target_sprint,success_metric):

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""INSERT INTO retrospective_actions (
            sprint_name,
            action_description,
            owner_role,
            target_sprint,
            success_metric)VALUES (?, ?, ?, ?, ?)""", (sprint_name,action_description,owner_role,target_sprint,success_metric))

    connection.commit()
    connection.close()


def get_all_actions():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""SELECT * FROM retrospective_actions ORDER BY id DESC""")
    records = cursor.fetchall()
    connection.close()
    return records


def update_action_status(action_id, status, outcome_notes):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""UPDATE retrospective_actions SET status = ?, outcome_notes = ? WHERE id = ?""", (status, outcome_notes, action_id))

    connection.commit()
    connection.close()


def update_action_outcome(action_id, outcome_notes):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""UPDATE retrospective_actions SET outcome_notes = ? WHERE id = ? """, (outcome_notes, action_id))

    connection.commit()
    connection.close()