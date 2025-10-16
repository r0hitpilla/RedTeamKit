# WebSec-Playground: intentionally vulnerable Flask app (lab only)
from flask import Flask, request, render_template_string, redirect, url_for
import sqlite3, os

app = Flask(__name__)
DB = "data.db"
FLAG_FILE = "challenge.flag"

# Initialize DB (insecurely, demo only)
def init_db():
    if not os.path.exists(DB):
        conn = sqlite3.connect(DB)
        conn.execute("CREATE TABLE users(id INTEGER PRIMARY KEY, username TEXT, comment TEXT);")
        conn.execute("INSERT INTO users(username, comment) VALUES ('alice','hello');")
        conn.commit()
        conn.close()

@app.route('/')
def index():
    return "<h2>WebSec-Playground</h2><ul><li><a href='/xss'>Reflected XSS</a></li><li><a href='/sqli'>SQL Injection demo</a></li><li><a href='/upload'>File Upload (demo)</a></li></ul>"

# Reflected XSS (vulnerable)
@app.route('/xss')
def xss():
    name = request.args.get('name', '')
    # intentionally reflect without escaping
    page = f"<h3>Hello {name}</h3><form action='/xss'><input name='name'><input type='submit'></form>"
    return render_template_string(page)

# SQL Injection (vulnerable)
@app.route('/sqli', methods=['GET','POST'])
def sqli():
    if request.method == 'POST':
        user = request.form.get('user', '')
        conn = sqlite3.connect(DB)
        # intentionally vulnerable string concat
        query = "SELECT id, username, comment FROM users WHERE username = '%s';" % user
        try:
            rows = conn.execute(query).fetchall()
        except Exception as e:
            rows = []
        conn.close()
        return "<pre>%s</pre>" % rows
    return "<form method='post'>username: <input name='user'><input type='submit'></form>"

# File upload (insecure - just demo)
@app.route('/upload', methods=['GET','POST'])
def upload():
    if request.method == 'POST':
        f = request.files.get('file')
        if f:
            save_to = os.path.join('uploads', f.filename)
            os.makedirs('uploads', exist_ok=True)
            f.save(save_to)
            return "Saved: " + save_to
    return "<form method='post' enctype='multipart/form-data'><input type='file' name='file'><input type='submit'></form>"

# Challenge mode: flag revealed only if file 'challenge.flag' contains 'fixed'
@app.route('/challenge')
def challenge():
    flag = "FLAG{hidden_fix_flag}"
    if os.path.exists(FLAG_FILE):
        content = open(FLAG_FILE).read().strip()
        if content == "fixed":
            return f"Congrats — you fixed it! Flag: {flag}"
    return "Challenge: fix the app to reveal the flag."

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
