from app.main import root


def test_root_points_to_docs_and_health():
    assert root() == {
        "message": "NetPulse Network Monitoring API",
        "docs": "/docs",
        "health": "/health",
    }
