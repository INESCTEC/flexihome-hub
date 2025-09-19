from config import Config
from devices.evse import EVSEDevice
from devices.base import BaseDevice
from devices.heatpump import HeatpumpDevice
from mqtt import topics
import logging, json, os


logger = logging.getLogger("DeviceRegistry")

class DeviceRegistry:
    def __init__(self, mqtt_client, hub_state):
        self._devices: Dict[str, BaseDevice] = {}
        self._mqtt_client = mqtt_client
        self._hub_state = hub_state

    def register_device(self, device: BaseDevice):
        """Register a new device in the registry."""
        try:
            if device.device_id in self._devices:
                raise ValueError(f"Device with ID {device.device_id} already exists.")
            self._devices[device.device_id] = device
            logger.info(f"Device {device.device_id} registered: {device.name} ({device.device_type})")
            self.save_devices_to_file(Config.DEVICE_REGISTRY_FILE)
        except Exception as e:
            logger.error(f"Failed to register device {device.device_id}: {e}")

    def get_device(self, device_id: str) -> BaseDevice:
        """Retrieve a device by its ID."""
        return self._devices.get(device_id)

    def get_all_devices(self) -> dict:
        """Return all registered devices."""
        return self._devices

    def unregister_device(self, device_id: str):
        """Unregister a device by its ID."""
        if device_id in self._devices:
            del self._devices[device_id]
        else:
            raise ValueError(f"Device with ID {device_id} does not exist.")

    async def load_devices_from_file(self, file_path: str):
        """Load devices from a JSON file and register them into the registry.
        
        Args:
            file_path (str): Path to the JSON file to load devices.
        """
        if not os.path.exists(file_path):
            logger.warning(f"Device file not found: {file_path}")
            return

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                devices_data = json.load(f)

            if not isinstance(devices_data, list):
                logger.error("Invalid device file format: expected a list of devices.")
                return

            for device_info in devices_data:
                device_type = device_info.get("device_type")
                device_id = device_info.get("device_id")
                name = device_info.get("name", "Unknown Device")

                if device_type == "evse":
                    device = EVSEDevice(**device_info)
                elif device_type == "heatpump":
                    device = HeatpumpDevice(**device_info)
                else:
                    logger.warning(f"Unknown device type: {device_type}, skipping.")
                    continue

                self.register_device(device)
                topic = topics.metadata_topic(
                    self._hub_state.get_id(),
                    device.device_type,
                    device.device_id
                )
                payload = json.dumps(device.to_dict())
                self._mqtt_client.publish(topic, payload)

                logger.info(f"Loaded device from file: {device_id} ({device_type})")

        except json.JSONDecodeError as e:
            logger.error(f"Error decoding JSON from {file_path}: {e}")
        except Exception as e:
            logger.error(f"Error loading devices from {file_path}: {e}")

    def save_devices_to_file(self, file_path: str):
        """
        Save the current registered devices to a JSON file.

        Args:
            file_path (str): Path to the JSON file to save devices.
        """
        try:
            devices_list = []
            for device_id, device in self._devices.items():
                if hasattr(device, "to_dict"):
                    devices_list.append(device.to_dict())
                else:
                    logger.warning(f"Device {device_id} has no to_dict() method, skipping.")

            os.makedirs(os.path.dirname(file_path), exist_ok=True)

            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(devices_list, f, indent=4)

            logger.info(f"Saved {len(devices_list)} devices to {file_path}")

        except Exception as e:
            logger.error(f"Error saving devices to {file_path}: {e}")

    
    # FOR TESTING PURPOSES ONLY
    async def load_mock_devices(self):
        """Load mock devices for testing purposes."""
        mock_devices = [
            EVSEDevice(device_id="evse1", name="EV Charger 1"),
            #HeatpumpDevice(device_id="heatpump1", name="Heat Pump 1", current_temperature=21.5)
        ]
        for device in mock_devices:
            topic = topics.metadata_topic(self._hub_state.get_id(), device.device_type, device.device_id)
            self._mqtt_client.publish(topic, json.dumps(device.to_dict()))
            self.register_device(device)
            logger.debug(f"Registering mock device: {device.to_dict()}")
        logger.info("Mock devices loaded into the registry.")