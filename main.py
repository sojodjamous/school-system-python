import sqlite3

def init_db():
    conn = sqlite3.connect("school.db")
    c = conn.cursor()

   
    c.execute("""
        CREATE TABLE IF NOT EXISTS classes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    
    c.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,py
            age INTEGER,
            grade TEXT,
            class_id INTEGER,
            FOREIGN KEY (class_id) REFERENCES classes(id)
        )
    """)

    conn.commit()
    conn.close()
    print("✅ Database and tables initialized successfully!")
    print("✅ Database and tables initialized successfully!")


if __name__ == "__main__":
    init_db()
