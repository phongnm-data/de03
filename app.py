import os
import psycopg2
from flask import Flask, request, redirect

app = Flask(__name__)

DEMO_USERS = [
    (1, "Nguyen Manh Phong"),
    (2, "Tran Van A"),
    (3, "Le Thi B"),
]

def get_db_connection():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "db"),
        database=os.environ.get("DB_NAME", "appdb"),
        user=os.environ.get("DB_USER", "postgres"),
        password=os.environ.get("DB_PASSWORD", "123456"),
        port=os.environ.get("DB_PORT", "5432")
    )

@app.route("/")
def index():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT id, name FROM "user" ORDER BY id;')
        rows = cur.fetchall()
        cur.close()
        conn.close()
        source = "PostgreSQL"
    except Exception:
        rows = DEMO_USERS
        source = "Demo CI/CD (Render)"

    html = f"<h2>Danh sách Users (bảng user) - {source}</h2><ul>"
    for uid, name in rows:
        html += f"<li><b>ID:</b> {uid} - <b>Name:</b> {name}</li>"
    html += "</ul>"
    html += """
    <form method="POST" action="/add">
        <input name="name" placeholder="Nhập tên user mới..." required>
        <button type="submit">Thêm</button>
    </form>
    """
    return html

@app.route("/add", methods=["POST"])
def add_user():
    name = request.form.get("name", "").strip()
    if name:
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute('INSERT INTO "user" (name) VALUES (%s);', (name,))
            conn.commit()
            cur.close()
            conn.close()
        except Exception:
            new_id = len(DEMO_USERS) + 1
            DEMO_USERS.append((new_id, name))
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)