from db import get_db

def create_tables():
    db = get_db()
    cur = db.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS student(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        passwd TEXT,
        role TEXT,
        credits INTEGER DEFAULT 0,
        status_student INTEGER DEFAULT 1
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS skill(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usr_id INTEGER,
        title TEXT,
        description TEXT,
        time INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS task(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        std_id INTEGER,
        category TEXT,
        credits INTEGER,
        status TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions(
        trn_id INTEGER PRIMARY KEY AUTOINCREMENT,
        from_user INTEGER,
        to_user INTEGER,
        k_id INTEGER,
        type TEXT
    )
    """)

    db.commit()
    db.close()
