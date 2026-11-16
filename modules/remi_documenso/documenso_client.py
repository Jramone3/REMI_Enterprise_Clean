import os
import requests
import logging
from typing import Dict, Any

logger = logging.getLogger("remi.documenso")

class DocumensoClient:
    def __init__(self, api_url=None, api_key=None, timeout=60):
        self.api_url = api_url or os.getenv("DOCUMENSO_API_URL", "http://localhost:3000/api/v1")
        self.api_key = api_key or os.getenv("DOCUMENSO_API_KEY", "")
        self.timeout = timeout
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def send_invoice_for_signature(self, invoice_data: Dict[str, Any], recipient_email: str) -> Dict[str, Any]:
        """
        Envía la factura o manifiesto comercial generado hacia Documenso para sellado y firma digital
        con control de timeout para evitar bloqueos en chats largos.
        """
        payload = {
            "title": f"Factura REMI Enterprise - {invoice_data.get('invoice_id', 'DRAFT')}",
            "recipients": [{"email": recipient_email, "role": "SIGNER"}],
            "meta": invoice_data
        }
        
        try:
            logger.info(f"Enviando petición a Documenso en {self.api_url} (timeout: {self.timeout}s)...")
            response = requests.post(f"{self.api_url}/documents", json=payload, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.Timeout:
            logger.error("[ERROR TOTAL]: timed out al conectar con Documenso en el puerto 3000.")
            return {"status": "error", "message": "[ERROR TOTAL]: timed out"}
        except Exception as e:
            logger.error(f"Error en DocumensoClient: {e}")
            return {"status": "error", "message": str(e)}
