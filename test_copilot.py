"""Runs the API with a fake model, so no download or Apple Silicon is needed."""
import sys
import threading
import types
from concurrent.futures import ThreadPoolExecutor

import pytest


@pytest.fixture
def copilot(monkeypatch):
    mlx_lm = types.ModuleType("mlx_lm")
    mlx_lm.load = lambda name: ("model", "tokenizer")
    mlx_lm.generate = lambda *args, **kwargs: " better text "
    sample_utils = types.ModuleType("mlx_lm.sample_utils")
    sample_utils.make_sampler = lambda **kwargs: kwargs
    monkeypatch.setitem(sys.modules, "mlx_lm", mlx_lm)
    monkeypatch.setitem(sys.modules, "mlx_lm.sample_utils", sample_utils)
    for name in [m for m in sys.modules if m == "app" or m.startswith("app.")]:
        monkeypatch.delitem(sys.modules, name)

    from fastapi.testclient import TestClient
    from app import generator, main
    with TestClient(main.app) as client:
        yield client, generator


def test_improve_uses_the_configured_sampling(copilot, monkeypatch):
    client, generator = copilot
    calls = []
    monkeypatch.setattr(generator, "generate", lambda *a, **k: calls.append(k) or " better text ")

    response = client.post("/copilot/improve", json={"text": "draft an email", "target_words": 50})

    assert response.json() == {"original": "draft an email", "improved": "better text"}
    assert calls[0]["sampler"] == {"temp": 0.7, "top_p": 0.9}


def test_server_answers_while_text_is_generating(copilot, monkeypatch):
    client, generator = copilot
    started, finish = threading.Event(), threading.Event()
    running = []

    def slow_generate(*args, **kwargs):
        running.append(1)
        assert len(running) == 1, "two generations ran at once"
        started.set()
        finish.wait(10)
        running.pop()
        return "done"

    monkeypatch.setattr(generator, "generate", slow_generate)
    with ThreadPoolExecutor() as pool:
        first = pool.submit(client.post, "/copilot/improve", json={"text": "one"})
        assert started.wait(5)
        second = pool.submit(client.post, "/copilot/improve", json={"text": "two"})
        try:
            other = pool.submit(client.get, "/openapi.json").result(timeout=5)
        finally:
            finish.set()
        assert other.status_code == 200
        assert first.result(10).json()["improved"] == "done"
        assert second.result(10).json()["improved"] == "done"


def test_requests_need_a_key_once_keys_are_set(copilot, monkeypatch):
    client, _ = copilot
    from app import auth
    monkeypatch.setattr(auth, "API_KEYS", {"acme": "secret-key"})
    body = {"text": "hi"}
    assert client.post("/copilot/improve", json=body).status_code == 401
    assert client.post("/copilot/improve", json=body, headers={"X-API-Key": "wrong"}).status_code == 401
    assert client.post("/copilot/improve", json=body, headers={"X-API-Key": "secret-key"}).status_code == 200


def test_very_long_input_is_refused(copilot):
    client, _ = copilot
    assert client.post("/copilot/improve", json={"text": "x" * 8001}).status_code == 422


def test_model_errors_are_not_shown_to_the_customer(copilot, monkeypatch):
    client, generator = copilot

    def fail(*args, **kwargs):
        raise RuntimeError("/Users/me/secret/path")
    monkeypatch.setattr(generator, "generate", fail)
    response = client.post("/copilot/edit", json={"text": "hi"})
    assert response.status_code == 500
    assert "secret" not in response.text
