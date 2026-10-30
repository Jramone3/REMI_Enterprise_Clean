import os
import requests
from typing import Dict, Any

class DocumensoClient:
    def __init__(self):
        self.api_url = os.getenv("DOCUMENSO_API_URL", "http://localhost:3000/api/v1")
        self.api_key = os.getenv("DOCUMENSO_API_KEY", "")
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def send_invoice_for_signature(self, invoice_data: Dict[str, Any], recipient_email: str) -> Dict[str, Any]:
        """
        Envía la factura o manifiesto comercial generado hacia Documenso para sellado y firma digital.
        """
        payload = {
            "title": f"Factura REMI Enterprise - {invoice_data.get('invoice_id', 'DRAFT')}",
            "recipients": [{"email": recipient_email, "role": "SIGNER"}],
            "meta": invoice_data
        }
        
        try:
            response = requests.post(f"{self.api_url}/documents", json=payload, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"status": "error", "message": str(e)}
