"""
Test WebSocket connection to the irrigation monitoring system.
This script connects to the WebSocket endpoint and prints received data.
"""
import asyncio
import json
import websockets

async def test_websocket():
    sensor_id = 1
    uri = f"ws://localhost:8000/api/v1/live_irrigation/{sensor_id}"
    
    print(f"🔌 Connecting to WebSocket: {uri}")
    print("Press Ctrl+C to stop\n")
    
    try:
        async with websockets.connect(uri) as websocket:
            print("✅ Connected successfully!\n")
            print("Waiting for data...\n")
            
            message_count = 0
            
            while True:
                try:
                    message = await websocket.recv()
                    data = json.loads(message)
                    
                    message_count += 1
                    print(f"[{message_count}] Received data:")
                    print(f"  🌡️  Temperature: {data['temperature']}°C")
                    print(f"  💧 Humidity: {data['humidity']}%")
                    print(f"  🌾 Soil Moisture: {data['soil_moisture']}%")
                    print(f"  📊 NPK: N={data['nitrogen']}%, P={data['phosphorus']}%, K={data['potassium']}%")
                    print(f"  🧪 pH: {data['ph_value']}")
                    print(f"  🌧️  Rain: {'Detected' if data['rain_sensor'] else 'None'}")
                    print(f"  🕐 Time: {data['timestamp']}")
                    print()
                    
                except websockets.exceptions.ConnectionClosed:
                    print("\n❌ Connection closed by server")
                    break
                    
    except ConnectionRefusedError:
        print("\n❌ Connection refused. Make sure the backend server is running at http://localhost:8000")
        print("   Start it with: uvicorn app.main:app --reload")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(test_websocket())
    except KeyboardInterrupt:
        print("\n\n⏹️  Test stopped by user")
