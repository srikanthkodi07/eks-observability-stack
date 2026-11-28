"""Smoke tests for the observability sample app."""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("eks_sample_app", Path(__file__).parent / "app.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
app = _mod.app


def test_health():
    assert app.test_client().get("/health").status_code == 200


def test_metrics_exposes_requests():
    client = app.test_client()
    client.get("/")
    body = client.get("/metrics").data.decode()
    assert "http_requests_total" in body
