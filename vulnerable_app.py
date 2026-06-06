from flask import Flask, request, render_template_string
import sqlite3
import os

app = Flask(__name__)

# ❌ Hardcoded secret (bad practice)
SECRET_KEY = "super_secret_key_123"

# ❌ Weak database setup (no migrations, unsafe pattern)
def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER, username TEXT, password TEXT)")
    c.execute("INSERT INTO users VALUES (1, 'admin', 'admin123')")
    conn.commit()
    conn.close()

init_db()


# ❌ SQL Injection vulnerability
@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    # UNSAFE string concatenation
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    result = c.execute(query).fetchone()

    conn.close()

    if result:
        return "Login successful!"
    return "Invalid credentials"


# ❌ Cross-Site Scripting (XSS)
@app.route("/comment")
def comment():
    user_comment = request.args.get("msg", "")

    # Directly injecting user input into HTML
    html = f"""
    <h1>Comments</h1>
    <p>{user_comment}</p>
    """
    return render_template_string(html)


# ❌ Path Traversal vulnerability
@app.route("/file")
def get_file():
    filename = request.args.get("name")
    
    # No validation of file path
    with open(filename, "r") as f:
        return f.read()


# ❌ Command Injection vulnerability
@app.route("/ping")
def ping():
    host = request.args.get("host")

    # Dangerous OS command execution
    result = os.popen(f"ping -c 1 {host}").read()
    return f"<pre>{result}</pre>"


# ❌ Insecure direct object reference (IDOR)
@app.route("/profile")
def profile():
    user_id = request.args.get("id")

    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    # No authentication or authorization check
    data = c.execute(f"SELECT * FROM users WHERE id = {user_id}").fetchone()
    conn.close()

    return str(data)


# ❌ Debug mode exposed in production
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
