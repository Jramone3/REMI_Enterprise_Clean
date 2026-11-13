import os
import sqlite3

def get_db_path():
    default_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../remi_sovereign.db"))
    return os.getenv("REMI_DB_PATH", default_path)

def inicializar_base_datos():
    db_path = get_db_path()
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path, timeout=30.0)
    try:
        conn.execute("PRAGMA journal_mode=WAL;")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS registros_orbitales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                fuente TEXT NOT NULL,
                modelo TEXT NOT NULL,
                estado TEXT NOT NULL,
                payload TEXT NOT NULL
            )
        """)
        conn.commit()
    finally:
        conn.close()

def inicializar_bd():
    return inicializar_base_datos()

def guardar_registro_orbital(timestamp, fuente, modelo, estado, payload):
    db_path = get_db_path()
    conn = sqlite3.connect(db_path, timeout=30.0)
    try:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO registros_orbitales (timestamp, fuente, modelo, estado, payload)
            VALUES (?, ?, ?, ?, ?)
        """, (timestamp, fuente, modelo, estado, payload))
        conn.commit()
    finally:
        conn.close()

def obtener_ultimos_registros(limite=10):
    db_path = get_db_path()
    if not os.path.exists(db_path):
        return []
    conn = sqlite3.connect(db_path, timeout=30.0)
    try:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT timestamp, fuente, modelo, estado, payload FROM registros_orbitales ORDER BY id DESC LIMIT ?", (limite,))
        rows = cursor.fetchall()
        resultado = []
        for r in rows:
            resultado.append({
                "timestamp": r["timestamp"],
                "source": r["timestamp"],
                "model": r["fuente"],
                "status": r["modelo"],
                "payload": r["payload"]
            })
        return resultado
    finally:
        conn.close()

def contar_registros():
    db_path = get_db_path()
    if not os.path.exists(db_path):
        return 0
    conn = sqlite3.connect(db_path, timeout=30.0)
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM registros_orbitales")
        row = cursor.fetchone()
        return row[0] if row else 0
    finally:
        conn.close()

def contar_registros_orbitales():
    return contar_registros()
