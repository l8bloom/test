import tomllib
from pathlib import Path

from fastapi.testclient import TestClient

from health_service.main import app


client = TestClient(app)

PYPROJECT = Path(__file__).resolve().parents[1] / "pyproject.toml"


def test_version_returns_pyproject_version() -> None:
    expected = tomllib.loads(PYPROJECT.read_text())["project"]["version"]

    response = client.get("/version")

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == {"version": expected}
