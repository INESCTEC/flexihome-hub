DEV_METADATA_SCHEMA = {
    "type": "object",
    "required": ["device_id", "device_type", "hub_id"],
    "properties": {
        "device_id": {"type": "string"},
        "device_type": {"type": "string"},
        "hub_id": {"type": "string"},
        "name": {"type": "string"},
        "brand": {"type": "string"},
        "model": {"type": "string"},
        "capabilities": {"type": "array"},
    },
}

DEVICE_STATUS_SCHEMA = {
    "type": "object",
    "required": ["device_id", "state"],
    "properties": {
        "device_id": {"type": "string"},
        "state": {"type": "string"},
        "timestamp": {"type": "string"},
        "details": {"type": "object"}
    }
}

TELEMETRY_SCHEMA = {
    "type": "object",
    "required": ["device_id", "timestamp"],
    "properties": {
        "device_id": {"type": "string"},
        "timestamp": {"type": "string"},
        "values": {"type": "object"}
    }
}

COMMAND_SCHEMA = {
    "type": "object",
    "required": ["command"],
    "properties": {
        "command": {"type": "string"},
        "params": {"type": "object"},
        "request_id": {"type": "string"}
    }
}
