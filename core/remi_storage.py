import os
import sqlite3

def get_db_path():
    # Permite configurar la ruta mediante entorno, por defecto usa remi_sovereign.db en la raíz o directorio seguro
    default_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../remi_sovereign.db'))
    return os.getenv("REMI_DB_PATH", default_path)

def inicializar_base_datos():
    db_path = get_db_path()
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    try:
        # Habilitamos WAL para mejorar concurrencia y prevenir bloqueos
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

def guardar_registro_orbital(timestamp, fuente, modelo, estado, payload):
    inicializar_base_datos()
    db_path = get_db_path()
    # Usamos gestor de contexto 'with' para garantizar el cierre y manejo transaccional seguro
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO registros_orbitales (timestamp, fuente, modelo, estado, payload)
            VALUES (?, ?, ?, ?, ?)
        """, (timestamp, fuente, modelo, estado, payload))
        conn.commit()

def contar_registros():
    db_path = get_db_path()
    if not os.path.exists(db_path):
        return 0
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM registros_orbitales")
        row = cursor.fetchone()
        return row[0] if row else 0


# Alias de compatibilidad requeridos por la suite de pruebas
def inicializar_bd():
    return inicializar_base_datos()

def contar_registros_orbitales():
    return contar_registros()

def obtener_ultimos_registros(limite=10):
    db_path = get_db_path()
    if not os.path.exists(db_path):
        return []
    import sqlite3
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM registros_orbitales ORDER BY id DESC LIMIT ?", (limite,))
        rows = cursor.fetchall()
        cols = [desc[0].lower() for desc in cursor.description]
        resultado = []
        for row in rows:
            # Filtramos el ID autoincremental para alinear los 5 valores reales
            vals = [v for k, v in zip(cols, row) if k != "id"]
            res = {}
            if len(vals) >= 5:
                res["source"] = vals[0]
                res["model"] = vals[1]
                res["status"] = vals[2]
                res["hardware"] = vals[3]
                res["payload"] = vals[4]
            resultado.append(res)
        return resultado

