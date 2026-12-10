import os
import time
import pytest
import requests

BASE_URL = os.getenv("API_URL", "https://jsonplaceholder.typicode.com")
MAX_SECONDS = 2.0


@pytest.fixture
def call():
    def _call(method, path, **kwargs):
        start = time.perf_counter()
        r = requests.request(method, BASE_URL + path, timeout=10, **kwargs)
        return r, time.perf_counter() - start
    return _call


def test_create_post(call):
    body = {"title": "My first API test", "body": "Created by pytest", "userId": 1}
    r, secs = call("POST", "/posts", json=body)
    assert r.status_code == 201 # 201 = Created
    data = r.json()
    assert data["title"] == body["title"] # the server echoes our data
    assert "id" in data