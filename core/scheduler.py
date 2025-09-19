from mqtt import topics
from config import Config
import asyncio
import logging
import os

logger = logging.getLogger("Scheduler")

async def publish_hub_status(hub_state, mqtt_client):
    """Publishes the hub's is-alive heartbeat"""
    while True:
        status = hub_state.get_status()
        topic = f"hems/{hub_state.get_id()}/status"
        mqtt_client.publish(topic, status, retain=True)
        logger.debug(f"Heartbeat published to {topic}: {status}")
        await asyncio.sleep(Config.SCHEDULER_HEARTBEAT_INTERVAL)

async def publish_device_status_and_telemetry(hub_state, mqtt_client):
    """Periodically publishes status and telemetry for all devices"""
    while True:
        for device_id, device in hub_state.device_registry.get_all_devices().items():
            try:
                device_type = getattr(device, "device_type", "unknown")

                if hasattr(device, "get_status"):
                    status_topic = topics.status_topic(hub_state.get_id(), device_type, device_id)
                    status_payload = device.get_status()
                    mqtt_client.publish(status_topic, status_payload, retain=True)

                if hasattr(device, "get_telemetry"):
                    telemetry_topic = topics.telemetry_topic(hub_state.get_id(), device_type, device_id)
                    telemetry_payload = device.get_telemetry()
                    mqtt_client.publish(telemetry_topic, telemetry_payload, retain=False)

            except Exception as e:
                logger.error(f"Failed to publish for device {device_id}: {e}")
        await asyncio.sleep(Config.SCHEDULER_PUBLISH_INTERVAL)

async def start_scheduler(hub_state, mqtt_client):
    """Starts all scheduled background publishing tasks"""
    logger.info("Starting scheduler...")
    asyncio.create_task(publish_hub_status(hub_state, mqtt_client))
    asyncio.create_task(publish_device_status_and_telemetry(hub_state, mqtt_client))

