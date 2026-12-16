from datetime import datetime, timezone
from typing import Optional
from pydantic import BaseModel, Field
from app.schemas.weather.location import Location


class CurrentWeather(BaseModel):
    location: Location
    temperature: float = Field(..., ge=-100.0, le=70.0, description="Current temperature in °C")
    feels_like: float = Field(..., ge=-100.0, le=70.0, description="Apparent 'feels like' temperature in °C")
    humidity: float = Field(..., ge=0.0, le=100.0, description="Relative humidity percentage (0-100)")
    wind_speed: float = Field(..., ge=0.0, description="Wind speed in km/h")
    wind_direction: float = Field(..., ge=0.0, le=360.0, description="Wind direction in degrees (0-360)")
    precipitation: float = Field(..., ge=0.0, description="Precipitation in mm")
    cloud_cover: float = Field(..., ge=0.0, le=100.0, description="Cloud cover percentage (0-100)")
    weather_code: Optional[int] = Field(default=None, ge=0, le=99, description="WMO weather interpretation code")
    weather_description: str = Field(..., min_length=1, max_length=200, description="Human-readable weather condition")
    is_day: Optional[bool] = Field(default=None, description="Whether it is currently daytime at the location")
    weather_timestamp: datetime = Field(..., description="Timestamp of the weather observation (ISO 8601)")
    retrieval_timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="UTC timestamp when the weather data was retrieved",
    )
    data_source: str = Field(..., min_length=1, max_length=64, description="Weather data provider name")
