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

    @patch('requests.post')
    def test_enviar_percepcion_ok_and_fail(self, mock_post):
        import remi_bridge

        ok_resp = MagicMock(status_code=200)
        mock_post.return_value = ok_resp
        self.assertTrue(remi_bridge.enviar_percepcion_a_nucleo("iss", "telemetry", {"alt": 408}))

        fail_resp = MagicMock(status_code=503, text="unavailable")
        mock_post.return_value = fail_resp
        self.assertFalse(remi_bridge.enviar_percepcion_a_nucleo("iss", "telemetry", {"alt": 408}))

        mock_post.side_effect = RuntimeError("timeout")
        self.assertFalse(remi_bridge.enviar_percepcion_a_nucleo("iss", "telemetry", {"alt": 408}))

    @patch('requests.get')
    def test_auditar_conexion_central_states(self, mock_get):
        import remi_bridge

        ok_resp = MagicMock(status_code=200)
        ok_resp.json.return_value = {"status": "ONLINE"}
        mock_get.return_value = ok_resp
        res_ok = remi_bridge.auditar_conexion_central()
        self.assertEqual(res_ok["connection_status"], "SINCRONIZADO_REAL")

        mock_get.side_effect = ConnectionError("refused")
        res_down = remi_bridge.auditar_conexion_central()
        self.assertEqual(res_down["connection_status"], "DESCONECTADO")


if __name__ == '__main__':
    unittest.main()
