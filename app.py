from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

DB_PATH = os.path.join(os.path.dirname(__file__), 'test.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS resultados (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre    TEXT    NOT NULL,
            fecha     TEXT    NOT NULL,
            total_v   INTEGER NOT NULL,
            resultados TEXT   NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/guardar', methods=['POST'])
def guardar():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Sin datos'}), 400
    nombre    = data.get('nombre', 'Estudiante')
    fecha     = data.get('fecha', '')
    total_v   = data.get('total_v', 0)
    resultados = data.get('resultados', '[]')
    conn = get_db()
    conn.execute(
        'INSERT INTO resultados (nombre, fecha, total_v, resultados) VALUES (?, ?, ?, ?)',
        (nombre, fecha, total_v, resultados)
    )
    conn.commit()
    conn.close()
    return jsonify({'ok': True})

@app.route('/historial')
def historial():
    conn = get_db()
    rows = conn.execute(
        'SELECT id, nombre, fecha, total_v, resultados FROM resultados ORDER BY fecha DESC LIMIT 50'
    ).fetchall()
    conn.close()
    result = []
    for r in rows:
        result.append({
            'id':         r['id'],
            'nombre':     r['nombre'],
            'fecha':      r['fecha'],
            'total_v':    r['total_v'],
            'resultados': r['resultados']
        })
    return jsonify(result)

@app.route('/eliminar/<int:rid>', methods=['DELETE'])
def eliminar(rid):
    conn = get_db()
    conn.execute('DELETE FROM resultados WHERE id = ?', (rid,))
    conn.commit()
    conn.close()
    return jsonify({'ok': True})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
