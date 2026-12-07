import pytest
from fastapi import HTTPException

from app.main import root
from app.routes.devices import get_device


def test_root_points_to_docs_and_health():
    assert root() == {
        "message": "NetPulse Network Monitoring API",
        "docs": "/docs",
        "health": "/health",
    }


def test_unknown_device_returns_not_found_detail():
    with pytest.raises(HTTPException) as error:
        get_device("UNKNOWN")
    assert error.value.status_code == 404
    assert error.value.detail == "Device UNKNOWN not found"
