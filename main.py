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

print("=== Все записи ===")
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
