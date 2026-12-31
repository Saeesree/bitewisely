import sqlite3

import pytest

from bitewisely.db import create_schema


@pytest.fixture
def conn() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    create_schema(connection)
    yield connection
    connection.close()


def test_create_schema_creates_foods_table(conn: sqlite3.Connection) -> None:
    create_schema(conn)
    row = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name = 'foods'"
    ).fetchone()
    assert row == ("foods",)


@pytest.mark.parametrize(
    "name, serving_g, kcal",
    [
        ("", 100.0, 1.65),
        (" ", 100.0, 1.65),
        ("chicken", 0.0, 1.65),
        ("chicken", -10.0, 1.65),
        ("chicken", 100.0, -1.0),
    ],
)
def test_foods_table_enforces_constraints(
    conn: sqlite3.Connection, name: str, serving_g: float, kcal: float
) -> None:
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute(
            """
            INSERT INTO foods (
                name, serving_g, kcal_per_gram, protein_g_per_gram,
                carbs_g_per_gram, fat_g_per_gram, fiber_g_per_gram,
                sugar_g_per_gram, sodium_mg_per_gram
            )
            VALUES (?, ?, ?, 0.23, 0.0, 0.036, 0.0, 0.0, 0.74)
            """,
            (name, serving_g, kcal),
        )


def test_foods_table_enforces_unique_case_insensitive_name(
    conn: sqlite3.Connection,
) -> None:
    sql = """
        INSERT INTO foods (
            name, serving_g, kcal_per_gram, protein_g_per_gram,
            carbs_g_per_gram, fat_g_per_gram, fiber_g_per_gram,
            sugar_g_per_gram, sodium_mg_per_gram
        )
        VALUES (?, 100.0, 1.65, 0.23, 0.0, 0.036, 0.0, 0.0, 0.74)
    """
    conn.execute(sql, ("Chicken breast",))
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute(sql, ("chicken breast",))


def test_foods_table_inserts_valid_row(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        INSERT INTO foods (
            name, serving_g, kcal_per_gram, protein_g_per_gram,
            carbs_g_per_gram, fat_g_per_gram, fiber_g_per_gram,
            sugar_g_per_gram, sodium_mg_per_gram
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        ("Chicken breast", 100.0, 1.65, 0.23, 0.0, 0.036, 0.0, 0.0, 0.74),
    )
    conn.commit()

    row = conn.execute(
        "SELECT id, name, serving_g, kcal_per_gram FROM foods WHERE name = ?",
        ("Chicken breast",),
    ).fetchone()

    assert row == (1, "Chicken breast", 100.0, 1.65)
