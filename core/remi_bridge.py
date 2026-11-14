"""
REMI Enterprise Clean - Bridge de Conexión con el Nodo Soberano Central
Permite enviar telemetría y eventos de percepción (/perception/ingress) hacia REMI_Core (Puerto 5000).
"""

import os
import time
import requests
from typing import Dict, Any

REMI_CORE_URL = os.getenv("REMI_CORE_URL", "http://localhost:5000")

def enviar_percepcion_a_nucleo(source: str, event_type: str, payload: Dict[str, Any], priority: int = 1) -> bool:
    url = f"{REMI_CORE_URL}/perception/ingress"
    data = {
        "source": source,
        "event_type": event_type,
        "payload": payload,
        "priority": priority
    }
    try:
        start_time = time.time()
        response = requests.post(url, json=data, timeout=5)
        latency_ms = int((time.time() - start_time) * 1000)
        if response.status_code == 200:
            print(f"[REMI_BRIDGE] Sincronizado con núcleo central ({latency_ms}ms) -> {event_type}")
            return True
        else:
            print(f"[WARN] Nodo central rechazó el evento: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"[ERROR] Imposible conectar con REMI_CORE en {url}: {e}")
        return False

def auditar_conexion_central() -> Dict[str, Any]:
    url = f"{REMI_CORE_URL}/"
    start_time = time.time()
    try:
        response = requests.get(url, timeout=3)
        latency_ms = int((time.time() - start_time) * 1000)
        if response.status_code == 200:
            data = response.json()
            data["latency_ms"] = latency_ms
            data["connection_status"] = "SINCRONIZADO_REAL"
            return data
    except Exception:
        pass
    return {
        "connection_status": "DESCONECTADO",
        "latency_ms": -1
    }
