import os
import re
import secrets
import sqlite3
from pathlib import Path

from flask import Flask, current_app, flash, g, redirect, render_template, request, url_for


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_error=None):
    database = g.pop("db", None)
    if database is not None:
        database.close()


def escape_like(value):
    return value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def prepare_comments(comments):
    prepared = []
    for comment in comments:
        body = comment["body"]
        body_parts = []
        cursor = 0
        for match in re.finditer(r"(?<![\w])#[\w]+", body):
            if match.start() > cursor:
                body_parts.append((body[cursor:match.start()], False))
            body_parts.append((match.group(), True))
            cursor = match.end()
        if cursor < len(body):
            body_parts.append((body[cursor:], False))

        item = dict(comment)
        item["body_parts"] = body_parts
        prepared.append(item)
    return prepared


def render_board(comments, query="", search_page=False):
    return render_template(
        "index.html",
        comments=prepare_comments(comments),
        query=query,
        search_page=search_page,
    )


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        DATABASE=str(Path(app.instance_path) / "comments.sqlite3"),
        SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
    )
    if test_config:
        app.config.update(test_config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    app.teardown_appcontext(close_db)

    with app.app_context():
        get_db().executescript(
            """
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                author TEXT NOT NULL,
                body TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
            );
            """
        )
        get_db().commit()

    @app.get("/")
    def index():
        database = get_db()
        comments = database.execute(
            "SELECT id, author, body, created_at FROM comments ORDER BY id DESC"
        ).fetchall()
        return render_board(comments)

    @app.get("/search")
    def search():
        query = request.args.get("q", "").strip()[:100]
        if query:
            database = get_db()
            pattern = f"%{escape_like(query)}%"
            comments = database.execute(
                """
                SELECT id, author, body, created_at
                FROM comments
                WHERE author LIKE ? ESCAPE '\\' OR body LIKE ? ESCAPE '\\'
                ORDER BY id DESC
                """,
                (pattern, pattern),
            ).fetchall()
        else:
            comments = []
        return render_board(comments, query=query, search_page=True)

    @app.post("/comments")
    def add_comment():
        author = request.form.get("author", "").strip()
        body = request.form.get("body", "").strip()

        if not author or not body:
            flash("Add both a name and a comment.", "error")
        elif len(author) > 60:
            flash("Names must be 60 characters or fewer.", "error")
        elif len(body) > 2000:
            flash("Comments must be 2,000 characters or fewer.", "error")
        else:
            database = get_db()
            database.execute(
                "INSERT INTO comments (author, body) VALUES (?, ?)",
                (author, body),
            )
            database.commit()
            flash("Your comment was posted.", "success")

        return redirect(url_for("index"), code=303)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)