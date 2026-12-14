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

print("Таблица успешно создана и заполнена!")
con.close()
