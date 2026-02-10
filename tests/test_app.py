import tempfile
from pathlib import Path

import app as school_app


def setup_module():
    temp_db = tempfile.NamedTemporaryFile(delete=False)
    school_app.DATABASE = Path(temp_db.name)
    school_app.init_db()


def run_request(path="/", method="GET", body=""):
    body_bytes = body.encode()
    captured = {}

    def start_response(status, headers):
        captured["status"] = status
        captured["headers"] = headers

    environ = {
        "PATH_INFO": path,
        "REQUEST_METHOD": method,
        "CONTENT_LENGTH": str(len(body_bytes)),
        "wsgi.input": __import__("io").BytesIO(body_bytes),
    }
    payload = b"".join(school_app.app(environ, start_response))
    return captured["status"], dict(captured["headers"]), payload


def test_create_and_list_student():
    status, _, _ = run_request(
        path="/students",
        method="POST",
        body="name=Ava&grade=8&email=ava%40example.com&notes=Top+scorer",
    )
    assert status.startswith("303")

    status, _, payload = run_request("/")
    assert status.startswith("200")
    assert b"Ava" in payload


def test_delete_student():
    run_request(
        path="/students",
        method="POST",
        body="name=Noah&grade=7&email=noah%40example.com&notes=",
    )

    with school_app.get_db() as db:
        row = db.execute("SELECT id FROM students WHERE name='Noah' ORDER BY id DESC LIMIT 1").fetchone()

    status, _, _ = run_request(path=f"/students/{row['id']}/delete", method="POST")
    assert status.startswith("303")

    _, _, payload = run_request("/")
    assert b"Noah" not in payload
