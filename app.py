from flask import Flask, request, render_template_string, redirect
import mysql.connector
import os
import time

app = Flask(__name__)

DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'db'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'rootpass'),
    'database': os.getenv('DB_NAME', 'studentdb')
}


def get_db():
    # Retry — MySQL container takes a few seconds to be ready on first boot
    for _ in range(10):
        try:
            return mysql.connector.connect(**DB_CONFIG)
        except mysql.connector.Error:
            time.sleep(3)
    raise Exception("DB not reachable")


def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS students (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        roll VARCHAR(20))""")
    conn.commit()
    conn.close()


TEMPLATE = """
<!doctype html>
<html>
<head>
  <title>Students</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 600px; margin: 40px auto; padding: 20px; }
    h1 { color: #2c3e50; }
    form { margin: 20px 0; }
    input { padding: 8px; margin: 5px; }
    button { padding: 8px 16px; background: #3498db; color: white; border: none; cursor: pointer; }
    li { padding: 5px 0; }
  </style>
</head>
<body>
  <h1 id="title">Student Records</h1>
  <form method="post" action="/add">
    <input name="name" id="name" placeholder="Name" required>
    <input name="roll" id="roll" placeholder="Roll No" required>
    <button type="submit" id="addBtn">Add Student</button>
  </form>
  <ul id="list">
    {% for s in students %}<li>{{s[1]}} - {{s[2]}}</li>{% endfor %}
  </ul>
</body>
</html>
"""


@app.route('/')
def home():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    conn.close()
    return render_template_string(TEMPLATE, students=rows)


@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    roll = request.form['roll']
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO students (name, roll) VALUES (%s, %s)", (name, roll))
    conn.commit()
    conn.close()
    return redirect('/')


@app.route('/health')
def health():
    return {'status': 'ok'}, 200


if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
