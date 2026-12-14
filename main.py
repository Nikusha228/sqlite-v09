import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")

con.execute("""
CREATE TABLE IF NOT EXISTS costumes (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")

data = [
    ("Костюм Золушки", "Сказка", 42),
    ("Костюм Короля", "Сказка", 52),
    ("Платье Снежной Королевы", "Сказка", 46),
    ("Костюм Кота в сапогах", "Сказка", 48),
    ("Мундир гусара", "История", 50),
    ("Бальное платье XIX века", "История", 44),
    ("Доспехи рыцаря", "История", 54),
    ("Скафандр астронавта", "Фантастика", 48),
    ("Костюм киборга", "Фантастика", 46),
    ("Мантия звездочёта", "Фантастика", 40),
]

count = con.execute("SELECT COUNT(*) FROM costumes").fetchone()[0]
if count == 0:
    con.executemany(
        "INSERT INTO costumes (name, category, value) VALUES (?, ?, ?)",
        data
    )
    con.commit()

def add_costume(name, category, value):
    exists = con.execute(
        "SELECT id FROM costumes WHERE name = ?", (name,)
    ).fetchone()
    if not exists:
        con.execute(
            "INSERT INTO costumes (name, category, value) VALUES (?, ?, ?)",
            (name, category, value)
        )
        con.commit()

add_costume("Костюм Пирата", "Приключения", 50)
add_costume("Костюм Эльфа", "Сказка", 44)

con.execute(
    "UPDATE costumes SET value = ? WHERE name = ?",
    (45, "Костюм Золушки")
)
con.execute(
    "DELETE FROM costumes WHERE name = ?",
    ("Мантия звездочёта",)
)
con.commit()

print("=== Все записи после добавления, обновления и удаления ===")
for row in con.execute("SELECT id, name, category, value FROM costumes"):
    print(row)

print("\n=== Костюмы из темы «Сказка» ===")
for row in con.execute("SELECT id, name, category, value FROM costumes WHERE category = 'Сказка'"):
    print(row)

print("\n=== Костюмы с размером больше 46 ===")
for row in con.execute("SELECT id, name, category, value FROM costumes WHERE value > 46"):
    print(row)

print("\n=== Сортировка по размеру (от большего к меньшему) ===")
for row in con.execute("SELECT id, name, category, value FROM costumes ORDER BY value DESC"):
    print(row)

con.close()
