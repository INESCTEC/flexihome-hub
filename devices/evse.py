from devices.base import BaseDevice
import logging

logger = logging.getLogger("DeviceRegistry.EVSE")

class EVSEDevice(BaseDevice):
    def __init__(self, device_id, name="EVSE Device", **kwargs):
        super().__init__(
            device_id=device_id,
            name=name
            )
        self.connected = kwargs.get("connected", False)                 # Indicates if the EVSE is connected to a vehicle
        self.charging = kwargs.get("charging", False)                   # Indicates if the EVSE is currently charging
        self.energy_delivered = kwargs.get("energy_delivered", 0.0)     # in kWh
        self.max_current = kwargs.get("max_current", 32.0)              # Default max current in Amperes
        self.current_current = kwargs.get("current_current", 0.0)       # Current current in Amperes
        self.voltage = kwargs.get("voltage", 230.0)                     # Default voltage in Volts
        self.power = 0.0                                                # Power in Watts
    
    @property
    def device_type(self):
        return "evse"
    
    def get_status(self) -> dict:
        """Return the current status of the EVSE device."""
        return {
            "connected": self.connected,
            "charging": self.charging,
            "energy_delivered": self.energy_delivered,
            "max_current": self.max_current,
            "current_current": self.current_current,
            "voltage": self.voltage,
            "power": self.power
        }
    
    def get_telemetry(self) -> dict:
        """Return the current telemetry data of the EVSE device."""
        return {
            "voltage": self.voltage,
            "current": self.current_current,
            "power": self.power,
            "energy_delivered": self.energy_delivered
        }
    
    # TODO - Implement actual command handling logic with OCPP
    async def apply_command(self, commands: dict, params:dict) -> dict:
        """Apply a command to the EVSE device and return the result."""
        for command in commands:
            action = command.get("action")
            if action == "connect":
                self.connected = True
                logger.info(f"{self.name} connected to vehicle.")
                return {"result": "ok", "connected": self.connected}
            elif action == "disconnect":
                self.connected = False
                self.charging = False
                logger.info(f"{self.name} disconnected from vehicle.")
                return {"result": "ok", "connected": self.connected}
            elif action == "start_charging":
                self.charging = True
                logger.info(f"{self.name} started charging.")
                return {"result": "ok", "charging": self.charging}
            elif action == "stop_charging":
                self.charging = False
                logger.info(f"{self.name} stopped charging.")
                return {"result": "ok", "charging": self.charging}
            elif action == "set_max_current":
                new_max_current = params.get("max_current")
                if new_max_current is not None:
                    self.max_current = new_max_current
                    logger.info(f"{self.name} max current set to {self.max_current}A.")
                    return {"result": "ok", "max_current": self.max_current}
                else:
                    logger.error("Max current not provided in command.")
                    return {"result": "nok", "error": "Max current not provided"}
            elif action == "set_power":
                new_power = params.get("power")
                if new_power is not None:
                    self.power = new_power
                    logger.info(f"{self.name} power set to {self.power}W.")
                    return {"result": "ok", "power": self.power}
                else:
                    logger.error("Power not provided in command.")
                    return {"result": "nok", "error": "Power not provided"}
            else:
                logger.error(f"Unknown command action: {action}")
                return {"error": "Unknown command action"}

    def to_dict(self):
        return {
            "device_id": self.device_id,
            "created_at": str(self.created_at),
            "last_updated": str(self.last_updated),
            "name": self.name,
            "connected": self.connected,
            "charging": self.charging,
            "energy_delivered": self.energy_delivered,
            "max_current": self.max_current,
            "device_type": self.device_type
        }