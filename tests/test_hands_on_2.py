import asyncio

import pytest

from app.repositories.device_repository import InMemoryDeviceRepository
from app.services.device_service import (
    DeviceAlreadyExistsError,
    DeviceNotFoundError,
    DeviceService,
)
from app.services.probe import simulate_device_probe


def make_device(device_id="RTR-101", device_type="router", status="online"):
    return {
        "device_id": device_id,
        "name": f"Device {device_id}",
        "device_type": device_type,
        "ip_address": "192.168.10.1",
        "status": status,
    }


def test_empty_summary():
    repository = InMemoryDeviceRepository()
    service = DeviceService(repository)

    assert service.get_device_summary() == {
        "total_devices": 0,
        "online_count": 0,
        "offline_count": 0,
        "device_types": [],
    }


def test_populated_summary_has_sorted_unique_types():
    repository = InMemoryDeviceRepository()
    service = DeviceService(repository)
    service.register(make_device("RTR-101", "router", "online"))
    service.register(make_device("SW-102", "switch", "offline"))
    service.register(make_device("SRV-103", "server", "online"))
    service.register(make_device("RTR-104", "router", "offline"))

    assert service.get_device_summary() == {
        "total_devices": 4,
        "online_count": 2,
        "offline_count": 2,
        "device_types": ["router", "server", "switch"],
    }


def test_duplicate_device_exception():
    service = DeviceService(InMemoryDeviceRepository())
    service.register(make_device())

    with pytest.raises(DeviceAlreadyExistsError):
        service.register(make_device())


def test_missing_device_exception():
    service = DeviceService(InMemoryDeviceRepository())

    with pytest.raises(DeviceNotFoundError):
        service.get("UNKNOWN")


def test_simulated_probe():
    result = asyncio.run(simulate_device_probe("RTR-101"))

    assert result == {
        "device_id": "RTR-101",
        "reachable": True,
        "simulated": True,
    }
