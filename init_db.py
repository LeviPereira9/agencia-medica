import sqlite3
import os

DB_PATH = os.path.join("db", "agenda.db")
SEED_PATH = os.path.join("db", "seed.sql")

def init_db():
    connection = sqlite3.connect(DB_PATH)
    with open(SEED_PATH, "r", encoding="utf-8") as f:
        script = f.read()
    connection.executescript(script)
    connection.commit()
    connection.close()
    print(f"Banco criado/atualizado em {DB_PATH}")

if __name__ == "__main__":
    init_db()