import os
import sqlite3

def get_db_path():
    default_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../remi_sovereign.db"))
    return os.getenv("REMI_DB_PATH", default_path)


def aplicar_migraciones_si_necesario(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS schema_version (
            version INTEGER PRIMARY KEY
        )
    """)
    cursor.execute("SELECT MAX(version) FROM schema_version")
    row = cursor.fetchone()
    current_version = row[0] if row and row[0] is not None else 0

    if current_version < 1:
        # Migración v1: Esquema inicial de registros orbitales con WAL y columnas completas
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
        cursor.execute("INSERT OR REPLACE INTO schema_version (version) VALUES (1)")
        conn.commit()

def inicializar_base_datos():
    db_path = get_db_path()
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path, timeout=30.0)
    try:
        conn.execute("PRAGMA journal_mode=WAL;")
        aplicar_migraciones_si_necesario(conn)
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
                "source": r["fuente"],
                "model": r["modelo"],
                "status": r["estado"],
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

def respaldar_base_datos(ruta_destino):
    """Realiza una copia de seguridad consistente utilizando la API oficial WAL backup con cierre independiente garantizado."""
    db_path = get_db_path()
    conn_origen = None
    conn_destino = None
    try:
        conn_origen = sqlite3.connect(db_path, timeout=30.0)
    except Exception:
        if conn_origen:
            try:
                conn_origen.close()
            except Exception:
                pass
        raise

    try:
        conn_destino = sqlite3.connect(ruta_destino)
    except Exception:
        if conn_origen:
            try:
                conn_origen.close()
            except Exception:
                pass
        if conn_destino:
            try:
                conn_destino.close()
            except Exception:
                pass
        raise

    try:
        with conn_destino:
            conn_origen.backup(conn_destino)
        return True
    finally:
        try:
            conn_origen.close()
        except Exception:
            pass
        try:
            conn_destino.close()
        except Exception:
            pass

def verificar_integridad_base_datos():
    """Ejecuta PRAGMA integrity_check asegurando cierre seguro absoluto de conexiones."""
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA integrity_check;")
        resultado = cursor.fetchone()[0]
        return resultado == "ok"
    finally:
        if conn:
            conn.close()
