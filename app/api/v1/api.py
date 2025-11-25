from fastapi import APIRouter

from app.api.v1.endpoints import ws
# from app.api.v1.endpoints.sample import arouter

api_router = APIRouter()
# Register websocket routes directly under /api/v1 so frontend can connect to
# ws://<host>/api/v1/live_irrigation/{sensor_id}
api_router.include_router(ws.router, prefix="", tags=["websockets"])
# api_router.include_router(arouter, prefix="/sample", tags=["sample"])
