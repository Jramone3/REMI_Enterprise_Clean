import sqlite3
import os
from datetime import datetime, timezone

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '../remi_sovereign.db'))

def inicializar_bd():
    """Inicializa la base de datos SQLite para persistencia del ecosistema REMI."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orbital_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            source TEXT,
            model TEXT,
            abae_status TEXT,
            starlink_status TEXT,
            analisis TEXT
        )
    ''')
    conn.commit()
    conn.close()

def guardar_registro_orbital(source, model, abae_status, starlink_status, analisis):
    """Guarda un reporte de telemetría y análisis en la base de datos soberana."""
    inicializar_bd()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    cursor.execute('''
        INSERT INTO orbital_logs (timestamp, source, model, abae_status, starlink_status, analisis)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (timestamp, source, model, abae_status, starlink_status, analisis))
    conn.commit()
    conn.close()

def obtener_ultimos_registros(limite=5):
    """Recupera los últimos registros históricos del sistema orbital."""
    inicializar_bd()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM orbital_logs ORDER BY id DESC LIMIT ?', (limite,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

if __name__ == "__main__":
    inicializar_bd()
    print(f"✅ Base de datos soberana inicializada en: {DB_PATH}")

def contar_registros_orbitales():
    """Retorna el número total de registros guardados en la BD."""
    inicializar_bd()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM orbital_logs')
    count = cursor.fetchone()[0]
    conn.close()
    return count
