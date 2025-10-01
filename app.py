from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Inițializare bază de date
def init_db():
    conn = sqlite3.connect('scores2.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS scores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        device TEXT,
        left INTEGER,
        right INTEGER,
        timestamp TEXT
    )''')
    conn.commit()
    conn.close()

# Se execută imediat ce aplicația pornește
with app.app_context():
    init_db()

# Ruta principală pentru testare
@app.route('/', methods=['GET'])
def index():
    return '✅ API-ul este activ și funcționează!'

# Ruta pentru actualizarea scorului
@app.route('/update_score', methods=['POST'])
def update_score():
    data = request.json
    conn = sqlite3.connect('scores2.db')
    c = conn.cursor()
    c.execute("INSERT INTO scores (device, left, right, timestamp) VALUES (?, ?, ?, ?)",
              (data['device'], data['left'], data['right'], datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()
    return {"status": "success"}

# Ruta pentru obținerea scorurilor
@app.route('/get_scores', methods=['GET'])
def get_scores():
    conn = sqlite3.connect('scores2.db')
    c = conn.cursor()
    c.execute("SELECT device, left, right, timestamp FROM scores")
    rows = c.fetchall()
    conn.close()
    return jsonify(rows)
