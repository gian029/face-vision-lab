from types import SimpleNamespace

import cv2
import numpy as np
from fastapi.testclient import TestClient

from backend import main as backend_main

client = TestClient(backend_main.app)


def _jpeg_frame(width: int = 32, height: int = 24) -> bytes:
    image = np.zeros((height, width, 3), dtype=np.uint8)
    ok, encoded = cv2.imencode(".jpg", image)
    assert ok
    return encoded.tobytes()


def test_health() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "face-landmarker"}


def test_mesh() -> None:
    response = client.get("/api/mesh")
    assert response.status_code == 200
    payload = response.json()
    assert {"tesselation", "contours", "eyes", "iris", "lips"} <= payload.keys()
    assert all(payload.values())


def test_index_and_static_assets() -> None:
    for path in ("/", "/static/styles.css", "/static/app.js"):
        assert client.get(path).status_code == 200


def test_detect_success(monkeypatch) -> None:
    landmarks = [
        SimpleNamespace(x=0.1, y=0.2, z=0.3),
        SimpleNamespace(x=0.4, y=0.5, z=0.6),
    ]

    def fake_process(image_rgb):
        assert image_rgb.shape == (24, 32, 3)
        result = SimpleNamespace(face_landmarks=[landmarks])
        return result, 9.8

    monkeypatch.setattr(backend_main.landmarker_service, "process", fake_process)
    response = client.post(
        "/api/detect",
        files={"file": ("frame.jpg", _jpeg_frame(), "image/jpeg")},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["width"] == 32
    assert payload["height"] == 24
    assert payload["face_count"] == 1
    assert payload["processing_ms"] == 9.8
    assert payload["faces"][0]["landmarks"][0] == {"x": 0.1, "y": 0.2, "z": 0.3}
    assert payload["faces"][0]["box"] == {
        "x": 0.1,
        "y": 0.2,
        "width": 0.3,
        "height": 0.3,
    }


def test_detect_rejects_invalid_content_type() -> None:
    response = client.post(
        "/api/detect",
        files={"file": ("frame.txt", b"not an image", "text/plain")},
    )
    assert response.status_code == 415


def test_detect_rejects_invalid_image() -> None:
    response = client.post(
        "/api/detect",
        files={"file": ("frame.jpg", b"not a valid jpeg", "image/jpeg")},
    )
    assert response.status_code == 400


def test_detect_rejects_oversized_file() -> None:
    response = client.post(
        "/api/detect",
        files={"file": ("frame.jpg", b"\x00" * (8 * 1024 * 1024 + 1), "image/jpeg")},
    )
    assert response.status_code == 413
