import sqlite3
from pathlib import Path

from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


SQLITE_DB = Path("database.db")
ORM_DB = Path("orm_database.db")

Base = declarative_base()


class Student(Base):
    __tablename__ = "Students"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    grade = Column(String, nullable=False)


def run_sqlite_demo() -> None:
    """Demonstrates basic CRUD with sqlite3."""
    conn = sqlite3.connect(SQLITE_DB)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS Students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            grade TEXT NOT NULL
        )
        """
    )

    cursor.execute("DELETE FROM Students")
    conn.commit()

    rows = [("Alice", 20, "A"), ("Bob", 22, "B"), ("Charlie", 21, "C")]
    cursor.executemany(
        "INSERT INTO Students (name, age, grade) VALUES (?, ?, ?)", rows
    )
    conn.commit()

    print("\n[sqlite3] After insert:")
    for row in cursor.execute("SELECT id, name, age, grade FROM Students"):
        print(row)

    cursor.execute("UPDATE Students SET age = age + 1 WHERE name = ?", ("Bob",))
    conn.commit()

    cursor.execute("DELETE FROM Students WHERE name = ?", ("Charlie",))
    conn.commit()

    print("\n[sqlite3] After update and delete:")
    for row in cursor.execute("SELECT id, name, age, grade FROM Students"):
        print(row)

    conn.close()


def run_sqlalchemy_demo() -> None:
    """Demonstrates basic CRUD with SQLAlchemy ORM."""
    engine = create_engine(f"sqlite:///{ORM_DB}", echo=False, future=True)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    session.query(Student).delete()
    session.add_all(
        [
            Student(name="Diana", age=23, grade="B"),
            Student(name="Ethan", age=24, grade="A"),
        ]
    )
    session.commit()

    print("\n[SQLAlchemy] Current records:")
    for student in session.query(Student).order_by(Student.id):
        print((student.id, student.name, student.age, student.grade))

    session.close()


if __name__ == "__main__":
    run_sqlite_demo()
    run_sqlalchemy_demo()

