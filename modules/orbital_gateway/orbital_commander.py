import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../core')))
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from core.remi_unified_llm import RemiUnifiedLLM
from abae_engine import fetch_abae_telemetry, compile_abae_matrix
from starlink_engine import fetch_starlink_constellation_telemetry, compile_starlink_matrix
from remi_storage import guardar_registro_orbital

def ejecutar_balance_mundial_orbital():
    print("[*] Recopilando inteligencia orbital soberana y global...")
    abae_data = fetch_abae_telemetry()
    starlink_data = fetch_starlink_constellation_telemetry()
    
    abae_report = compile_abae_matrix()
    starlink_report = compile_starlink_matrix()
    
    prompt = (
        "Como REMI, inteligencia artificial soberana de observación orbital y espacial, "
        "elabora un **Balance Estratégico Global del Sistema Satelital Mundial** en tiempo real. "
        "Analiza el estado de los activos soberanos venezolanos (ABAE) y la situación de las "
        "constelaciones LEO comerciales (Starlink), destacando la importancia táctica de la "
        "soberanía de datos espaciales. Sé directa, clara y ejecutiva.\n\n"
        f"Datos de Telemetría Actuales:\n{abae_report}\n\n{starlink_report}"
    )
    
    print("[*] Solicitando balance estratégico al motor Cerebras (qwen-3.8-27b)...")
    llm = RemiUnifiedLLM(default_mode="auto")
    resultado = llm.generar(prompt, system_prompt="Eres REMI, experta en análisis geoespacial, satelital y ciberseguridad soberana. Devuelve únicamente el informe final redactado para Ramón.")
    
    # Persistencia automática en SQLite
    guardar_registro_orbital(
        source=resultado.get('source', 'N/A'),
        model=resultado.get('model', 'N/A'),
        abae_status=abae_data.get('status', 'UNKNOWN'),
        starlink_status=starlink_data.get('status', 'UNKNOWN'),
        analisis=resultado.get('response', 'Sin respuesta')
    )
    print("[*] Registro guardado exitosamente en la base de datos SQLite soberana.")
    
    return resultado

if __name__ == "__main__":
    res = ejecutar_balance_mundial_orbital()
    print("\n" + "="*50)
    print(f" FUENTE: {res.get('source', 'N/A').upper()} | MODELO: {res.get('model', 'N/A')}")
    print("="*50 + "\n")
    print(res.get("response", "Sin respuesta"))
    print("\n" + "="*50)
