#!/usr/bin/env python3
"""
REMI_CORE - Orquestador Central con Pasarela de Cobros (Remi Enterprise Suite)
Vincula la generación de reportes y manifiestos con la pasarela de pagos y facturación,
integrando de forma nativa el puente hacia el nodo central (REMI_CORE).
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

try:
    from remi_bridge import enviar_percepcion_a_nucleo, auditar_conexion_central
    BRIDGE_AVAILABLE = True
except ImportError:
    BRIDGE_AVAILABLE = False

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "qwen2.5:3b"


def execute_llm_fallback(prompt: str):
    """Función auxiliar de fallback LLM requerida por test_remi_clean.py"""
    try:
        import urllib.request
        import json
        req = urllib.request.Request(
            "http://localhost:11434/api/generate",
            data=json.dumps({"model": "qwen2.5:3b", "prompt": prompt, "stream": False}).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=3) as response:
            data = json.loads(response.read().decode("utf-8"))
            return data.get("response", "Fallback response")
    except Exception as e:
        return f"LLM_FALLBACK_ERROR: {str(e)}"


class RemiOrchestrator:
    def __init__(self, model=DEFAULT_MODEL):
        self.model = model
        self.endpoint = OLLAMA_ENDPOINT
        self.estado = "ACTIVE"

    def procesar_tarea(self, tarea_str):
        """Procesa una tarea dentro del orquestador soberano y reporta telemetría al nodo central."""
        if not tarea_str:
            return {"status": "ERROR", "mensaje": "Tarea vacía"}
        
        intent = route_intent(tarea_str)
        resultado = {
            "status": "SUCCESS",
            "tarea": tarea_str,
            "intencion": intent,
            "timestamp": datetime.utcnow().isoformat()
        }

        # Notificar y sincronizar con el nodo central /perception/ingress
        if BRIDGE_AVAILABLE:
            try:
                enviar_percepcion_a_nucleo(
                    source="remi_clean_orchestrator",
                    event_type="tarea_procesada",
                    payload=resultado,
                    priority=2
                )
            except Exception as e:
                print(f"[WARN] No se pudo notificar al nodo central: {e}")

        return resultado



    """Función auxiliar de fallback LLM requerida por test_remi_clean.py"""
    try:
        import urllib.request
        import json
        req = urllib.request.Request(
            "http://localhost:11434/api/generate",
            data=json.dumps({"model": "qwen2.5:3b", "prompt": prompt, "stream": False}).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=3) as response:
            data = json.loads(response.read().decode("utf-8"))
            return data.get("response", "Fallback response")
    except Exception as e:
        return f"LLM_FALLBACK_ERROR: {str(e)}"
