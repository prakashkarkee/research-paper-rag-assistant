from __future__ import annotations

import html
import sqlite3
from pathlib import Path
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "school.db"


def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_db() as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                grade TEXT NOT NULL,
                email TEXT NOT NULL,
                notes TEXT DEFAULT ''
            )
            """
        )


def render_page(students: list[sqlite3.Row]) -> str:
    items = "".join(
        f"""
        <li>
          <div>
            <strong>{html.escape(student['name'])}</strong>
            <span>Grade: {html.escape(student['grade'])}</span>
            <span>{html.escape(student['email'])}</span>
            <small>{html.escape(student['notes'])}</small>
          </div>
          <form action="/students/{student['id']}/delete" method="post">
            <button class="danger" type="submit">Delete</button>
          </form>
        </li>
        """
        for student in students
    )

    if not items:
        items = "<p>No students added yet.</p>"
    else:
        items = f"<ul class='student-list'>{items}</ul>"

    return f"""<!doctype html>
<html lang='en'>
<head>
  <meta charset='UTF-8'>
  <meta name='viewport' content='width=device-width, initial-scale=1.0'>
  <title>School Manager</title>
  <link rel='stylesheet' href='/styles.css'>
</head>
<body>
  <main class='container'>
    <header>
      <h1>School Manager</h1>
      <p>Manage student records with quick add and delete controls.</p>
    </header>

    <section class='card'>
      <h2>Add Student</h2>
      <form action='/students' method='post' class='student-form'>
        <label>Name<input name='name' required></label>
        <label>Grade<input name='grade' required placeholder='e.g. 10-A'></label>
        <label>Email<input name='email' type='email' required></label>
        <label>Notes<textarea name='notes' rows='3' placeholder='Optional notes'></textarea></label>
        <button type='submit'>Add Student</button>
      </form>
    </section>

    <section class='card'>
      <h2>Students</h2>
      {items}
    </section>
  </main>
</body>
</html>"""


def handle_index(start_response):
    with get_db() as db:
        students = db.execute(
            "SELECT id, name, grade, email, notes FROM students ORDER BY id DESC"
        ).fetchall()
    body = render_page(students).encode()
    start_response("200 OK", [("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(body)))])
    return [body]


def handle_styles(start_response):
    css = (BASE_DIR / "static" / "styles.css").read_text(encoding="utf-8").encode()
    start_response("200 OK", [("Content-Type", "text/css"), ("Content-Length", str(len(css)))])
    return [css]


def redirect_home(start_response):
    start_response("303 See Other", [("Location", "/")])
    return [b""]


def app(environ, start_response):
    init_db()
    path = environ.get("PATH_INFO", "/")
    method = environ.get("REQUEST_METHOD", "GET")

    if method == "GET" and path == "/":
        return handle_index(start_response)

    if method == "GET" and path == "/styles.css":
        return handle_styles(start_response)

    if method == "POST" and path == "/students":
        size = int(environ.get("CONTENT_LENGTH") or 0)
        raw = environ["wsgi.input"].read(size).decode()
        data = parse_qs(raw)
        name = data.get("name", [""])[0].strip()
        grade = data.get("grade", [""])[0].strip()
        email = data.get("email", [""])[0].strip()
        notes = data.get("notes", [""])[0].strip()

        if name and grade and email:
            with get_db() as db:
                db.execute(
                    "INSERT INTO students (name, grade, email, notes) VALUES (?, ?, ?, ?)",
                    (name, grade, email, notes),
                )

        return redirect_home(start_response)

    if method == "POST" and path.startswith("/students/") and path.endswith("/delete"):
        try:
            student_id = int(path.split("/")[2])
            with get_db() as db:
                db.execute("DELETE FROM students WHERE id = ?", (student_id,))
        except (ValueError, IndexError):
            pass
        return redirect_home(start_response)

    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Not Found"]


if __name__ == "__main__":
    print("Serving on http://localhost:8000")
    with make_server("0.0.0.0", 8000, app) as server:
        server.serve_forever()
