from pathlib import Path

from flask import Flask, render_template_string
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


ORM_DB = Path("orm_database.db")

Base = declarative_base()
engine = create_engine(f"sqlite:///{ORM_DB}", echo=False, future=True)
SessionLocal = sessionmaker(bind=engine)


class Student(Base):
    __tablename__ = "Students"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    grade = Column(String, nullable=False)


def init_db() -> None:
    """Create tables and seed demo data if the table is empty."""
    Base.metadata.create_all(engine)
    with SessionLocal() as session:
        session.query(Student).delete()
        session.add_all(
            [
                Student(name="Diana", age=23, grade="B"),
                Student(name="Ethan", age=24, grade="A"),
                Student(name="Fiona", age=22, grade="A"),
                Student(name="George", age=25, grade="B"),
                Student(name="Hannah", age=21, grade="C"),
                Student(name="Ivan", age=26, grade="A"),
                Student(name="Julia", age=20, grade="B"),
            ]
        )
        session.commit()


def fetch_students() -> list[Student]:
    """Return all students ordered by id."""
    with SessionLocal() as session:
        return list(session.query(Student).order_by(Student.id).all())


app = Flask(__name__)
init_db()


@app.route("/")
def index():
    students = fetch_students()
    return render_template_string(
        """
        <!doctype html>
        <html lang="en">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Students</title>
            <style>
                body { font-family: Arial, sans-serif; background: #f5f6f8; margin: 0; padding: 24px; }
                h1 { margin-bottom: 16px; }
                table { border-collapse: collapse; width: 100%; max-width: 720px; background: #fff; }
                th, td { padding: 10px 12px; border-bottom: 1px solid #e2e4e8; text-align: left; }
                th { background: #f0f2f5; }
                .badge { display: inline-block; padding: 2px 8px; border-radius: 12px; background: #005cc5; color: #fff; font-size: 12px; }
                .wrapper { max-width: 760px; margin: 0 auto; }
                .card { background: #fff; padding: 16px 18px; border: 1px solid #e2e4e8; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }
            </style>
        </head>
        <body>
            <div class="wrapper">
                <h1>Student List <span class="badge">{{ students|length }}</span></h1>
                <div class="card">
                    <table>
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Name</th>
                                <th>Age</th>
                                <th>Grade</th>
                            </tr>
                        </thead>
                        <tbody>
                        {% for s in students %}
                            <tr>
                                <td>{{ s.id }}</td>
                                <td>{{ s.name }}</td>
                                <td>{{ s.age }}</td>
                                <td>{{ s.grade }}</td>
                            </tr>
                        {% else %}
                            <tr><td colspan="4">No students yet.</td></tr>
                        {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
        </body>
        </html>
        """,
        students=students,
    )


if __name__ == "__main__":
    # Bind to a non-default port to avoid conflicts.
    app.run(debug=True, port=8000)

