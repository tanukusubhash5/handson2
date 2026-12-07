from app.events import create_offline_alert
from app.repositories.contracts import DeviceRepository


class DeviceAlreadyExistsError(Exception):
    pass


class DeviceNotFoundError(Exception):
    pass


class DeviceService:
    def __init__(self, repository: DeviceRepository) -> None:
        self.repository = repository

    def register(self, device: dict) -> dict:
        device_id = device["device_id"]
        if self.repository.get_device(device_id) is not None:
            raise DeviceAlreadyExistsError(device_id)
        return self.repository.add_device(device)

    def list(self) -> list[dict]:
        return self.repository.list_devices()

    def get_device_summary(self) -> dict:
        devices = self.repository.list_devices()
        online_count = sum(1 for device in devices if device["status"] == "online")
        offline_count = sum(1 for device in devices if device["status"] == "offline")
        device_types = sorted({device["device_type"] for device in devices})
        return {
            "total_devices": len(devices),
            "online_count": online_count,
            "offline_count": offline_count,
            "device_types": device_types,
        }

    def get(self, device_id: str) -> dict:
        device = self.repository.get_device(device_id)
        if device is None:
            raise DeviceNotFoundError(device_id)
        return device

    def update_status(self, device_id: str, status: str) -> dict:
        previous = self.repository.get_device(device_id)
        if previous is None:
            raise DeviceNotFoundError(device_id)

        transitioned_to_offline = (
            previous["status"] == "online" and status == "offline"
        )
        updated = self.repository.update_status(device_id, status)
        if transitioned_to_offline:
            create_offline_alert(self.repository, device_id)
        return updated
