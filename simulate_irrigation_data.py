"""
Simulate irrigation sensor data and publish to MQTT broker.
This script simulates realistic sensor readings for an irrigation system.
"""
import json
import random
import time
from datetime import datetime
import paho.mqtt.client as mqtt

def generate_irrigation_data(sensor_id: int = 1):
    """Generate realistic irrigation sensor data."""
    # Base values with some variation
    return {
        "sensor_id": sensor_id,
        "humidity": round(random.uniform(30, 80), 2),  # 30-80%
        "temperature": round(random.uniform(15, 35), 2),  # 15-35°C
        "soil_moisture": round(random.uniform(20, 80), 2),  # 20-80%
        "nitrogen": round(random.uniform(10, 90), 2),  # 10-90%
        "phosphorus": round(random.uniform(10, 90), 2),  # 10-90%
        "potassium": round(random.uniform(10, 90), 2),  # 10-90%
        "ph_value": round(random.uniform(5.5, 8.5), 2),  # 5.5-8.5
        "rain_sensor": random.choice([True, False]),  # Random rain detection
        "timestamp": datetime.now().isoformat()
    }

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✓ Connected to MQTT Broker!")
    else:
        print(f"✗ Failed to connect, return code {rc}")

def main():
    # MQTT Configuration
    MQTT_BROKER = "localhost"
    MQTT_PORT = 1883
    MQTT_TOPIC = "irrigation/data"
    SENSOR_ID = 1
    
    # Create MQTT client
    client = mqtt.Client()
    client.on_connect = on_connect
    
    try:
        # Connect to MQTT broker
        print(f"Connecting to MQTT broker at {MQTT_BROKER}:{MQTT_PORT}...")
        client.connect(MQTT_BROKER, MQTT_PORT, 60)
        client.loop_start()
        
        print(f"\n🌱 Starting irrigation sensor data simulation...")
        print(f"📡 Publishing to topic: {MQTT_TOPIC}")
        print(f"🔧 Sensor ID: {SENSOR_ID}")
        print(f"⏱️  Update interval: 2 seconds\n")
        print("Press Ctrl+C to stop\n")
        
        message_count = 0
        
        while True:
            # Generate and publish data
            data = generate_irrigation_data(SENSOR_ID)
            message = json.dumps(data)
            
            result = client.publish(MQTT_TOPIC, message)
            
            if result.rc == 0:
                message_count += 1
                print(f"[{message_count}] Published: Temp={data['temperature']}°C, "
                      f"Humidity={data['humidity']}%, Soil={data['soil_moisture']}%, "
                      f"pH={data['ph_value']}, Rain={'Yes' if data['rain_sensor'] else 'No'}")
            else:
                print(f"✗ Failed to publish message")
            
            time.sleep(2)  # Send data every 2 seconds
            
    except KeyboardInterrupt:
        print("\n\n⏹️  Stopping simulation...")
    except Exception as e:
        print(f"\n✗ Error: {e}")
    finally:
        client.loop_stop()
        client.disconnect()
        print("✓ Disconnected from MQTT broker")

if __name__ == "__main__":
    main()
