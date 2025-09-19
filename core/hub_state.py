from pathlib import Path
import logging
import uuid
import json
import os

logger = logging.getLogger("HubState")

HUB_ID_FILE = Path("./.hub_id")

class HubState:
    def __init__(self):
        self.hub_id = None                  # Hub UUID
        self.is_alive = False               # Hub Status
        self.device_registry = None         # Device Registry is initialized in main

    async def initialize(self):
        """Initialize the hub state, including loading or generating a unique hub ID."""
        self.hub_id = os.getenv("HUB_ID") or self._load_or_create_hub_id()
        self.is_alive = True
        logger.info(f"Hub initialized with ID: {self.hub_id}")

    def _load_or_create_hub_id(self):
        """Load the existing Hub ID from a file or create a new one."""
        if HUB_ID_FILE.exists():
            hub_id = HUB_ID_FILE.read_text().strip()
            logger.info(f"Loaded existing Hub ID: {hub_id}")
            return hub_id

        hub_id = str(uuid.uuid4())
        HUB_ID_FILE.write_text(hub_id)
        logger.info(f"Generated new Hub ID: {hub_id}")
        return hub_id
    
    def get_id(self):
        """Return the unique ID of the hub."""
        return self.hub_id

    def get_status(self):
        """Return the current status of the hub."""
        return {
            "hub_id": self.hub_id,
            "is_alive": self.is_alive,
            "device_count": len(self.device_registry.get_all_devices()),
            "device": list(self.device_registry.get_all_devices().keys())
        }

        