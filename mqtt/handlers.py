import logging
import asyncio
import json
from mqtt import topics

logger = logging.getLogger("MQTT.Handlers")

async def execute_command(device, command, params, client):
    try:
        res = await device.apply_command(command, params)
        logger.info(f"Executed command '{command}' on device '{device.device_id}' with params: {params}")
        return res
    except Exception as e:
        logger.error(f"Failed to execute command '{command}' on device '{device.device_id}': {e}")
        return

def handle_command_message(topic, payload, hub_state, loop, client):
    """
    Expects topic like: hems/{hub_id}/{device_type}/{device_id}/command
    Payload: {
        "command": "start",
        "params": { ... }
    }
    """

    try:
        parts = topic.split('/')
        # if len(parts) < 6:
        #     logger.warning(f"Ignoring malformed topic: {topic}, message: {payload}, len: {len(parts)}")
        #     return

        _, hub_id, device_type, device_id, command_segment = parts[:5]

        if command_segment != "command":
            logger.warning(f"Ignoring non-command topic: {topic}, message: {payload}")
            return

        payload = json.loads(payload)

        command = payload.get("command")
        params = payload.get("params", {})
        device = hub_state.device_registry.get_device(device_id)

        if not device:
            logger.warning(f"Device {device_id} not found in hub state, devices: {list(hub_state.device_registry.get_all_devices())}")
            client.publish(topics.event_topic(hub_state.get_id(), device_type, device_id), "Device not found", qos=1, retain=False)
            return

        if not command:
            logger.error("Command not specified in the message payload")
            client.publish(topics.event_topic(hub_state.get_id(), device_type, device_id), "Command not specified", qos=1, retain=False)
            return

        future = asyncio.run_coroutine_threadsafe(execute_command(device, command, params), loop)

        def callback(fut):
            try:
                fut.result()
            except Exception as exc:
                logger.error(f"Exception in execute_command: {exc}")

        future.add_done_callback(callback)
        
    except Exception as e:
        logger.exception(f"Error handling command message: {e}")
        logger.debug(f"Topic: {topic}, Payload: {payload}")
    except AttributeError as e:
        logger.exception(f"Error handling command message: {e}, payload: {payload}")
    except json.JSONDecodeError as e:
        logger.error(f"Invalid JSON in MQTT payload: {e}")
        return