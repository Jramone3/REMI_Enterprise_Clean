import os
def capturar_estado_tierra():
    """Simula o captura el estado general de observación terrestre."""
    return {"status": "ACTIVE", "sensor": "Optical/Radar", "node": os.getenv("REMI_NODE_ID", "local-node")}
