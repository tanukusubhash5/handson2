import pytest

from app.events import create_offline_alert
from app.repositories.device_repository import InMemoryDeviceRepository
from app.services.device_service import (
    DeviceAlreadyExistsError,
    DeviceNotFoundError,
    DeviceService,
)


@pytest.fixture
def repository():
    return InMemoryDeviceRepository()


@pytest.fixture
def service(repository):
    return DeviceService(repository)


def make_device(status="online"):
    return {
        "device_id": "RTR-101",
        "name": "Branch Router",
        "device_type": "router",
        "ip_address": "192.168.10.1",
        "status": status,
    }


def test_registration(service, repository):
    registered = service.register(make_device())
    assert registered == make_device()
    assert repository.list_devices() == [make_device()]


def test_duplicate_registration(service):
    service.register(make_device())
    with pytest.raises(DeviceAlreadyExistsError):
        service.register(make_device())


def test_missing_device(service):
    with pytest.raises(DeviceNotFoundError):
        service.get("RTR-404")
    with pytest.raises(DeviceNotFoundError):
        service.update_status("RTR-404", "offline")


def test_initial_offline_registration_creates_no_alert(service, repository):
    service.register(make_device(status="offline"))
    assert repository.list_alerts() == []


def test_online_to_offline_creates_one_alert(service, repository):
    service.register(make_device())
    service.update_status("RTR-101", "offline")
    alerts = repository.list_alerts()
    assert len(alerts) == 1
    assert alerts[0]["device_id"] == "RTR-101"
    assert "online to offline" in alerts[0]["message"]


def test_repeated_offline_creates_no_second_alert(service, repository):
    service.register(make_device())
    service.update_status("RTR-101", "offline")
    service.update_status("RTR-101", "offline")
    assert len(repository.list_alerts()) == 1
