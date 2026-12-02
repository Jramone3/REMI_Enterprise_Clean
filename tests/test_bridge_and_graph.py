from unittest.mock import MagicMock, patch
import core.remi_bridge as bridge
from core.graph_engine import route_intent


def test_route_intent_empty():
    assert route_intent("") == {"status": "EMPTY"}
    assert route_intent("status")["status"] == "DIRECT_ROUTE"


def test_remi_bridge_emit_and_audit_branches():
    fn_emit = next(
        v for k, v in vars(bridge).items()
        if callable(v)
        and getattr(v, "__module__", "") != "typing"
        and k != "auditar_conexion_central"
        and not k.startswith("_")
    )

    ok_resp = MagicMock(status_code=200)
    ok_resp.json.return_value = {"status": "ok"}
    err_resp = MagicMock(status_code=503, text="Service Unavailable")

    with patch("core.remi_bridge.requests.post", return_value=ok_resp):
        assert fn_emit("clean_node", "TEST_EVENT", {"k": "v"}) is True

    with patch("core.remi_bridge.requests.post", return_value=err_resp):
        assert fn_emit("clean_node", "TEST_EVENT", {"k": "v"}) is False

    with patch("core.remi_bridge.requests.post", side_effect=ConnectionError("offline")):
        assert fn_emit("clean_node", "TEST_EVENT", {"k": "v"}) is False

    with patch("core.remi_bridge.requests.get", return_value=ok_resp):
        res = bridge.auditar_conexion_central()
        assert res["connection_status"] == "SINCRONIZADO_REAL"
        assert "latency_ms" in res

    with patch("core.remi_bridge.requests.get", side_effect=TimeoutError("timeout")):
        res_off = bridge.auditar_conexion_central()
        assert res_off == {"connection_status": "DESCONECTADO", "latency_ms": -1}
