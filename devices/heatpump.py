from devices.base import BaseDevice
import logging

logger = logging.getLogger("DeviceRegistry.Heatpump")

class HeatpumpDevice(BaseDevice):
    def __init__(self, device_id, name="EVSE Device", **kwargs):
        super().__init__(
            device_id=device_id,
            name=name
            )
        self.connected = kwargs.get("connected", False)                     # Indicates if the EVSE is connected to a vehicle
        self.heating = kwargs.get("heating", False)                         # Indicates if the heat pump is currently heating
        self.cooling = kwargs.get("cooling", False)                         # Indicates if the heat pump is currently cooling
        self.target_temperature = kwargs.get("target_temperature", 22.0)    # Default target temperature in Celsius
        self.current_temperature = kwargs.get("current_temperature", 20.0)  # Current temperature in Celsius

    @property
    def device_type(self):
        return "heatpump"

    def get_status(self) -> dict:
        """Return the current status of the heat pump device."""
        return {
            "connected": self.connected,
            "heating": self.heating,
            "cooling": self.cooling,
            "target_temperature": self.target_temperature,
            "current_temperature": self.current_temperature
        }
    
    def get_telemetry(self) -> dict:
        """Return the current telemetry data of the heat pump device."""
        return {
            "target_temperature": self.target_temperature,
            "current_temperature": self.current_temperature
        }
    
    def to_dict(self) -> dict:
        """Return a dictionary representation of the heat pump device."""
        return {
            "device_id": self.device_id,
            "name": self.name,
            "device_type": self.device_type,
            "connected": self.connected,
            "heating": self.heating,
            "cooling": self.cooling,
            "target_temperature": self.target_temperature,
            "current_temperature": self.current_temperature,
            "created_at": self.created_at.isoformat(),
            "last_updated": self.last_updated.isoformat()
        }

    async def apply_command(self, commands: dict, params:dict) -> dict:
        """Apply a command to the heat pump device and return the result."""
        for command in commands:
            action = command.get("action")
            if action == "connect":
                self.connected = True
                logger.info(f"{self.name} connected.")
                return {"result": "ok", "connected": self.connected}
            elif action == "disconnect":
                self.connected = False
                self.heating = False
                self.cooling = False
                logger.info(f"{self.name} disconnected.")
                return {"result": "ok", "connected": self.connected}
            elif action == "start_heating":
                if not self.connected:
                    logger.warning(f"{self.name} is not connected. Cannot start heating.")
                    return {"result": "error", "message": "Device not connected"}
                self.heating = True
                self.cooling = False
                logger.info(f"{self.name} started heating.")
                return {"result": "ok", "heating": self.heating}
            elif action == "start_cooling":
                if not self.connected:
                    logger.warning(f"{self.name} is not connected. Cannot start cooling.")
                    return {"result": "error", "message": "Device not connected"}
                self.cooling = True
                self.heating = False
                logger.info(f"{self.name} started cooling.")
                return {"result": "ok", "cooling": self.cooling}
            elif action == "stop":
                self.heating = False
                self.cooling = False
                logger.info(f"{self.name} stopped heating/cooling.")
                return {"result": "ok", "heating": self.heating, "cooling": self.cooling}
            elif action == "set_target_temperature":
                target_temp = params.get("target_temperature")
                if target_temp is None:
                    logger.warning(f"No target_temperature provided in params for {self.name}.")
                    return {"result": "error", "message": "No target_temperature provided"}
                try:
                    target_temp = float(target_temp)
                    self.target_temperature = target_temp
                    logger.info(f"{self.name} target temperature set to {self.target_temperature}°C.")
                    return {"result": "ok", "target_temperature": self.target_temperature}
                except ValueError:
                    logger.error(f"Invalid target_temperature value: {target_temp}")
                    return {"result": "error", "message": "Invalid target_temperature value"}
            else:
                logger.warning(f"Unknown command action: {action}")
                return {"result": "error", "message": f"Unknown action: {action}"}
