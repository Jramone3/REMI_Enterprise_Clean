#!/usr/bin/env python3
"""
REMI_CORE - Orquestador Central con Pasarela de Cobros (Remi Enterprise Suite)
Vincula la generación de reportes y manifiestos con la pasarela de pagos y facturación.
"""

import sys
import os
import json
import urllib.request
from datetime import datetime

sys.path.append(os.path.dirname(__file__))
try:
    from graph_engine import route_intent
except ImportError:
    def route_intent(prompt):
        return "default_route"

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "qwen2.5:3b"

class RemiOrchestrator:
    def __init__(self, model=DEFAULT_MODEL):
        self.model = model
        self.endpoint = OLLAMA_ENDPOINT
        self.estado = "ACTIVE"

    def procesar_tarea(self, tarea_str):
        """Procesa una tarea dentro del orquestador soberano."""
        if not tarea_str:
            return {"status": "ERROR", "mensaje": "Tarea vacía"}
        intent = route_intent(tarea_str)
        return {
            "status": "SUCCESS",
            "tarea": tarea_str,
            "intencion": intent,
            "timestamp": datetime.utcnow().isoformat()
        }

    def obtener_estado(self):
        """Retorna el estado operativo actual del orquestador."""
        return {
            "estado": self.estado,
            "modelo": self.model,
            "endpoint": self.endpoint
        }

def execute_llm_fallback(prompt):
    print(f"[*] Enrutando a LLM local ({DEFAULT_MODEL})...")
    payload = {
        "model": DEFAULT_MODEL,
        "prompt": prompt,
        "stream": False
    }
    try:
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            OLLAMA_ENDPOINT, 
            data=data, 
            headers={"Content-Type": "application/json"}, 
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result.get("response", "")
    except Exception as e:
        return f"[ERROR DE CONEXIÓN OLLAMA]: {e}"

if __name__ == "__main__":
    orch = RemiOrchestrator()
    print("🚀 RemiOrchestrator inicializado:", orch.obtener_estado())
