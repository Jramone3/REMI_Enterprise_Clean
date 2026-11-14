import unittest
from unittest.mock import patch, MagicMock
import os
import sys

# Agregamos las rutas absolutas al path de Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../core')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../modules/remi_documenso')))

from documenso_client import DocumensoClient

class TestRemiCleanSuite(unittest.TestCase):

    def test_documenso_client_init(self):
        client = DocumensoClient()
        self.assertIn("Authorization", client.headers)
        self.assertIn("Content-Type", client.headers)

    @patch('requests.post')
    def test_documenso_send_invoice(self, mock_post):
        mock_response = MagicMock()
        mock_response.json.return_value = {"id": "doc_123", "status": "PENDING"}
        mock_post.return_value = mock_response

        client = DocumensoClient()
        result = client.send_invoice_for_signature({"invoice_id": "INV-001"}, "test@enterprise.com")
        self.assertEqual(result.get("id"), "doc_123")

    @patch('urllib.request.urlopen')
    def test_execute_llm_fallback(self, mock_urlopen):
        import remi_orchestrator
        print("\n[DIAGNOSTICO] Módulo remi_orchestrator cargado desde:", getattr(remi_orchestrator, '__file__', 'DESCONOCIDO'))
        print("[DIAGNOSTICO] Atributos disponibles:", dir(remi_orchestrator))
        
        self.assertTrue(hasattr(remi_orchestrator, 'execute_llm_fallback'), "El módulo no contiene execute_llm_fallback")
        
        from remi_orchestrator import execute_llm_fallback
        mock_response = MagicMock()
        mock_response.read.return_value = b'{"response": "Respuesta simulada OK"}'
        mock_urlopen.return_value.__enter__.return_value = mock_response

        res = execute_llm_fallback("Hola REMI")
        self.assertEqual(res, "Respuesta simulada OK")

if __name__ == '__main__':
    unittest.main()
