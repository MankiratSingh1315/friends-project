from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.websockets.manager import manager

router = APIRouter()


@router.websocket("/live_irrigation/{sensor_id}")
async def websocket_live_irrigation(websocket: WebSocket, sensor_id: int):
    await manager.connect_sensor(websocket, sensor_id)
    try:
        while True:
            # This connection is for receiving data, not for sending it from the client
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect_sensor(websocket, sensor_id)
