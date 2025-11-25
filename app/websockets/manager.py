from typing import Dict, List
from fastapi import WebSocket


class ConnectionManager:
    def __init__(self):
        self.sensor_connections: Dict[int, List[WebSocket]] = {}

    async def connect_sensor(self, websocket: WebSocket, sensor_id: int):
        await websocket.accept()
        if sensor_id not in self.sensor_connections:
            self.sensor_connections[sensor_id] = []
        self.sensor_connections[sensor_id].append(websocket)

    def disconnect_sensor(self, websocket: WebSocket, sensor_id: int):
        if sensor_id in self.sensor_connections and websocket in self.sensor_connections[sensor_id]:
            self.sensor_connections[sensor_id].remove(websocket)
            if not self.sensor_connections[sensor_id]:
                del self.sensor_connections[sensor_id]

    async def send_to_sensor(self, message: str, sensor_id: int):
        if sensor_id in self.sensor_connections:
            for connection in self.sensor_connections[sensor_id]:
                await connection.send_json(message)


manager = ConnectionManager()
