# Irrigation Monitoring System Backend

A real-time monitoring system for irrigation sensors that displays live sensor data including temperature, humidity, soil moisture, NPK levels, pH value, and rain detection.

## Features

- 🌡️ **Real-time Temperature Monitoring** (°C)
- 💧 **Humidity Tracking** (%)
- 🌾 **Soil Moisture Levels** (%)
- ⚗️ **NPK (Nitrogen, Phosphorus, Potassium) Monitoring** (%)
- 🧪 **pH Value Tracking**
- 🌧️ **Rain Sensor Status**
- 📊 **Live Interactive Charts**
- 🔄 **WebSocket-based Real-time Updates**
- 📡 **MQTT Integration**

## Architecture

The system consists of:
1. **FastAPI Backend** - Handles WebSocket connections and MQTT communication
2. **MQTT Broker** (Mosquitto) - Message broker for sensor data
3. **WebSocket Server** - Pushes real-time data to frontend
4. **HTML Dashboard** - Interactive visualization interface

## Prerequisites

- Python 3.8+
- Mosquitto MQTT Broker
- pipenv (or pip)

## Installation

### 1. Install Dependencies

```bash
cd moksh/backend
pipenv install
# or
pip install fastapi uvicorn paho-mqtt
```

### 2. Install Mosquitto MQTT Broker

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install mosquitto mosquitto-clients
sudo systemctl start mosquitto
sudo systemctl enable mosquitto
```

**macOS:**
```bash
brew install mosquitto
brew services start mosquitto
```

**Windows:**
Download and install from [Mosquitto Downloads](https://mosquitto.org/download/)

### 3. Verify MQTT Broker

```bash
mosquitto -v
```

## Running the System

### 1. Start the Backend Server

```bash
cd moksh/backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The server will start at: `http://localhost:8000`

### 2. Access the Dashboard

Open your browser and navigate to:
```
http://localhost:8000/static/irrigation_dashboard.html
```

### 3. Simulate Sensor Data (For Testing)

In a new terminal:

```bash
cd moksh/backend
python simulate_irrigation_data.py
```

This will send simulated sensor data every 2 seconds.

## Hardware Integration

### Expected Data Format

Your hardware should publish JSON data to MQTT topic `irrigation/data` with the following format:

```json
{
  "sensor_id": 1,
  "humidity": 65.5,
  "temperature": 25.3,
  "soil_moisture": 45.2,
  "nitrogen": 60.0,
  "phosphorus": 55.0,
  "potassium": 50.0,
  "ph_value": 6.8,
  "rain_sensor": false,
  "timestamp": "2025-11-14T10:30:00"
}
```

### Field Descriptions

| Field | Type | Unit | Range | Description |
|-------|------|------|-------|-------------|
| sensor_id | int | - | - | Unique sensor identifier |
| humidity | float | % | 0-100 | Air humidity percentage |
| temperature | float | °C | -40 to 85 | Temperature in Celsius |
| soil_moisture | float | % | 0-100 | Soil moisture percentage |
| nitrogen | float | % | 0-100 | Nitrogen level percentage |
| phosphorus | float | % | 0-100 | Phosphorus level percentage |
| potassium | float | % | 0-100 | Potassium level percentage |
| ph_value | float | - | 0-14 | Soil pH value |
| rain_sensor | bool | - | true/false | Rain detection status |
| timestamp | string | ISO8601 | - | Data timestamp |

### Arduino/ESP32 Example

```cpp
#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>

const char* mqtt_server = "your_mqtt_broker_ip";
const char* mqtt_topic = "irrigation/data";

WiFiClient espClient;
PubSubClient client(espClient);

void publishSensorData() {
    StaticJsonDocument<256> doc;
    
    doc["sensor_id"] = 1;
    doc["humidity"] = readHumidity();
    doc["temperature"] = readTemperature();
    doc["soil_moisture"] = readSoilMoisture();
    doc["nitrogen"] = readNitrogen();
    doc["phosphorus"] = readPhosphorus();
    doc["potassium"] = readPotassium();
    doc["ph_value"] = readPH();
    doc["rain_sensor"] = readRainSensor();
    doc["timestamp"] = getTimestamp();
    
    char buffer[256];
    serializeJson(doc, buffer);
    
    client.publish(mqtt_topic, buffer);
}
```

## API Endpoints

### WebSocket

- **`ws://localhost:8000/api/v1/live_irrigation/{sensor_id}`**
  - Connect to receive real-time sensor data
  - Replace `{sensor_id}` with your sensor ID (e.g., 1)

### HTTP

- **`GET /`** - API information
- **`GET /static/irrigation_dashboard.html`** - Dashboard interface

## Configuration

### Change Sensor ID

In `irrigation_dashboard.html`, line 216:
```javascript
const sensorId = 1; // Change this to match your sensor ID
```

### Change MQTT Topic

In `app/services/mqtt_client.py`, line 15:
```python
def __init__(self, host: str, port: int, topic: str = "irrigation/data"):
```

### Change MQTT Broker

In `app/main.py`, line 13:
```python
mqtt_client = MQTTClient(host="localhost", port=1883)
```

## Troubleshooting

### WebSocket Connection Failed

1. Check if backend is running: `http://localhost:8000`
2. Verify MQTT broker is running: `mosquitto -v`
3. Check browser console for errors

### No Data Displayed

1. Verify sensor data is being published to MQTT
2. Check MQTT topic matches in code and hardware
3. Monitor backend logs for errors
4. Test with simulation script: `python simulate_irrigation_data.py`

### MQTT Connection Issues

```bash
# Test MQTT subscription
mosquitto_sub -h localhost -t "irrigation/data" -v

# Test MQTT publishing
mosquitto_pub -h localhost -t "irrigation/data" -m '{"sensor_id":1,"humidity":65.5,"temperature":25.3,"soil_moisture":45.2,"nitrogen":60.0,"phosphorus":55.0,"potassium":50.0,"ph_value":6.8,"rain_sensor":false,"timestamp":"2025-11-14T10:30:00"}'
```

## Project Structure

```
moksh/backend/
├── app/
│   ├── main.py                 # FastAPI application
│   ├── api/
│   │   └── v1/
│   │       └── endpoints/
│   │           └── ws.py       # WebSocket endpoints
│   ├── services/
│   │   └── mqtt_client.py      # MQTT client service
│   ├── websockets/
│   │   └── manager.py          # WebSocket connection manager
│   ├── schemas/
│   │   └── irrigation_data.py  # Data models
│   └── public/
│       └── irrigation_dashboard.html  # Dashboard interface
├── simulate_irrigation_data.py  # Test data simulator
└── README.md
```

## Technologies Used

- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server
- **Paho MQTT** - MQTT client library
- **Chart.js** - Data visualization
- **WebSockets** - Real-time communication
- **Mosquitto** - MQTT broker

## Development

### Run in Development Mode

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### View Logs

Backend logs will show:
- MQTT connection status
- Incoming sensor data
- WebSocket connections
- Errors and warnings

## Future Enhancements

- [ ] Historical data storage
- [ ] Alert system for critical values
- [ ] Multiple sensor support
- [ ] Mobile app integration
- [ ] Data export functionality
- [ ] Automated irrigation control
- [ ] Machine learning predictions

## License

MIT License

## Support

For issues or questions, please create an issue in the repository.
