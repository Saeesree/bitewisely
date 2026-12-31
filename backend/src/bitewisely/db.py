import sqlite3


def create_schema(conn: sqlite3.Connection) -> None:
    conn.execute(
        """ 
         CREATE TABLE IF NOT EXISTS foods (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE COLLATE NOCASE CHECK (LENGTH(TRIM(name)) > 0),
            serving_g REAL NOT NULL CHECK (serving_g > 0),
            kcal_per_gram REAL NOT NULL CHECK (kcal_per_gram >= 0),
            protein_g_per_gram REAL NOT NULL CHECK (protein_g_per_gram >= 0),
            carbs_g_per_gram REAL NOT NULL CHECK (carbs_g_per_gram >= 0),
            fat_g_per_gram REAL NOT NULL CHECK (fat_g_per_gram >= 0),
            fiber_g_per_gram REAL NOT NULL CHECK (fiber_g_per_gram >= 0),
            sugar_g_per_gram REAL NOT NULL CHECK (sugar_g_per_gram >= 0),
            sodium_mg_per_gram REAL NOT NULL CHECK (sodium_mg_per_gram >= 0)
        )
        """
    )
    conn.commit()
