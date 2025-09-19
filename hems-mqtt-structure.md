# HEMS MQTT STRUCTURE

## System Objectives:

- **Scalable**, must support multi-device and multi-hub.
- **Extensible**, easily support new device types or metadata.
- **Secure**, topic isolation per hub.
- **Organized by Semantics**, easy to reason.

## MQTT Naming Convention
There are some existing maning conventions for MQTT, these where taken into account during the process of defining the naming convention for HEMS.

#### 1. ISA-95 Model for Topic Design

`Enterprise/Site/Area/ProductionLine/WorkCell/Equipment/DataPoint`

#### 2. Unified Name Space (UNS) 

`manufacturing/plantA/sensors/humidity/sensor001`

`manufacturing/plantA/inventory/raw_materials/current_stock`


## Proposed Naming Convention for HEMS

The following structure is the proposed naming convention for the MQTT Topics.
`/hems/{hub_id}/{device_type}⁄{device_id}/{operation}`

| Topic/Segment | Description |
| ----------- | ----------- |
| hems | root identifier for all topics |
| {hub_id} | Unique Identifier of the HEMS Hub |
| {device_type} | ASCII Identifier for the device type (e.g., "heat-pump", "evse", "ac", etc.)|
| {device_id} | Unique Identifier for the device (e.g., MAC, UUID, Serial) |
| {operation} | Descriptive of the topic (e.g., "status", "metadata", "command", "event", etc.) |


## Topic Categories

| Operation   | Example Topic                            | Publisher               | Subscriber         | Description                                 |
| ----------- | ---------------------------------------- | ----------------------- | ------------------ | ------------------------------------------- |
| Metadata    | `/hems/hub-1234/evse/evse-001/metadata`  | HEMS Hub                | Device Manager     | Device sends metadata on registration       |
| Status      | `/hems/hub-1234/evse/evse-001/status`    | HEMS Hub                | Device Manager     | Device status: online/offline, mode, etc    |
| Command     | `/hems/hub-1234/evse/evse-001/command`   | Device Manager          | HEMS Hub           | Manager sends commands: start/stop charging |
| Event       | `/hems/hub-1234/evse/evse-001/event`     | HEMS Hub                | Event Listener     | Triggered events, errors                    |
| Hub Status  | `/hems/hub-1234/hub/status`              | HEMS Hub                | Device Manager     | Heartbeat (`is-alive`)                      |
| Device List | `/hems/hub-1234/devices/list`            | HEMS Hub                | Device Manager     | Sent on startup or resync                   |
| Association | `/hems/user-9999/registration`           | HEMS Connect (frontend) | Account Manager    | User account registration / device pairing  |
| Telemetry   | `/hems/hub-1234/evse/evse-001/telemetry` | HEMS Hub                | Monitoring Service | Power, energy, temp, etc                    |

## Payload Examples

### Metadata
Example for the payload when registering a new device

Published on topic: `/hems/<hub-id>/heatpump/<device-id>/metadata`
```json
{
  "brand": "Bosch",
  "model": "X123",
  "capacity_kw": 7,
  "device_id": "hp-001",
  "hub_id": "hub-1234",
  "status": "online"
}
```
Example for the payload when updating the status of a EVSE

Published on topic: `/hems/<hub-id>/evse/<device-id>/status`

### Status
```json
{
  "timestamp": "2025-08-01T12:00:00Z",
  "state": "idle",
  "power_kw": 0,
  "temperature_c": 21.5
}
```

Example for the payload for setting the target temperature of a heatpump

Published on topic: `/hems/<hub-id>/heatpump/<device-id>/command`
### Command
```json
{
  "command": "start",
  "params": {
    "target_temperature": 40
  }
}
```

### Proposed Topic Tree
```
hems/
 └── hub-123/
     ├── hub/
     │   └── status
     ├── heat-pump/
     │   └── hp-001/
     │       ├── metadata
     │       ├── status
     │       ├── telemetry
     │       ├── event
     │       └── command
     ├── evse/
     │   └── evse-001/
     │       ├── metadata
     │       ├── status
     │       ├── telemetry
     │       ├── event
     │       └── command
```



