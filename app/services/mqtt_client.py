import asyncio
import json
import logging

import paho.mqtt.client as mqtt

from app import schemas
from app.websockets.manager import manager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MQTTClient:
    def __init__(self, host: str, port: int, topic: str = "irrigation/data"):
        self.host = host
        self.port = port
        self.topic = topic
        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            logger.info("Connected to MQTT Broker!")
            self.client.subscribe(self.topic)
        else:
            logger.error(f"Failed to connect, return code {rc}\n")

    def on_message(self, client, userdata, msg):
        logger.info(f"Received message from topic {msg.topic}: {msg.payload.decode()}")
        try:
            irrigation_data_in = schemas.IrrigationDataCreate(**json.loads(msg.payload.decode()))
            
            # Send live data to the specific sensor's websocket
            sensor_id = irrigation_data_in.sensor_id
            irrigation_data_dict = irrigation_data_in.model_dump()
            irrigation_data_dict['timestamp'] = irrigation_data_dict['timestamp'].isoformat()
            asyncio.run(manager.send_to_sensor(irrigation_data_dict, sensor_id))
            
            logger.info(f"Sent irrigation data for sensor {sensor_id}: {irrigation_data_dict}")

        except Exception as e:
            logger.error(f"Error processing message: {e}")

    def start(self):
        self.client.connect(self.host, self.port)
        self.client.loop_start()

    def stop(self):
        self.client.loop_stop()
