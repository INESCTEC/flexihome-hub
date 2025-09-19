import paho.mqtt.client as mqtt
from config import Config
import asyncio
import logging
import json
import os

from mqtt import topics
from mqtt.handlers import handle_command_message

logger = logging.getLogger("MQTT.Client")

class MQTTClient:
    def __init__(self, hub_state):
        self.hub_state = hub_state
        self.client = mqtt.Client(transport="websockets")
        self.loop = asyncio.get_event_loop()

        self.broker_url = Config.MQTT_BROKER_URL
        self.broker_port = int(Config.MQTT_BROKER_PORT)
        self.broker_path = Config.MQTT_BROKER_PATH
        self.keep_alive = int(Config.MQTT_KEEP_ALIVE)
        
        self.username = Config.MQTT_USERNAME
        self.password = Config.MQTT_PASSWORD

        if self.username and self.password:
            self.client.username_pw_set(self.username, self.password)

        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.on_disconnect = self.on_disconnect

    async def connect(self):
        self.client.ws_set_options(path=self.broker_path)
        self.client.connect(self.broker_url, self.broker_port, self.keep_alive)
        self.client.loop_start()
        logger.debug(f"Connected to MQTT broker at {self.broker_url}:{self.broker_port}")
        await asyncio.sleep(2)

        # TODO - Subscribe to remaining topics
        command_topic = topics.command_topic(self.hub_state.get_id())
        registration_topic = topics.registration_topic(self.hub_state.get_id())
        self.client.subscribe(command_topic)
        self.client.subscribe(registration_topic)
        logger.info(f"Subscribed to command topic: {command_topic}")

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            logger.info("MQTT client connected successfully")
        else:
            logger.error(f"MQTT connection failed with code {rc}")
    
    def on_message(self, client, userdata, msg):
        try:
            payload = msg.payload.decode('utf-8')
            parts = msg.topic.split('/')
            _, hub_id, device_type, device_id, command_segment = parts[:5]
            logger.debug(f"Received message on topic {msg.topic}: {payload}")
            handle_command_message(hub_state=self.hub_state, topic=msg.topic, payload=payload, loop=self.loop, client=self.client)
        except json.JSONDecodeError as e:
            self.client.publish(topics.event_topic(self.hub_state.get_id(), device_type, device_id), "Invalid JSON", qos=Config.MQTT_QOS, retain=False)
            logger.exception(f"Invalid JSON in MQTT message: {e}")
        except Exception as e:
            self.client.publish(topics.event_topic(self.hub_state.get_id(), device_type, device_id), "Error handling message", qos=Config.MQTT_QOS, retain=False)
            logger.error(f"Error handling message: {e}")
        except AttributeError as e:
            self.client.publish(topics.event_topic(self.hub_state.get_id(), device_type, device_id), "Error handling command", qos=Config.MQTT_QOS, retain=False)
            logger.exception(f"Error handling command message: {e}, payload: {payload}")

    def on_disconnect(self, client, userdata, rc):
        if rc != 0:
            logger.warning(f"MQTT client disconnected unexpectedly with code {rc}")
        else:
            logger.info("MQTT client disconnected gracefully")
        self.client.loop_stop()
    
    def publish(self, topic, payload, qos=Config.MQTT_QOS, retain=False):
        try:
            self.client.publish(topic, json.dumps(payload), qos=qos, retain=retain)
            logger.debug(f"Published message to {topic}: {payload}")
        except Exception as e:
            logger.error(f"Failed to publish message: {e}")