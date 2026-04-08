import sqlite3
from pathlib import Path

def read_sqlite_database(db_path):
    """
    Read and display data from an SQLite database file.
    
    Args:
        db_path (str): Path to the SQLite database file
    """
    # Check if the database file exists
    if not Path(db_path).exists():
        print(f"Error: Database file '{db_path}' not found.")
        return
    
    try:
        # Connect to the database
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()
        
        # Get all table names in the database
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        if not tables:
            print("No tables found in the database.")
            return
        
        print(f"Found {len(tables)} table(s):\n")
        
        # Display data from each table
        for (table_name,) in tables:
            print(f"--- Table: {table_name} ---")
            
            # Get column names
            cursor.execute(f"PRAGMA table_info({table_name});")
            columns = cursor.fetchall()
            column_names = [col[1] for col in columns]
            
            # Display column names
            print("Columns:", ", ".join(column_names))
            
            # Fetch and display rows
            cursor.execute(f"SELECT * FROM {table_name};")
            rows = cursor.fetchall()
            
            if rows:
                for row in rows:
                    print(row)
            else:
                print("(No data in table)")
            
            print()  # Blank line between tables
        
        connection.close()
        print("Database read successfully!")
        
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    # Replace with the path to your SQLite database file
    database_path = "your_database.db"
    
    read_sqlite_database(database_path)
