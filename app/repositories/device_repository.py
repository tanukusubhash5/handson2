from copy import deepcopy
from typing import Optional


class InMemoryDeviceRepository:
    def __init__(self) -> None:
        self._devices: dict[str, dict] = {}
        self._alerts: list[dict] = []

    def add_device(self, device: dict) -> dict:
        self._devices[device["device_id"]] = deepcopy(device)
        return deepcopy(self._devices[device["device_id"]])

    def list_devices(self) -> list[dict]:
        return deepcopy(list(self._devices.values()))

    def get_device(self, device_id: str) -> Optional[dict]:
        device = self._devices.get(device_id)
        return deepcopy(device) if device is not None else None

    def update_status(self, device_id: str, status: str) -> Optional[dict]:
        if device_id not in self._devices:
            return None
        self._devices[device_id]["status"] = status
        return deepcopy(self._devices[device_id])

    def save_alert(self, alert: dict) -> dict:
        stored = deepcopy(alert)
        self._alerts.append(stored)
        return deepcopy(stored)

    def list_alerts(self) -> list[dict]:
        return deepcopy(self._alerts)
