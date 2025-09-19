from abc import ABC, abstractmethod
from uuid import uuid4
import datetime

class BaseDevice(ABC):
    def __init__(self, device_id, name = "GenericDevice"):
        self.device_id = device_id                          # Device ID
        self.name = name                                    # Generic Device Name
        self.created_at = datetime.datetime.utcnow()        # Date of creation
        self.last_updated = datetime.datetime.utcnow()      # Last updated timestamp

    @property
    @abstractmethod
    def device_type(self):
        """Return the type of the device, e.g., 'evse', 'heat_pump'."""
        pass
    
    @abstractmethod
    def get_status(self) -> dict:
        """Return the current status of the device."""
        pass

    @abstractmethod
    def get_telemetry(self) -> dict:
        """Return the current telemetry data of the device."""
        pass

    @abstractmethod
    async def apply_command(self, command: dict) -> dict:
        """Apply a command to the device and return the result."""
        pass
    
    