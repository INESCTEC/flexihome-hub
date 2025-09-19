import asyncio
import logging

from core.hub_state import HubState
from core.scheduler import start_scheduler
from mqtt.client import MQTTClient
from devices.registry import DeviceRegistry
from config import Config

logging.basicConfig(level=Config.LOG_LEVEL, format='%(asctime)s - %(levelname)s - %(name)s - %(message)s')
logger = logging.getLogger("Main")

async def main():
    try:
        hub_state = HubState()
        await hub_state.initialize()
    except Exception as e:
        logger.error(f"Error initializing hub state: {e}")
        return

    try:
        mqtt_client = MQTTClient(hub_state)
        await mqtt_client.connect()
    except Exception as e:
        logger.error(f"Error connecting to MQTT broker: {e}")
        return

    try:
        hub_state.device_registry = DeviceRegistry(mqtt_client, hub_state)
        await hub_state.device_registry.load_devices_from_file(
            Config.DEVICE_REGISTRY_FILE)
    except Exception as e:
        logger.error(f"Error initializing device registry: {e}")
        return

    try:
        # Load devices into the registry (TESTING PURPOSES ONLY)
        if Config.ENVIRONMENT != "production":
            await hub_state.device_registry.load_mock_devices()

    except Exception as e:
        logger.error(f"Error loading mock devices: {e}")
        return

    try:
        await start_scheduler(hub_state, mqtt_client)
    except Exception as e:
        logger.error(f"Error starting scheduler: {e}")
        return

    while True:
        await asyncio.sleep(3600)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("HEMS Hub shutting down.")
