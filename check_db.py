import sqlite3
from pathlib import Path


def inspect_db(path: Path) -> None:
    print(f"\n=== {path} exists: {path.exists()}, size: {path.stat().st_size if path.exists() else 'n/a'}")
    if not path.exists():
        return
    try:
        con = sqlite3.connect(path)
        cur = con.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cur.fetchall()
        print("tables:", tables)
        if ("Students",) in tables:
            cur.execute("SELECT id,name,age,grade FROM Students")
            rows = cur.fetchall()
            print("rows:", rows)
        con.close()
    except Exception as e:
        print("error:", e)


if __name__ == "__main__":
    for db in [Path("database.db"), Path("orm_database.db")]:
        inspect_db(db)

