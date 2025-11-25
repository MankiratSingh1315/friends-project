from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.core.config import settings
from contextlib import asynccontextmanager
from app.services.mqtt_client import MQTTClient
from fastapi.staticfiles import StaticFiles
import os

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Start MQTT client without database dependency
    mqtt_client = MQTTClient(host="localhost", port=1883)
    mqtt_client.start()
    yield
    mqtt_client.stop()

app = FastAPI(
    title="Irrigation Monitoring System",
    description="Real-time monitoring system for irrigation sensors",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware to allow WebSocket connections from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for serving HTML
static_dir = os.path.join(os.path.dirname(__file__), "public")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root():
    return {
        "message": "Irrigation Monitoring System API",
        "version": "1.0.0",
        "endpoints": {
            "websocket": "/api/v1/live_irrigation/{sensor_id}",
            "dashboard": "/static/irrigation_dashboard.html"
        }
    }
