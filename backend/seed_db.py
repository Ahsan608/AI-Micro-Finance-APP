
import sqlite3
from passlib.context import CryptContext
from datetime import date

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def seed_db():
    conn = sqlite3.connect('d:/RANA_FYP/backend/microfinance.db')
    cursor = conn.cursor()
    
    # Check if user exists
    cursor.execute("SELECT id FROM users WHERE username = 'ahsan'")
    if cursor.fetchone():
        print("User 'ahsan' already exists.")
        conn.close()
        return

    password_hash = pwd_context.hash("Password123")
    
    try:
        cursor.execute("""
            INSERT INTO users (name, father_name, date_of_birth, email, cnic, phone_number, username, password_hash, balance)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, ("Ahsan", "Father Name", "1995-01-01", "ahsan@example.com", "1234567890123", "03001234567", "ahsan", password_hash, 10000.0))
        conn.commit()
        print("User 'ahsan' created successfully with password 'Password123'")
    except Exception as e:
        print(f"Error seeding DB: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    seed_db()
