from pydantic import BaseModel
from datetime import datetime

class IrrigationDataBase(BaseModel):
    humidity: float  # Percentage
    temperature: float  # Celsius
    soil_moisture: float  # Percentage
    nitrogen: float  # Percentage
    phosphorus: float  # Percentage
    potassium: float  # Percentage
    ph_value: float  # pH value
    rain_sensor: bool  # True if rain detected, False otherwise
    timestamp: datetime

class IrrigationDataCreate(IrrigationDataBase):
    sensor_id: int  # Unique identifier for the sensor/field

class IrrigationData(IrrigationDataBase):
    sensor_id: int
    
    class Config:
        from_attributes = True
