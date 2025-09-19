import os


class Config:
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    DEBUG = os.getenv("DEBUG", "false").lower() in ("true", "1", "yes")

    MQTT_BROKER_URL = os.getenv("MQTT_BROKER_URL", "localhost")
    MQTT_BROKER_PORT = os.getenv("MQTT_BROKER_PORT", 80)
    MQTT_BROKER_PATH = os.getenv("MQTT_BROKER_PATH", "/mqtt")
    MQTT_USERNAME = os.getenv("MQTT_USERNAME", "")
    MQTT_PASSWORD = os.getenv("MQTT_PASSWORD", "")
    MQTT_KEEP_ALIVE = int(os.getenv("MQTT_KEEP_ALIVE", 60))
    MQTT_RETRY_INTERVAL = int(os.getenv("MQTT_RETRY_INTERVAL", 5))
    MQTT_TLS_ENABLED = os.getenv("MQTT_TLS_ENABLED", "false").lower() in ("true", "1", "yes")
    MQTT_CLIENT_ID = os.getenv("MQTT_CLIENT_ID", f"hems_hub_{os.getpid()}")
    MQTT_QOS = int(os.getenv("MQTT_QOS", 1))

    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
    
    DEVICE_REGISTRY_FILE = os.getenv("DEVICE_REGISTRY_FILE", "./device_registry.json")

    SCHEDULER_PUBLISH_INTERVAL = int(os.getenv("SCHEDULER_PUBLISH_INTERVAL", 5))
    SCHEDULER_HEARTBEAT_INTERVAL = int(os.getenv("SCHEDULER_HEARTBEAT_INTERVAL", 3))