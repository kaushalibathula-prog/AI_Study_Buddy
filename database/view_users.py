import sqlite3
import os

# Tracks the absolute path to your data folder cleanly
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'studybuddy.db')

def inspect_users_table():
    if not os.path.exists(DB_PATH):
        print(f"❌ Database file not found at: {DB_PATH}")
        print("Please run your Streamlit app or check if data/studybuddy.db exists.")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT id, name, email, password FROM users;")
        rows = cursor.fetchall()

        print("\n================ 🖥️ SQLITE DATA STORAGE LOGS ================")
        if not rows:
            print("The 'users' table is currently empty! Go ahead and register a user via the UI.")
        else:
            for row in rows:
                print(f"ID: {row[0]} | Name: {row[1]} | Email: {row[2]} | Password: {row[3]}")
        print("============================================================\n")

    except sqlite3.OperationalError as e:
        print(f"❌ Operational Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    inspect_users_table()