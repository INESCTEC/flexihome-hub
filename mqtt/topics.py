"""
Topic helpers and canonical topic patterns.

Topic structure conventions (canonical):
  hems/{hub_id}/{device_type}/{device_id}/{operation}
  hems/{hub_id}/hub/status
  hems/{hub_id}/devices/list
  hems/+/...  (global wildcard)

Operation values we use:
  - metadata
  - status
  - telemetry
  - command
  - event
  - registration
"""

from typing import Tuple

ROOT = "hems"

def device_base_topic(hub_id: str, device_type: str, device_id: str) -> str:
    return f"{ROOT}/{hub_id}/{device_type}/{device_id}"

def status_topic(hub_id: str, device_type: str, device_id: str) -> str:
    return f"{device_base_topic(hub_id, device_type, device_id)}/status"

def event_topic(hub_id: str, device_type: str, device_id: str) -> str:
    return f"{device_base_topic(hub_id, device_type, device_id)}/event"

def metadata_topic(hub_id: str, device_type: str, device_id: str) -> str:
    return f"{device_base_topic(hub_id, device_type, device_id)}/metadata"

def telemetry_topic(hub_id: str, device_type: str, device_id: str) -> str:
    return f"{device_base_topic(hub_id, device_type, device_id)}/telemetry"

def command_topic(hub_id: str, device_type: str = "+", device_id: str = "+") -> str:
    # Subscribe wildcard to receive commands for all devices under hub
    return f"{ROOT}/{hub_id}/{device_type}/{device_id}/command"

def hub_status_topic(hub_id: str) -> str:
    return f"{ROOT}/{hub_id}/hub/status"

def devices_list_topic(hub_id: str) -> str:
    # used to trigger a device list publication or to retrieve list
    return f"{ROOT}/{hub_id}/devices/list"

def registration_topic(hub_id: str = "+") -> str:
    # Used by devices or UIs to register/associate devices to a hub
    # Example: hems/hub-1234/registration  or hems/+/registration
    return f"{ROOT}/{hub_id}/registration"

# Generic wildcard subscriptions you might want to subscribe to for inbound messages:
def inbound_subscriptions(hub_id: str) -> Tuple[str, ...]:
    return (
        command_topic(hub_id),                  # receive commands for any device under this hub
        f"{ROOT}/{hub_id}/+/+/status",          # device status updates (if devices publish directly)
        f"{ROOT}/{hub_id}/+/+/telemetry",       # telemetry published by devices
        registration_topic(hub_id),             # registration/association messages
        hub_status_topic(hub_id),               # hub status (others)
    )
