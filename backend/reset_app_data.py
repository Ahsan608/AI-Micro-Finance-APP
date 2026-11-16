
import sqlite3
import os
import shutil

def reset_all_data():
    backend_dir = 'd:/RANA_FYP/backend'
    
    print("--- Starting Full Data Reset ---")
    
    # 1. Reset SQLite Database
    db_path = os.path.join(backend_dir, 'microfinance.db')
    if os.path.exists(db_path):
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Get all tables
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            
            for table in tables:
                table_name = table[0]
                if table_name != 'sqlite_sequence':
                    cursor.execute(f"DELETE FROM {table_name}")
                    print(f"Cleared table: {table_name}")
            
            conn.commit()
            conn.close()
            print("SQLite database cleared successfully.")
        except Exception as e:
            print(f"Error clearing SQLite: {e}")
    
    # 2. Reset ChromaDB
    chroma_path = os.path.join(backend_dir, 'chroma_db')
    if os.path.exists(chroma_path):
        try:
            shutil.rmtree(chroma_path)
            os.makedirs(chroma_path)
            print("ChromaDB vector store reset successfully.")
        except Exception as e:
            print(f"Error resetting ChromaDB: {e}")
            
    # 3. Clear Uploaded Images
    uploads_path = os.path.join(backend_dir, 'uploads/face_images')
    if os.path.exists(uploads_path):
        try:
            for filename in os.listdir(uploads_path):
                file_path = os.path.join(uploads_path, filename)
                if os.path.isfile(file_path):
                    os.remove(file_path)
            print(f"Cleared all images in {uploads_path}")
        except Exception as e:
            print(f"Error clearing uploads: {e}")

    print("--- Reset Complete ---")

if __name__ == "__main__":
    reset_all_data()
